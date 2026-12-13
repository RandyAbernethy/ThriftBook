# Per-RPC metadata with THeader

Run one Go server and call it from Go, Python, Rust, and TypeScript. Each
client calls `hello("Thrift")` and sends a distinct `request-id` in the Thrift
header. The server reads the ID from its request context, logs it, and echoes
it in the reply header. The only argument in the [shared IDL](greeting.thrift)
is the name. Each client reads and verifies the returned ID separately from
the greeting.

THeader frames a Binary or Compact message over TCP. The frame starts with
a four-byte length, the `0x0fff` magic value, flags, a sequence number, and
the header size in four-byte units. The variable header contains the payload
protocol ID, transform IDs when used, and metadata such as `request-id`.
The encoded RPC payload follows the padded header. The Python client uses
Compact. The other clients use Binary. All four use untransformed frames, and
the Go server chooses the payload protocol from each incoming frame. The
request IDs in this lesson are client-supplied correlation labels.
[Apache Thrift header format](https://github.com/apache/thrift/blob/v0.25.0/doc/specs/HeaderFormat.md)

## Before you start

Install [Apache Thrift 0.25.0](../../README.md#install-apache-thrift-on-ubuntu-2404)
and follow the [Go setup](../../part3/go/README.md) for the server. For the other
clients, follow the [Python](../../part3/script/python/README.md),
[Rust](../../part3/rust/README.md), or [Node.js](../../part3/nodejs/README.md#ubuntu-2404-setup)
setup. Start each terminal in the repository root.

The server listens on `127.0.0.1:9090`. Set `THRIFT_PORT` in both terminals to
use another port. Stop the server with Ctrl+C when finished.

## Terminal 1 — Generate the Go bindings and run the server

```sh
cd part4/THeader/go
thrift --gen go:skip_remote ../greeting.thrift
mkdir -p target
go build -o target/server ./server
./target/server
```

The [Go handler](go/server/main.go) uses `thrift.GetHeader` to read the
request ID and `GetResponseHelper` to set the reply header.

## Terminal 2 — Generate bindings and call the server

Choose any client below. Each prints `Hello, Thrift!` followed by the echoed
request ID. For example, the Go client prints `request-id: go-001` and the
server logs `Handled hello with request-id="go-001"`.

### Go

The Go client uses the bindings generated in Terminal 1. It puts the ID on
the call context and reads the reply metadata from `LastResponseMeta_`.

```sh
cd part4/THeader/go
go build -o target/client ./client
./target/client
```

### Python

The Python client sets and reads byte-string headers through
`THeaderProtocol`. The shared uv environment supplies the Thrift runtime.
It clears the outgoing headers and calls the server again on the same
connection. The greeting stays the same, and the client prints
`Second call: no request-id`.

```sh
cd part4/THeader/python
thrift --gen py ../greeting.thrift
uv run client.py
```

### Rust

The Rust runtime has Binary and Compact protocols. The lesson's
[framing adapter](rust/src/header.rs) wraps the generated client's Binary
message in a THeader frame and unwraps a single reply. The adapter supports
Binary frames without transforms and caps frames at 64 KiB.

```sh
cd part4/THeader/rust
mkdir -p gen-rs
thrift --gen rs -out gen-rs ../greeting.thrift
cargo build --locked
./target/debug/thriftbook-theader
```

### TypeScript

The TypeScript client uses the Node.js runtime's `THeaderProtocol` and
`TBufferedTransport`. It passes each complete reply frame to the native
header decoder so the header can span multiple TCP reads.

```sh
cd part4/THeader/typescript
npm ci
thrift --gen js:node,ts ../greeting.thrift
npm run build
node target/client.js
```

## Automated build and verification

From the repository root, with all four toolchains installed, run these
commands to build and check the lesson.

```sh
make build-example EXAMPLE=theader
make check-example EXAMPLE=theader
```

The check starts one Go server on an available port. It verifies each
greeting, the echoed header, and the matching server log entry.
`make check-all` includes this lesson in CI.
