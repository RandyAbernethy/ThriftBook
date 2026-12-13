# Service inheritance

Binary protocol over buffered TCP.

The source IDLs are [inherit.thrift](inherit.thrift), [simple.thrift](simple.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part2/services/inherit
thrift -r --gen cpp inherit.thrift
make server
./server
```

### Terminal 2 — Build and run the client

```sh
cd part2/services/inherit
make client
./client
```

The client prints Twitter’s rank through the inherited service. The `-r` option generates bindings for the included `simple.thrift` as well.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=inherit
```
