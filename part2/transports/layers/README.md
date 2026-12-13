# Adding a framing layer

Raw strings inside Thrift TCP frames.

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md).

## Run it yourself

### Terminal 1 — Build and run the framed server

```sh
cd part2/transports/layers
make server
./server
```

### Terminal 2 — Build and run the client

```sh
cd part2/transports/layers
make client
./client STOP
```

The client writes the frame header itself and sends a message to port 9090.
It prints `Hello Thrift!` and the server exits. With the [Python setup](../../../part3/script/python/README.md),
restart the server as `uv run python -u server_frame.py` and run the same client.
The [Java](../../../part3/java/README.md) server runs with `ant run`.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=transport-layers
```
