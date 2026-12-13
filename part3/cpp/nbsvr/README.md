# C++ nonblocking server

Compact protocol over framed TCP.

The source IDL is [trade_report.thrift](trade_report.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part3/cpp/nbsvr
thrift --gen cpp trade_report.thrift
make server
./server
```

### Terminal 2 — Build and run the client

```sh
cd part3/cpp/nbsvr
make client
./client
```

The server listens on port 9090. The client displays a trade with price
`127.61`. Enter `q` in the client, then enter `q` in the server terminal to
let its worker threads stop.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=cpp-nbsvr
```
