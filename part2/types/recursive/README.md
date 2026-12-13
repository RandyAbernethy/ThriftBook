# Recursive types

Binary protocol over TCP.

The source IDL is [tree.thrift](tree.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part2/types/recursive
thrift --gen cpp tree.thrift
make server
./server
```

### Terminal 2 — Build and run the client

```sh
cd part2/types/recursive
make client
./client
```

The server listens on port 9090 and prints `hello msg: Hi, tree nodes: 3`.
Look at `tree.thrift` to see how a node refers to another node.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=types-recursive
```
