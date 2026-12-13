# Rust Hello

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](hello.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Rust](../README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part3/rust/simple
mkdir -p gen-rs
thrift --gen rs -out gen-rs hello.thrift
cargo build --locked --bin server
./target/debug/server
```

### Terminal 2 — Build and run the client

```sh
cd part3/rust/simple
cargo build --locked --bin client
./target/debug/client
```

The generated bindings are in `gen-rs/hello.rs`. The server listens at
`127.0.0.1:9090`, and the client prints `Hello world`. Set `THRIFT_PORT`
in both terminals to use a different port. Stop the server with Ctrl+C.

With this server still running, try the [Go](../../go/simple/README.md) client
with the same port. For a run across machines, edit the listen address in
[the server source](src/bin/server.rs) and the destination in
[the client source](src/bin/client.rs), then rebuild the two executables.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=rust
```

With the [Go toolchain](../../go/README.md) also installed, run
`make check-go-rust` to check every Go and Rust client/server pairing.
