# Thrift JSON trade service

JSON protocol over buffered TCP.

The source IDL is [trade_report.thrift](trade_report.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=thrift-json
```

The trade includes price `25.5`.

To run the programs yourself, first use `make build-example EXAMPLE=thrift-json` from the root.
From this directory, run `ant runServer` and `ant runClient` in separate terminals, or use the named check for a single request.
