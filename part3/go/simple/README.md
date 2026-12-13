# Go Hello

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](hello.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Go](../README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part3/go/simple
thrift --gen go:skip_remote hello.thrift
mkdir -p target
go build -o target/server ./server
./target/server
```

### Terminal 2 — Build and run the client

```sh
cd part3/go/simple
go build -o target/client ./client
./target/client
```

The generated bindings are in `gen-go/hello/`. The server listens at
`127.0.0.1:9090`, and the client prints `Hello world`. Set `THRIFT_PORT`
in both terminals to use a different port. Stop the server with Ctrl+C.

With this server still running, try the [Rust](../../rust/simple/README.md)
client with the same port. To run across machines, set the listen address
in [the server source](server/main.go) to an interface reachable by the client,
and set the destination in [the client source](client/main.go) to the server's
address. Rebuild each executable on the machine that runs it.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=go
```

With the [Rust toolchain](../../rust/README.md) also installed, run
`make check-go-rust` to check every Go and Rust client/server pairing.
