# C++ Thrift over HTTP

The client sends a `POST /` request containing a Binary protocol message.
The server uses the bindings from [hello.thrift](hello.thrift) and returns
a Binary protocol reply with `Content-Type: application/x-thrift`.

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part3/cpp/http
thrift --gen cpp hello.thrift
make server
./server
```

### Terminal 2 — Build and run the client

```sh
cd part3/cpp/http
make client
./client
```

The client prints `Hello world!`. Both processes use
`http://127.0.0.1:9090/` by default. Set `THRIFT_PORT` in both terminals
to change the port. Stop the server with Ctrl+C. To see the same RPC
cross languages, run a [Go](../../go/http/README.md) or
[Rust](../../rust/http/README.md) client against this server.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=cpp-http
```
