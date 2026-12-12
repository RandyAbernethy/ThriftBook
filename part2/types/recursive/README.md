# Recursive types

Binary protocol over TCP.

The source IDL is [tree.thrift](tree.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=types-recursive
```

The server prints `hello msg: Hi, tree nodes: 3`.

To run the programs yourself, first use `make build-example EXAMPLE=types-recursive` from the root.
From this directory, run `./server` and `./client` in separate terminals.
