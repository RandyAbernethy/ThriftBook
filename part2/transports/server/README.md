# Accepting sockets

Raw strings over TCP server and client transports.

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md) and [Python](../../../part3/script/python/README.md).

## Run it yourself

### Terminal 1 — Build and run the server

```sh
cd part2/transports/server
make server_trans
./server_trans
```

### Terminal 2 — Send the shutdown request

```sh
cd part2/transports/server
uv run client_trans.py STOP
```

The Python client sends a raw string on port 9090 and prints
`Hello Thrift!`. The `STOP` request also shuts down the server.
To try the Python server, start `uv run python -u server_trans.py` in Terminal 1
and repeat the client command.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=transport-server
```
