# Socket transports

Raw HTTP over a Thrift socket transport.

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md) and [Python](../../../part3/script/python/README.md).

## Run it yourself

### Terminal 1 — Start a local HTTP server

```sh
cd part2/transports/net
uv run python -m http.server 8080 --bind 127.0.0.1
```

### Terminal 2 — Build and run the client

```sh
cd part2/transports/net
make sock_trans
./sock_trans 8080
```

The client prints the HTTP response, including `200 OK`. With the Python
setup complete, try `uv run sock_trans.py 8080` in Terminal 2. The first
terminal shows the HTTP access log. Stop it with Ctrl+C.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=transport-net
```
