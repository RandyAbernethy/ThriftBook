# Evolving a service

Binary protocol over TCP.

The source IDL is [evolved.thrift](evolved.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=evolution
```

The client prints `Twitter rank : 2`.

To run the programs yourself, first use `make build-example EXAMPLE=evolution` from the root.
From this directory, run `python3 evolved_server.py` in one terminal and `python3 evolved_client.py` in another.
