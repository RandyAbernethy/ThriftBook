# C++ virtual and nonvirtual interfaces

Binary protocol over buffered TCP.

The source IDL is [nvi.thrift](nvi.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=cpp-nvi
```

The client prints `Reported 3 trades`.

To run the programs yourself, first use `make build-example EXAMPLE=cpp-nvi` from the root.
From this directory, run either `./nvi_server` or `./vi_server`. In another terminal run `./client 3`.
