use std::env;
use std::net::{TcpListener, TcpStream};
use std::time::Duration;

use thrift::TConfiguration;
use thrift::protocol::{TBinaryInputProtocol, TBinaryOutputProtocol};
use thrift::server::TProcessor;
use thrift::transport::{TFramedReadTransport, TFramedWriteTransport, TIoChannel, TTcpChannel};
use thriftbook_decoding_limits::limits::{DecoderSyncHandler, DecoderSyncProcessor, Sample};

struct Handler;

impl DecoderSyncHandler for Handler {
    fn handle_count_values(&self, sample: Sample) -> thrift::Result<i32> {
        let count = sample.values.len();
        println!("Handled {count} values");
        Ok(count as i32)
    }
}

fn serve_one(
    stream: TcpStream,
    processor: &impl TProcessor,
    config: TConfiguration,
) -> thrift::Result<()> {
    stream.set_read_timeout(Some(Duration::from_secs(3)))?;
    stream.set_write_timeout(Some(Duration::from_secs(3)))?;
    let (read, write) = TTcpChannel::with_stream(stream).split()?;
    let mut input =
        TBinaryInputProtocol::with_config(TFramedReadTransport::new(read), true, config);
    let mut output = TBinaryOutputProtocol::new(TFramedWriteTransport::new(write), true);
    processor.process(&mut input, &mut output)
}

fn main() -> thrift::Result<()> {
    let port = env::var("THRIFT_PORT").unwrap_or_else(|_| "9090".into());
    let address = format!("127.0.0.1:{port}");
    let config = TConfiguration::builder()
        .max_recursion_depth(Some(4))
        .build()?;
    let processor = DecoderSyncProcessor::new(Handler);
    let listener = TcpListener::bind(&address)?;
    println!("Serving on {address}");

    // Open a fresh input protocol for each connection in this one-call example.
    for stream in listener.incoming() {
        if let Err(error) = serve_one(stream?, &processor, config.clone()) {
            eprintln!("RPC failed: {error:?}");
        }
    }
    Ok(())
}
