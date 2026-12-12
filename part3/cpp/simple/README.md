# C++ Hello

The socket pair uses the Binary protocol over buffered TCP. The [HTTP lesson](../http/README.md) uses the same RPC over HTTP.

The source IDL is [hello.thrift](hello.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=cpp-simple
```

Each pair prints a Hello reply.

To run the programs yourself, first use `make build-example EXAMPLE=cpp-simple` from the root.
From this directory, use `./server` with `./client`.
The original `make -f makefile_http` command still builds `./httpserver` and `./httpclient` here.
