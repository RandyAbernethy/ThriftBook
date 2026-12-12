use std::error::Error;
use std::io;

use thrift::protocol::{TBinaryInputProtocol, TBinaryOutputProtocol};
use thrift::server::TProcessor;
use thriftbook_hello_http::hello::{HelloSyncHandler, HelloSyncProcessor};
use thriftbook_hello_http::{THRIFT_CONTENT_TYPE, local_address};
use tiny_http::{Header, Method, Request, Response, Server};

struct HelloHandler;

impl HelloSyncHandler for HelloHandler {
    fn handle_get_message(&self, name: String) -> thrift::Result<String> {
        Ok(format!("Hello {name}"))
    }
}

fn respond(mut request: Request, processor: &impl TProcessor) -> io::Result<()> {
    if request.url() != "/" || request.method() != &Method::Post {
        return request.respond(Response::empty(404));
    }

    let mut body = Vec::new();
    let mut input = TBinaryInputProtocol::new(request.as_reader(), true);
    let mut output = TBinaryOutputProtocol::new(&mut body, true);
    if let Err(error) = processor.process(&mut input, &mut output) {
        eprintln!("Thrift request failed: {error}");
        return request.respond(Response::empty(400));
    }

    let content_type = Header::from_bytes("Content-Type", THRIFT_CONTENT_TYPE)
        .expect("a valid Thrift Content-Type header");
    request.respond(Response::from_data(body).with_header(content_type))
}

fn main() -> Result<(), Box<dyn Error + Send + Sync>> {
    let address = local_address();
    let server = Server::http(&address)?;
    let processor = HelloSyncProcessor::new(HelloHandler);
    println!("Serving Hello over HTTP on {address}");

    for request in server.incoming_requests() {
        if let Err(error) = respond(request, &processor) {
            eprintln!("HTTP response failed: {error}");
        }
    }
    Ok(())
}
