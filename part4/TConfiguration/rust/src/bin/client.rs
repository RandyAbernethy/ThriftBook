use std::env;
use std::process::ExitCode;
use std::time::Duration;

use thrift::protocol::{TBinaryInputProtocol, TBinaryOutputProtocol};
use thrift::transport::{TFramedReadTransport, TFramedWriteTransport, TIoChannel, TTcpChannel};
use thriftbook_decoding_limits::limits::{DecoderSyncClient, Sample, TDecoderSyncClient};

fn count_values(address: &str, sample: Sample) -> thrift::Result<i32> {
    let mut channel = TTcpChannel::new();
    channel.open(address)?;
    channel.set_read_timeout(Some(Duration::from_secs(3)))?;
    channel.set_write_timeout(Some(Duration::from_secs(3)))?;
    let (read, write) = channel.split()?;
    let input = TBinaryInputProtocol::new(TFramedReadTransport::new(read), true);
    let output = TBinaryOutputProtocol::new(TFramedWriteTransport::new(write), true);
    DecoderSyncClient::new(input, output).count_values(sample)
}

fn main() -> ExitCode {
    let mut sample = Sample::new("ok".into(), vec![10, 20], None);
    match env::args().nth(1).as_deref() {
        Some("normal") => {}
        Some("depth") => {
            for _ in 0..3 {
                sample = Sample::new("ok".into(), vec![10, 20], Some(vec![Box::new(sample)]));
            }
        }
        _ => {
            eprintln!("usage: client normal|depth");
            return ExitCode::FAILURE;
        }
    }

    let port = env::var("THRIFT_PORT").unwrap_or_else(|_| "9090".into());
    match count_values(&format!("127.0.0.1:{port}"), sample) {
        Ok(count) => {
            println!("Accepted: {count}");
            ExitCode::SUCCESS
        }
        Err(error) => {
            eprintln!("RPC failed: {error:?}");
            ExitCode::FAILURE
        }
    }
}
