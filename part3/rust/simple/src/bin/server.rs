use std::env;

use thrift::protocol::{TBinaryInputProtocolFactory, TBinaryOutputProtocolFactory};
use thrift::server::TServer;
use thrift::transport::{TBufferedReadTransportFactory, TBufferedWriteTransportFactory};
use thriftbook_hello::hello::{HelloSyncHandler, HelloSyncProcessor};

struct HelloHandler;

impl HelloSyncHandler for HelloHandler {
    fn handle_get_message(&self, name: String) -> thrift::Result<String> {
        Ok(format!("Hello {name}"))
    }
}

fn main() -> thrift::Result<()> {
    let port = env::var("THRIFT_PORT").unwrap_or_else(|_| "9090".into());
    let address = format!("127.0.0.1:{port}");
    let processor = HelloSyncProcessor::new(HelloHandler);
    let mut server = TServer::new(
        TBufferedReadTransportFactory::new(),
        TBinaryInputProtocolFactory::new(),
        TBufferedWriteTransportFactory::new(),
        TBinaryOutputProtocolFactory::new(),
        processor,
        1,
    );

    println!("Serving Hello on {address}");
    server.listen(address)
}
