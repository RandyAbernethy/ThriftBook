# A simple service

Binary protocol over buffered TCP.

The source IDL is [simple.thrift](simple.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Java](../../../part3/java/README.md).

## Run it yourself

### Terminal 1 — Generate bindings, compile both programs, and start the server

```sh
cd part2/services/simple
thrift --gen java:generated_annotations=suppress simple.thrift
ant compile
java -cp "target/classes:../../../target/ant-lib/*" SimpleServer
```

### Terminal 2 — Run the client

```sh
cd part2/services/simple
java -cp "target/classes:../../../target/ant-lib/*" SimpleClient
```

Ant also regenerates the bindings during compilation and uses Maven to fetch the Java runtime dependencies.

The client prints Twitter’s rank. Try `ant run` from the lesson
directory for the standalone handler call. The same IDL is used in
[processor events](../processor-events/README.md).

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=services-simple
```
