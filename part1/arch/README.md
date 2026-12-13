# Thrift architecture and data types

These are IDL fragments for generating types.

The source IDLs are [date.thrift](date.thrift), [halibut.thrift](halibut.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Apache Thrift](../../README.md#install-apache-thrift-on-ubuntu-2404).

## Run it yourself

### Generate the C++ types

```sh
cd part1/arch
thrift --gen cpp date.thrift
thrift --gen cpp halibut.thrift
ls gen-cpp
```

Inspect the generated headers in `gen-cpp/` alongside the two IDLs. Both files describe data types for this exercise.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=architecture
```
