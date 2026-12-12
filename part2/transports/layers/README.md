# Adding a framing layer

Raw strings inside Thrift TCP frames.

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=transport-layers
```

The client prints `Hello Thrift!` and the server exits.

To run the programs yourself, first use `make build-example EXAMPLE=transport-layers` from the root.
From this directory, run `./server` in one terminal and `./client STOP` in another. The Python and Java servers accept the same frames.
