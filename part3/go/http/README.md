# Go Thrift over HTTP

The client sends a Binary protocol `getMessage` call in a `POST /` request.
The server uses `net/http` and Thrift's HTTP handler to dispatch the request
through the bindings from [hello.thrift](hello.thrift).

From the repository root with Go 1.26 or later, run

```sh
make check-example EXAMPLE=go-http
```

To run it manually, generate bindings from this directory.

```sh
thrift --gen go:skip_remote hello.thrift
```

Start `go run ./server` in one terminal and run `go run ./client` in another.
The client prints `Hello world!`.

The endpoint defaults to `http://127.0.0.1:9090/`. Set `THRIFT_PORT` in both
terminals to use another port. The client and server also work with the
[C++](../../cpp/http/README.md) and [Rust](../../rust/http/README.md) HTTP examples.
