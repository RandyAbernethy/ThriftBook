# Transport and protocol factories

JSON protocol over framed TCP.

The source IDL is [simple.thrift](simple.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part2/servers/factories
thrift --gen cpp simple.thrift
make server
./server
```

### Terminal 2 — Build and run the client

```sh
cd part2/servers/factories
make client
./client
```

The client displays the message of the day. Enter `q` to exit the client.
The factory emits framed JSON on port 9090. With the
[Python setup](../../../part3/script/python/README.md), run
`thrift --gen py simple.thrift` and `uv run factory_client.py` in
Terminal 2 to try the same RPC from Python. From this directory, the
[Java](../../../part3/java/README.md) equivalents are `ant runserver`
and `ant runclient`.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=servers-factories
```
