# C++ Thrift over HTTP

The client sends a `POST /` request containing a Binary protocol message. The
server decodes it with the bindings from [hello.thrift](hello.thrift) and
returns a Binary protocol reply with `Content-Type: application/x-thrift`.

From the repository root, build and verify the pair with

```sh
make check-example EXAMPLE=cpp-http
```

To run it manually, run `make` from this directory. Start `./server` in one
terminal and run `./client` in another. The client prints `Hello world!`.

The endpoint defaults to `http://127.0.0.1:9090/`. Set `THRIFT_PORT` in both
terminals to use another port. The client and server also work with the
[Go](../../go/http/README.md) and [Rust](../../rust/http/README.md) HTTP examples.
