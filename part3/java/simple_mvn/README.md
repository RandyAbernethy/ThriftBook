# Java Hello with Maven

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](src/main/thrift/hello.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Java](../README.md).

## Run it yourself

### Terminal 1 — Generate bindings, package both programs, and start the server

```sh
cd part3/java/simple_mvn
mvn generate-sources
mvn package assembly:single
java -cp target/simple-1.0-SNAPSHOT-jar-with-dependencies.jar HelloServer
```

### Terminal 2 — Run the client

```sh
cd part3/java/simple_mvn
java -cp target/simple-1.0-SNAPSHOT-jar-with-dependencies.jar HelloClient
```

The `generate-sources` phase invokes Thrift and writes Java files under
`target/generated-sources/thrift`. The runnable classpath JAR contains both
programs and their runtime dependencies. The server listens on port 9090,
and the client prints `Hello world`.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=java-maven
```
