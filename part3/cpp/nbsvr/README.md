# C++ nonblocking server

Compact protocol over framed TCP.

The source IDL is [trade_report.thrift](trade_report.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=cpp-nbsvr
```

The trade includes price `127.61`.

To run the programs yourself, first use `make build-example EXAMPLE=cpp-nbsvr` from the root.
From this directory, run `./server` and `./client` in separate terminals. Enter `q` to exit.
