# Python Hello

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](hello.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Python](../README.md).

## Run it yourself

### Terminal 1 — Generate the bindings and run the server

```sh
cd part3/script/python/simple
thrift --gen py hello.thrift
uv run hello_server.py
```

### Terminal 2 — Run the client

```sh
cd part3/script/python/simple
uv run hello_client.py
```

The client prints `Hello world`. Both scripts import the generated
`gen-py/` modules. Keep the server listening on port 9090 for local clients
or pass the port as the first argument to both scripts.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=python
```
