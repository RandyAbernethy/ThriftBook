# Rust Thrift over HTTP

The client sends a Binary protocol `getMessage` call in a `POST /` request.
The [HTTP transport](src/http_transport.rs) sends the bytes when the generated
client flushes. The server passes the request and reply bodies to Thrift's
Binary protocols and dispatches the call using [hello.thrift](hello.thrift).

From the repository root with Rust 1.89 or later, run

```sh
make check-example EXAMPLE=rust-http
```

To run it manually, generate bindings from this directory.

```sh
mkdir -p gen-rs
thrift --gen rs -out gen-rs hello.thrift
```

Start `cargo run --locked --bin server` in one terminal and run
`cargo run --locked --bin client` in another. The client prints `Hello world!`.

The endpoint defaults to `http://127.0.0.1:9090/`. Set `THRIFT_PORT` in both
terminals to use another port. The client and server also work with the
[C++](../../cpp/http/README.md) and [Go](../../go/http/README.md) HTTP examples.
