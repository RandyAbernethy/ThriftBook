# Evolving a service

Binary protocol over TCP.

The source IDL is [evolved.thrift](evolved.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Python](../../../part3/script/python/README.md).

## Run it yourself

### Terminal 1 — Generate bindings and run the server

```sh
cd part2/services/evolution
thrift --gen py evolved.thrift
uv run evolved_server.py
```

### Terminal 2 — Run the client

```sh
cd part2/services/evolution
uv run evolved_client.py
```

The client prints `Twitter rank : 2`. Both processes use the generated `gen-py/` modules. The server uses port 9090 by default and stops with Ctrl+C.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=evolution
```
