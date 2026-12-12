use thrift::protocol::{TBinaryInputProtocol, TBinaryOutputProtocol};
use thriftbook_hello_http::hello::{HelloSyncClient, THelloSyncClient};
use thriftbook_hello_http::http_transport::HttpTransport;
use thriftbook_hello_http::local_address;

fn main() -> thrift::Result<()> {
    let transport = HttpTransport::new(format!("http://{}/", local_address()));
    let input = TBinaryInputProtocol::new(transport.clone(), true);
    let output = TBinaryOutputProtocol::new(transport, true);
    let mut client = HelloSyncClient::new(input, output);

    println!("{}", client.get_message("world!".into())?);
    Ok(())
}
