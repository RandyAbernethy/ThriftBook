# User-defined types

Binary protocol over a memory transport.

The source IDL is [simple_udt.thrift](simple_udt.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md).

## Run it yourself

### Build and run

```sh
cd part2/types/simple
thrift --gen cpp simple_udt.thrift
make udt
./udt
```

The program prints `Read  Position` followed by the decoded fields.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=types-simple
```
