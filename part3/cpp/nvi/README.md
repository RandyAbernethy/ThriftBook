# C++ virtual and nonvirtual interfaces

Binary protocol over buffered TCP.

The source IDL is [nvi.thrift](nvi.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part3/cpp/nvi
thrift --gen cpp nvi.thrift
make nvi_server
./nvi_server
```

### Terminal 2 — Build and run the client

```sh
cd part3/cpp/nvi
make client
./client 3
```

The client connects on port 8585 and prints `Reported 3 trades`. Stop the first server and build the
virtual-interface implementation with `make vi_server`. Run `./vi_server`
in Terminal 1 and repeat `./client 3` in Terminal 2 to compare.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=cpp-nvi
```
