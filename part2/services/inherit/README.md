# Service inheritance

Binary protocol over buffered TCP.

The source IDLs are [inherit.thrift](inherit.thrift), [simple.thrift](simple.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=inherit
```

The client prints Twitter's rank through the inherited service.

To run the programs yourself, first use `make build-example EXAMPLE=inherit` from the root.
From this directory, run `./server` and `./client` in separate terminals.
