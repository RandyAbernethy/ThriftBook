use std::env;

use thrift::protocol::{TBinaryInputProtocol, TBinaryOutputProtocol};
use thrift::transport::{TBufferedReadTransport, TBufferedWriteTransport, TIoChannel, TTcpChannel};
use thriftbook_hello::hello::{HelloSyncClient, THelloSyncClient};

fn main() -> thrift::Result<()> {
    let mut socket = TTcpChannel::new();
    let port = env::var("THRIFT_PORT").unwrap_or_else(|_| "9090".into());
    socket.open(format!("127.0.0.1:{port}"))?;
    let (reader, writer) = socket.split()?;

    let input = TBinaryInputProtocol::new(TBufferedReadTransport::new(reader), true);
    let output = TBinaryOutputProtocol::new(TBufferedWriteTransport::new(writer), true);
    let mut client = HelloSyncClient::new(input, output);

    println!("{}", client.get_message("world".into())?);
    Ok(())
}
