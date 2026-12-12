use std::cell::RefCell;
use std::io::{self, Cursor, Read, Write};
use std::mem;
use std::rc::Rc;

use crate::THRIFT_CONTENT_TYPE;

struct Exchange {
    url: String,
    request: Vec<u8>,
    response: Cursor<Vec<u8>>,
}

// The generated synchronous client writes and flushes before reading.
// Both protocols share the data for one HTTP exchange.
#[derive(Clone)]
pub struct HttpTransport(Rc<RefCell<Exchange>>);

impl HttpTransport {
    pub fn new(url: String) -> Self {
        Self(Rc::new(RefCell::new(Exchange {
            url,
            request: Vec::new(),
            response: Cursor::new(Vec::new()),
        })))
    }
}

impl Read for HttpTransport {
    fn read(&mut self, bytes: &mut [u8]) -> io::Result<usize> {
        self.0.borrow_mut().response.read(bytes)
    }
}

impl Write for HttpTransport {
    fn write(&mut self, bytes: &[u8]) -> io::Result<usize> {
        self.0.borrow_mut().request.write(bytes)
    }

    fn flush(&mut self) -> io::Result<()> {
        let mut exchange = self.0.borrow_mut();
        let request = mem::take(&mut exchange.request);
        let mut response = ureq::post(exchange.url.as_str())
            .header("Content-Type", THRIFT_CONTENT_TYPE)
            .send(request.as_slice())
            .map_err(io::Error::other)?;
        let body = response
            .body_mut()
            .read_to_vec()
            .map_err(io::Error::other)?;
        exchange.response = Cursor::new(body);
        Ok(())
    }
}
