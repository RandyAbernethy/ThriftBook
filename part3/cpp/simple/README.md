# C++ Hello

Binary protocol over buffered TCP for the socket pair and over HTTP for the HTTP pair.

The source IDL is [hello.thrift](hello.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=cpp-simple
```

Each pair prints a Hello reply.

To run the programs yourself, first use `make build-example EXAMPLE=cpp-simple` from the root.
From this directory, use `./server` with `./client`, or `./httpserver` with `./httpclient`.
