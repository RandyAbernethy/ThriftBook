# Asynchronous Java client

Binary protocol over framed TCP.

The source IDL is [trade_report.thrift](trade_report.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=java-async
```

The deliberately slow call prints `Async call timed out`.

To run the programs yourself, first use `make build-example EXAMPLE=java-async` from the root.
From this directory, run `ant runServer` and `ant runClient` in separate terminals.
