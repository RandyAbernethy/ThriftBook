# Go Hello

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](hello.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=go
```

The client prints `Hello world`. `make check-go-rust` also tests interoperability with Rust.

To run the programs yourself, first use `make build-example EXAMPLE=go` from the root.
From this directory, run `go run ./server` and `go run ./client` in separate terminals after building. Use Go 1.26 or later.
