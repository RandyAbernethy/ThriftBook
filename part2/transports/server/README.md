# Accepting sockets

Raw strings over TCP server and client transports.

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=transport-server
```

The client prints `Hello Thrift!` and the server exits.

To run the programs yourself, first use `make build-example EXAMPLE=transport-server` from the root.
From this directory, run `./server_trans` in one terminal and `python3 client_trans.py STOP` in another.
