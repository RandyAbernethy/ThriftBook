# Python Hello

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](hello.thrift).

From the repository root with the [toolchain](../../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=python
```

The client prints `Hello world`.

To run the programs yourself, first use `make build-example EXAMPLE=python` from the root.
From this directory, run `python3 hello_server.py` and `python3 hello_client.py` in separate terminals.
