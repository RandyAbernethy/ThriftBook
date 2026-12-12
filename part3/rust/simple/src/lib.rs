// Thrift 0.25 generates an is_some check followed by unwrap.
#[allow(clippy::unnecessary_unwrap)]
#[path = "../gen-rs/hello.rs"]
pub mod hello;
