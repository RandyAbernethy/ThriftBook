# A simple and a threaded server

Binary protocol over buffered TCP.

The source IDL is [simple.thrift](simple.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part2/servers/simple
thrift --gen cpp simple.thrift
make server
./server
```

### Terminal 2 — Build and run the client

```sh
cd part2/servers/simple
make client
./client
```

The C++ client receives the message of the day over port 9090. Stop the
server with Ctrl+C. To try the threaded [Java server](../../../part3/java/README.md),
run `ant compile` and `ant run` from the lesson directory in Terminal 1
and run the same C++ client again.

For the [Python client](../../../part3/script/python/README.md), run
`thrift --gen py simple.thrift` and `uv run simple_client.py` in Terminal 2.
Enter `q` to stop the client.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=servers-simple
```
