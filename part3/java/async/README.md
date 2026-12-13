# Asynchronous Java client

Binary protocol over framed TCP.

The source IDL is [trade_report.thrift](trade_report.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Java](../README.md).

## Run it yourself

### Terminal 1 — Generate bindings, compile both programs, and start the server

```sh
cd part3/java/async
thrift --gen java:generated_annotations=suppress trade_report.thrift
ant compile
java -cp "target/classes:../../../target/ant-lib/*" AsyncServer
```

### Terminal 2 — Run the client

```sh
cd part3/java/async
java -cp "target/classes:../../../target/ant-lib/*" AsyncClient
```

Ant also regenerates the bindings during compilation and uses Maven to fetch the Java runtime dependencies.

The client first receives a trade. The intentionally slow request prints `Async call timed out`. Stop the server with Ctrl+C.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=java-async
```
