# C++ Hello

The socket pair uses the Binary protocol over buffered TCP. The [HTTP lesson](../http/README.md) uses the same RPC over HTTP.

The source IDL is [hello.thrift](hello.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part3/cpp/simple
thrift --gen cpp hello.thrift
make server
./server
```

### Terminal 2 — Build and run the client

```sh
cd part3/cpp/simple
make client
./client
```

The client prints a Hello reply. Stop the server with Ctrl+C.
To use the original HTTP executable names from this directory, run
`make -f makefile_http`, start `./httpserver`, and run
`./httpclient` in another terminal.

## Automated verification

Follow the [Python setup](../../script/python/README.md) for the
cross-language check. From the repository root, run

```sh
make check-example EXAMPLE=cpp-simple
```
