# Java Hello with Ant

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](hello.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Java](../README.md).

## Run it yourself

### Terminal 1 — Generate bindings, compile both programs, and start the server

```sh
cd part3/java/simple
thrift --gen java:generated_annotations=suppress hello.thrift
ant compile
java -cp "target/classes:../../../target/ant-lib/*" HelloServer
```

### Terminal 2 — Run the client

```sh
cd part3/java/simple
java -cp "target/classes:../../../target/ant-lib/*" HelloClient
```

Ant also regenerates the bindings during compilation and uses Maven to fetch the Java runtime dependencies.

The server listens on port 9090. The client prints `Hello world`.
Use Ctrl+C in the server terminal when finished.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=java-simple
```
