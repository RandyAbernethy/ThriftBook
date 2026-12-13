# An incompatible client

Binary protocol over buffered TCP.

The source IDLs are [hello_name.thrift](hello_name.thrift), [hello_name_old.thrift](hello_name_old.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md) and [Python](../../../part3/script/python/README.md).

## Run it yourself

### Terminal 1 — Generate the Python bindings and run the server

```sh
cd part1/debugging/iferror
thrift --gen py hello_name.thrift
uv run hello_server.py
```

### Terminal 2 — Build and run the client

```sh
cd part1/debugging/iferror
thrift --gen cpp hello_name.thrift
make client
./client
```

### Try the second client

With the server still running, use Terminal 2.

```sh
mkdir -p gen-cpp-old
thrift --gen cpp -out gen-cpp-old hello_name_old.thrift
make -f makefile_old client_old
./client_old
```

The server listens on port 9090. The current client prints
`Hello Zaphod Beeblebrox`. The old client reports an incompatible response
and exits with status 1. Stop the server with Ctrl+C.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=iferror
```
