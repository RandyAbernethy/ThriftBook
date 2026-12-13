# Asynchronous C++ Hello

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](hello.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part3/cpp/async
thrift --gen cpp hello.thrift
make server
./server
```

### Terminal 2 — Build and run the client

```sh
cd part3/cpp/async
make client
./client
```

The client prints the Hello reply. The server accepts buffered Binary RPCs on port 9090.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=cpp-async
```
