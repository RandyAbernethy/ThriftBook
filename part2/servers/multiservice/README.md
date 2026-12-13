# Multiple services on one server

Multiplexed JSON protocol over framed TCP.

The source IDLs are [simple.thrift](simple.thrift), [time.thrift](time.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Java](../../../part3/java/README.md).

## Run it yourself

### Terminal 1 — Generate bindings, compile both programs, and start the server

```sh
cd part2/servers/multiservice
thrift --gen java:generated_annotations=suppress simple.thrift
thrift --gen java:generated_annotations=suppress time.thrift
ant compile
java -cp "target/classes:../../../target/ant-lib/*" MultiServiceServer
```

### Terminal 2 — Run the client

```sh
cd part2/servers/multiservice
java -cp "target/classes:../../../target/ant-lib/*" MultiServiceClient
```

Ant also regenerates the bindings during compilation and uses Maven to fetch the Java runtime dependencies.

The client prints the server time and a message of the day. Enter `q` in the client to exit, then press Enter in the server terminal to stop it.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=servers-multiservice
```
