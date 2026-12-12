# Thrift architecture and data types

These are IDL fragments for generating types.

The source IDLs are [date.thrift](date.thrift), [halibut.thrift](halibut.thrift).

From the repository root with the [toolchain](../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=architecture
```

Both IDLs compile.

From this directory, run `thrift --gen cpp date.thrift` to inspect the generated date type.
