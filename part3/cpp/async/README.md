# Asynchronous C++ Hello

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](hello.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=cpp-async
```

The client prints a Hello reply.

To run the programs yourself, first use `make build-example EXAMPLE=cpp-async` from the root.
From this directory, run `./server` and `./client` in separate terminals.
