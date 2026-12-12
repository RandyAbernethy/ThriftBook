# User-defined types

Binary protocol over a memory transport.

The source IDL is [simple_udt.thrift](simple_udt.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=types-simple
```

The program prints `Read  Position` and the decoded fields.

To run the programs yourself, first use `make build-example EXAMPLE=types-simple` from the root.
From this directory, run `./udt`.
