# Transport and protocol factories

JSON protocol over framed TCP.

The source IDL is [simple.thrift](simple.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=servers-factories
```

The client receives a message of the day.

To run the programs yourself, first use `make build-example EXAMPLE=servers-factories` from the root.
From this directory, run `./server` and `./client` in separate terminals. The Python client is `python3 factory_client.py`. Enter `q` to exit.
