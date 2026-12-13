# Thrift JSON trade service

JSON protocol over buffered TCP.

The source IDL is [trade_report.thrift](trade_report.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Java](../../java/README.md).

## Run it yourself

### Terminal 1 — Generate bindings, compile both programs, and start the server

```sh
cd part3/ws/thrift-json
thrift --gen java:generated_annotations=suppress trade_report.thrift
ant compile
java -cp "target/classes:../../../target/ant-lib/*" ThriftServer
```

### Terminal 2 — Run the client

```sh
cd part3/ws/thrift-json
java -cp "target/classes:../../../target/ant-lib/*" ThriftClient 1
```

Ant also regenerates the bindings during compilation and uses Maven to fetch the Java runtime dependencies.

The client makes one request and prints a trade with price `25.5`. Increase the argument to make more requests. Stop the server with Ctrl+C.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=thrift-json
```
