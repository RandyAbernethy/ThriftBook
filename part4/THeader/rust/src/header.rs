//! THeader framing for one Binary RPC without transforms.

use std::io::{self, Cursor, Read, Write};

use thrift::protocol::{TBinaryInputProtocol, TInputProtocol};

const MAGIC: [u8; 2] = [0x0f, 0xff];
const FIXED_HEADER_SIZE: usize = 10;
const MAX_FRAME_SIZE: usize = 64 * 1024;
const BINARY_PROTOCOL: u32 = 0;
const KEY_VALUE_INFO: u32 = 1;
const REQUEST_ID: &[u8] = b"request-id";

pub struct HeaderWriter<'a, W> {
    socket: W,
    request_id: &'a str,
    payload: Vec<u8>,
}

impl<'a, W> HeaderWriter<'a, W> {
    pub fn new(socket: W, request_id: &'a str) -> Self {
        Self {
            socket,
            request_id,
            payload: Vec::new(),
        }
    }
}

impl<W: Write> Write for HeaderWriter<'_, W> {
    fn write(&mut self, data: &[u8]) -> io::Result<usize> {
        if data.len() > MAX_FRAME_SIZE - self.payload.len() {
            return Err(invalid("THeader request exceeds the frame limit"));
        }
        self.payload.write(data)
    }

    fn flush(&mut self) -> io::Result<()> {
        if self.payload.is_empty() {
            return self.socket.flush();
        }

        // Copy the sequence number from the generated client's Binary message.
        let message = TBinaryInputProtocol::new(self.payload.as_slice(), true)
            .read_message_begin()
            .map_err(io::Error::other)?;
        let mut header = Vec::new();
        write_varint(&mut header, BINARY_PROTOCOL);
        write_varint(&mut header, 0); // Transform count.
        write_varint(&mut header, KEY_VALUE_INFO);
        write_varint(&mut header, 1); // One key/value pair.
        for bytes in [REQUEST_ID, self.request_id.as_bytes()] {
            write_varint(&mut header, bytes.len() as u32);
            header.extend_from_slice(bytes);
        }
        header.resize(header.len().next_multiple_of(4), 0);

        let frame_size = FIXED_HEADER_SIZE + header.len() + self.payload.len();
        if frame_size > MAX_FRAME_SIZE {
            return Err(invalid("THeader request exceeds the frame limit"));
        }
        self.socket.write_all(&(frame_size as u32).to_be_bytes())?;
        self.socket.write_all(&MAGIC)?;
        self.socket.write_all(&0u16.to_be_bytes())?; // Flags.
        self.socket
            .write_all(&message.sequence_number.to_be_bytes())?;
        self.socket
            .write_all(&((header.len() / 4) as u16).to_be_bytes())?;
        self.socket.write_all(&header)?;
        self.socket.write_all(&self.payload)?;
        self.socket.flush()?;
        self.payload.clear();
        Ok(())
    }
}

pub struct HeaderReader<R> {
    socket: R,
    frame: Option<Cursor<Vec<u8>>>,
    pub request_id: Option<String>,
}

impl<R: Read> HeaderReader<R> {
    pub fn new(socket: R) -> Self {
        Self {
            socket,
            frame: None,
            request_id: None,
        }
    }

    fn read_frame(&mut self) -> io::Result<Cursor<Vec<u8>>> {
        let mut length = [0; 4];
        self.socket.read_exact(&mut length)?;
        let length = u32::from_be_bytes(length) as usize;
        if !(FIXED_HEADER_SIZE..=MAX_FRAME_SIZE).contains(&length) {
            return Err(invalid("invalid THeader response frame size"));
        }
        let mut frame = vec![0; length];
        self.socket.read_exact(&mut frame)?;
        if frame[..2] != MAGIC {
            return Err(invalid("expected a THeader response"));
        }

        let header_length = usize::from(u16::from_be_bytes([frame[8], frame[9]])) * 4;
        let payload_offset = FIXED_HEADER_SIZE + header_length;
        let mut header = frame
            .get(FIXED_HEADER_SIZE..payload_offset)
            .ok_or_else(|| invalid("THeader block exceeds frame size"))?;
        if read_varint(&mut header)? != BINARY_PROTOCOL || read_varint(&mut header)? != 0 {
            return Err(invalid(
                "expected a Binary THeader response without transforms",
            ));
        }
        while !header.is_empty() && read_varint(&mut header)? == KEY_VALUE_INFO {
            let pairs = read_varint(&mut header)?;
            for _ in 0..pairs {
                let key = read_bytes(&mut header)?;
                let value = read_bytes(&mut header)?;
                if key == REQUEST_ID {
                    self.request_id =
                        Some(String::from_utf8(value.to_vec()).map_err(io::Error::other)?);
                }
            }
        }
        let mut payload = Cursor::new(frame);
        payload.set_position(payload_offset as u64);
        Ok(payload)
    }
}

impl<R: Read> Read for HeaderReader<R> {
    fn read(&mut self, data: &mut [u8]) -> io::Result<usize> {
        if self.frame.is_none() && !data.is_empty() {
            self.frame = Some(self.read_frame()?);
        }
        match &mut self.frame {
            Some(payload) => payload.read(data),
            None => Ok(0),
        }
    }
}

fn write_varint(output: &mut Vec<u8>, mut value: u32) {
    while value >= 0x80 {
        output.push((value as u8 & 0x7f) | 0x80);
        value >>= 7;
    }
    output.push(value as u8);
}

fn read_varint(input: &mut &[u8]) -> io::Result<u32> {
    let mut value = 0;
    for shift in (0..32).step_by(7) {
        let mut byte = [0];
        input.read_exact(&mut byte)?;
        let [byte] = byte;
        if shift == 28 && byte > 0x0f {
            return Err(invalid("THeader varint exceeds 32 bits"));
        }
        value |= u32::from(byte & 0x7f) << shift;
        if byte < 0x80 {
            return Ok(value);
        }
    }
    Err(invalid("invalid THeader varint"))
}

fn read_bytes<'a>(input: &mut &'a [u8]) -> io::Result<&'a [u8]> {
    let length = read_varint(input)? as usize;
    let (bytes, rest) = input
        .split_at_checked(length)
        .ok_or_else(|| invalid("THeader string exceeds header size"))?;
    *input = rest;
    Ok(bytes)
}

fn invalid(message: &str) -> io::Error {
    io::Error::new(io::ErrorKind::InvalidData, message)
}
