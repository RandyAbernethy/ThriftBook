use thrift::protocol::{TBinaryInputProtocol, TBinaryOutputProtocol};
use thrift::transport::{TBufferedReadTransport, TBufferedWriteTransport, TIoChannel, TTcpChannel};
use thriftbook_hello::hello::{HelloSyncClient, THelloSyncClient};

fn main() -> thrift::Result<()> {
    let mut socket = TTcpChannel::new();
    socket.open("127.0.0.1:9090")?;
    let (reader, writer) = socket.split()?;

    let input = TBinaryInputProtocol::new(TBufferedReadTransport::new(reader), true);
    let output = TBinaryOutputProtocol::new(TBufferedWriteTransport::new(writer), true);
    let mut client = HelloSyncClient::new(input, output);

    println!("{}", client.get_message("world".into())?);
    Ok(())
}
