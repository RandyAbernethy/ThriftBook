# Go Thrift over HTTP

The client sends a Binary protocol `getMessage` call in a `POST /` request.
The server uses `net/http` and Thrift's HTTP handler to dispatch the request
through the bindings from [hello.thrift](hello.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Go](../README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part3/go/http
thrift --gen go:skip_remote hello.thrift
mkdir -p target
go build -o target/server ./server
./target/server
```

### Terminal 2 — Build and run the client

```sh
cd part3/go/http
go build -o target/client ./client
./target/client
```

The generated bindings are in `gen-go/hello/`. The server listens at
`http://127.0.0.1:9090/`, and the client prints `Hello world!`. Set `THRIFT_PORT`
in both terminals to use a different port. Stop the server with Ctrl+C.

With this server still running, try the [Rust](../../rust/http/README.md) or
[C++](../../cpp/http/README.md) client with the same port.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=go-http
```

With C++, Go, and Rust installed, `make check-http` tests all nine pairings.
