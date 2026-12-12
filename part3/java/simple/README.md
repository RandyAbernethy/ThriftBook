# Java Hello with Ant

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](hello.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=java-simple
```

The client prints `Hello world`.

To run the programs yourself, first use `make build-example EXAMPLE=java-simple` from the root.
From this directory, run `ant runServer` and `ant runClient` in separate terminals.
