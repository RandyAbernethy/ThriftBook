use std::env;
use std::error::Error;
use std::net::{TcpListener, TcpStream};
use std::path::PathBuf;
use std::time::Duration;

use openssl::ssl::{SslAcceptor, SslFiletype, SslMethod, SslVerifyMode, SslVersion};
use openssl::x509::verify::X509CheckFlags;
use thrift::protocol::{TBinaryInputProtocol, TBinaryOutputProtocol};
use thrift::server::TProcessor;
use thrift::transport::{TBufferedReadTransport, TBufferedWriteTransport, TIoChannel, TSharedChannel};

#[path = "../gen-rs/mtls.rs"]
mod mtls;
use mtls::{GreetingSyncHandler, GreetingSyncProcessor};

const CLIENT_NAME: &str = "python-client.localhost";

struct GreetingHandler;

impl GreetingSyncHandler for GreetingHandler {
    fn handle_hello(&self, name: String) -> thrift::Result<String> {
        println!("Handling hello for {name}");
        Ok(format!("Hello, {name}!"))
    }
}

fn serve(
    tcp: TcpStream,
    acceptor: &SslAcceptor,
    processor: &impl TProcessor,
) -> Result<(), Box<dyn Error>> {
    tcp.set_read_timeout(Some(Duration::from_secs(5)))?;
    tcp.set_write_timeout(Some(Duration::from_secs(5)))?;

    // Complete mutual authentication before reading any Thrift data.
    let mut tls = acceptor.accept(tcp)?;
    println!(
        "Authenticated client {CLIENT_NAME} using {}",
        tls.ssl().version_str()
    );
    {
        let (reader, writer) = TSharedChannel::new(&mut tls).split()?;
        let mut input = TBinaryInputProtocol::new(TBufferedReadTransport::new(reader), true);
        let mut output = TBinaryOutputProtocol::new(TBufferedWriteTransport::new(writer), true);
        processor.process(&mut input, &mut output)?;
    }
    tls.shutdown()?;
    Ok(())
}

fn main() -> Result<(), Box<dyn Error>> {
    let certs = PathBuf::from(env::var_os("THRIFT_CERT_DIR").unwrap_or_else(|| "certs".into()));
    let mut tls = SslAcceptor::mozilla_intermediate_v5(SslMethod::tls_server())?;
    tls.set_min_proto_version(Some(SslVersion::TLS1_3))?;
    tls.set_max_proto_version(Some(SslVersion::TLS1_3))?;
    tls.set_groups_list("X25519MLKEM768")?;
    tls.set_sigalgs_list("mldsa65")?;
    tls.set_ca_file(certs.join("ca.pem"))?;
    tls.set_certificate_chain_file(certs.join("server.pem"))?;
    tls.set_private_key_file(certs.join("server.key"), SslFiletype::PEM)?;
    tls.check_private_key()?;
    tls.set_verify(SslVerifyMode::PEER | SslVerifyMode::FAIL_IF_NO_PEER_CERT);
    let peer = tls.verify_param_mut();
    peer.set_hostflags(X509CheckFlags::NEVER_CHECK_SUBJECT | X509CheckFlags::NO_WILDCARDS);
    peer.set_host(CLIENT_NAME)?;
    let acceptor = tls.build();

    let port = env::var("THRIFT_PORT").unwrap_or_else(|_| "9090".into());
    let listener = TcpListener::bind(format!("127.0.0.1:{port}"))?;
    let processor = GreetingSyncProcessor::new(GreetingHandler);
    println!("Serving mTLS on {}", listener.local_addr()?);
    for connection in listener.incoming() {
        if let Err(error) = serve(connection?, &acceptor, &processor) {
            eprintln!("Connection rejected: {error}");
        }
    }
    Ok(())
}
