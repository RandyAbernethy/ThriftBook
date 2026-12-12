# A simple and a threaded server

Binary protocol over buffered TCP.

The source IDL is [simple.thrift](simple.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=servers-simple
```

The client receives a message of the day.

To run the programs yourself, first use `make build-example EXAMPLE=servers-simple` from the root.
From this directory, run `./server` and `./client` in separate terminals. The Python client is `python3 simple_client.py`.
