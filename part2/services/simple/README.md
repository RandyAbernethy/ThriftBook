# A simple service

Binary protocol over buffered TCP.

The source IDL is [simple.thrift](simple.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=services-simple
```

The client prints Twitter's rank.

To run the programs yourself, first use `make build-example EXAMPLE=services-simple` from the root.
From this directory, run `ant runserver` and `ant runclient` in separate terminals.

The same IDL is used to trace individual RPCs in C++. [Processor events](../processor-events/README.md)
