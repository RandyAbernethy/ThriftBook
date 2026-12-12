# Java Hello with Maven

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](src/main/thrift/hello.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=java-maven
```

The client prints `Hello world`.

To run the programs yourself, first use `make build-example EXAMPLE=java-maven` from the root.
From this directory, run `java -cp target/simple-1.0-SNAPSHOT-jar-with-dependencies.jar HelloServer` and the same command with `HelloClient` in another terminal.
