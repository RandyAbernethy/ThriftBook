# Rust Hello

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](hello.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=rust
```

The client prints `Hello world`. `make check-go-rust` also tests interoperability with Go.

To run the programs yourself, first use `make build-example EXAMPLE=rust` from the root.
From this directory, run `cargo run --locked --bin server` and `cargo run --locked --bin client` in separate terminals after building. Use Rust 1.89 or later.
