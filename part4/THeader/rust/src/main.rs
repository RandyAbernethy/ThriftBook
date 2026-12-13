#[path = "../gen-rs/greeting.rs"]
mod greeting;
mod header;

use std::env;
use std::net::{Ipv4Addr, SocketAddr, TcpStream};
use std::time::Duration;

use thrift::protocol::{TBinaryInputProtocol, TBinaryOutputProtocol};

use greeting::{GreeterSyncClient, TGreeterSyncClient};
use header::{HeaderReader, HeaderWriter};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let port = env::var("THRIFT_PORT")
        .unwrap_or_else(|_| "9090".into())
        .parse::<u16>()?;
    let address = SocketAddr::from((Ipv4Addr::LOCALHOST, port));
    let timeout = Some(Duration::from_secs(3));
    let socket = TcpStream::connect_timeout(&address, Duration::from_secs(3))?;
    socket.set_read_timeout(timeout)?;
    socket.set_write_timeout(timeout)?;

    let request_id = "rust-001";
    let mut reader = HeaderReader::new(&socket);
    let writer = HeaderWriter::new(&socket, request_id);
    let input = TBinaryInputProtocol::new(&mut reader, true);
    let output = TBinaryOutputProtocol::new(writer, true);
    let reply = GreeterSyncClient::new(input, output).hello("Thrift".into())?;

    let reply_id = reader.request_id.as_deref();
    if reply_id != Some(request_id) {
        return Err(
            format!("expected response request-id {request_id:?}, got {reply_id:?}").into(),
        );
    }
    println!("{reply}\nrequest-id: {request_id}");
    Ok(())
}
