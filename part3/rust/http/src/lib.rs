use std::env;

// Thrift 0.25 generates an is_some check followed by unwrap.
#[allow(clippy::unnecessary_unwrap)]
#[path = "../gen-rs/hello.rs"]
pub mod hello;
pub mod http_transport;

pub const THRIFT_CONTENT_TYPE: &str = "application/x-thrift";

pub fn local_address() -> String {
    let port = env::var("THRIFT_PORT").unwrap_or_else(|_| "9090".into());
    format!("127.0.0.1:{port}")
}
