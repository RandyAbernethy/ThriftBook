# Cross-language Hello

Binary protocol over buffered TCP.

The source IDLs are [hello.thrift](hello.thrift), [sail_stats.thrift](sail_stats.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../part3/cpp/README.md) and [Python](../../part3/script/python/README.md).

## Run it yourself

### Terminal 1 — Generate the Python bindings and run the server

```sh
cd part1/hello
thrift --gen py hello.thrift
uv run hello_server.py
```

### Terminal 2 — Build and run the client

```sh
cd part1/hello
thrift --gen cpp hello.thrift
make client
./client
```

The client prints a Hello reply. Leave the server listening on port 9090
and run the Python client with `uv run hello_client.py` in the second
terminal. It uses the bindings generated in the first terminal.

### Try the Java client

```sh
cd part1/hello
thrift --gen java:generated_annotations=suppress hello.thrift
ant compile
java -cp 'target/classes:../../target/ant-lib/*' HelloClient
```

Follow the [Java setup](../../part3/java/README.md) for this last step. Ant generates and compiles both Java IDLs, including `sail_stats.thrift`.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=hello
```
