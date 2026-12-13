# Rust Thrift over HTTP

The client sends a Binary protocol `getMessage` call in a `POST /` request.
The [HTTP transport](src/http_transport.rs) sends the bytes when the generated
client flushes. The server passes the request and reply bodies to Thrift's
Binary protocols and dispatches the call using [hello.thrift](hello.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Rust](../README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part3/rust/http
mkdir -p gen-rs
thrift --gen rs -out gen-rs hello.thrift
cargo build --locked --bin server
./target/debug/server
```

### Terminal 2 — Build and run the client

```sh
cd part3/rust/http
cargo build --locked --bin client
./target/debug/client
```

The generated bindings are in `gen-rs/hello.rs`. The server listens at
`http://127.0.0.1:9090/`, and the client prints `Hello world!`. Set `THRIFT_PORT`
in both terminals to use a different port. Stop the server with Ctrl+C.

With this server still running, try the [Go](../../go/http/README.md) or
[C++](../../cpp/http/README.md) client with the same port.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=rust-http
```

With C++, Go, and Rust installed, `make check-http` tests all nine pairings.
