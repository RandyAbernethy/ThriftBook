# Decoding limits and TConfiguration

All language examples use the [same IDL](limits.thrift) with the Binary protocol
over framed TCP. The interface implemented by the servers has a single `count_values()`
function that counts the integers in the `Sample` parameter. The normal client request
contains two integers and returns `Accepted: 2`. Each rejection case sends a valid
request with data that exceeds a server limit during decoding.

Limits apply at different points in the read path.

- A **message size** limit sets the byte budget for reading a message. Go also
  uses it as an upper bound for the size of a frame.
- A **frame size** limit checks the length announced in the four-byte frame
  header. The announced length covers the frame payload in bytes.
- A **nesting depth** limit checks how many levels of structures the decoder
  has entered. The Rust example includes the generated RPC argument structure
  in that count.
- A **container size** limit counts elements in a list, set, or map. In Go,
  `MaxContainerSize` lets the decoder reject a list even when its encoded
  bytes fit comfortably within the frame budget.

The knobs and their defaults depend on the binding and protocol. [Thrift configuration specification](https://github.com/apache/thrift/blob/v0.25.0/doc/specs/thrift-tconfiguration.md)

## Before you start

Follow the [Apache Thrift 0.25.0 setup](../../README.md#install-apache-thrift-on-ubuntu-2404)
and the Ubuntu 24.04 guide for the language you want to run.
[Python](../../part3/script/python/README.md), [Go](../../part3/go/README.md),
[Rust](../../part3/rust/README.md), and [Node.js](../../part3/nodejs/README.md#ubuntu-2404-setup)
cover the runtime and build tools. The TypeScript project's `npm ci` also
installs the pinned TypeScript compiler and Thrift type declarations.

The servers listen on `127.0.0.1:9090`. Run one at a time, or set `THRIFT_PORT`
in both terminals to use another port. Stop the server with Ctrl+C when
finished. Each client command opens a new connection. The normal cases exit
with status 0, and the rejected cases exit with status 1.

## Run it yourself

### Python

The [server](python/server.py) sets a 128-byte frame cap through
`TFramedTransportFactory` and a 32-byte string cap through
`TBinaryProtocolFactory`. The frame case sends a 192-byte note. The string
case sends a 40-byte note in a frame that fits.

Open two terminals in the `part4/TConfiguration/python` directory with `thrift`
and `uv` available. uv picks up the shared Python environment in both terminals.

#### Terminal 1 — Generate the bindings and run the server

```sh
thrift --gen py ../limits.thrift
uv run server.py
```

#### Terminal 2 — Run the normal request

```sh
uv run client.py
```

After you see `Accepted: 2`, use the same client terminal to try the two
requests that exceed the limits.

```sh
uv run client.py frame
uv run client.py string
```

The Python interpreter loads the client and server code with their bindings
from `gen-py/`. For the rejected calls, the client loses the connection before
receiving a reply. The server log shows which limit was exceeded.

### Go

Start both terminals at the repository root.

The [server](go/server/main.go) passes one `TConfiguration` to its transport
and protocol factories. It sets `MaxMessageSize` to 256 bytes, `MaxFrameSize`
to 300 bytes, and `MaxContainerSize` to four elements. The implementation
uses the smaller of the two byte limits for the frame. [Go TConfiguration](https://pkg.go.dev/github.com/apache/thrift@v0.25.0/lib/go/thrift#TConfiguration)

#### Terminal 1 — Generate the bindings, build the server, and start it

```sh
cd part4/TConfiguration/go
thrift --gen go:skip_remote ../limits.thrift
mkdir -p target
go build -o target/server ./server
./target/server
```

#### Terminal 2 — Build and run the client

```sh
cd part4/TConfiguration/go
go build -o target/client ./client
./target/client normal
./target/client message
./target/client container
```

The `message` request arrives in a 276-byte frame. The server logs
`Incorrect frame size (276)` and closes the connection. The `container`
request has five integers. Its frame fits, and the client receives a
protocol error reporting that five elements exceed the limit of four.
Raise `MaxContainerSize` to five and rebuild the server to see the same
request return `Accepted: 5`. Restore the original limit before running
the automated check.

### Rust

Start both terminals at the repository root.

The [server](rust/src/bin/server.rs) builds a `TConfiguration` and passes it
to `TBinaryInputProtocol::with_config`. It sets `max_recursion_depth` to four
and uses the framed transport with its default frame cap. The server handles
one call per connection, constructing a fresh decoder each time.

#### Terminal 1 — Generate the bindings, build the server, and start it

```sh
cd part4/TConfiguration/rust
mkdir -p gen-rs
thrift --gen rs -out gen-rs ../limits.thrift
cargo build --locked --bin server
./target/debug/server
```

#### Terminal 2 — Build and run the client

```sh
cd part4/TConfiguration/rust
cargo build --locked --bin client
./target/debug/client normal
./target/debug/client depth
```

The `depth` request contains four nested `Sample` structures inside the RPC
argument structure. The client receives an application exception containing
`Maximum recursion depth 4 exceeded`.

### TypeScript

Start both terminals at the repository root.

The [server](typescript/server.ts) uses the Node.js Thrift runtime with
`TFramedTransport` and the `maxLength` server option. Its 128-byte cap rejects
the request with a 192-byte note. The compiler generates the JavaScript
bindings and their TypeScript declarations from the same IDL.

#### Terminal 1 — Generate the bindings, compile both programs, and start the server

```sh
cd part4/TConfiguration/typescript
npm ci
thrift --gen js:node,ts ../limits.thrift
npm run build
node target/server.js
```

#### Terminal 2 — Run the client

```sh
cd part4/TConfiguration/typescript
node target/client.js normal
node target/client.js frame
```

The frame case closes the client connection before a reply arrives. The
server reports that the frame exceeds the 128-byte cap.

## Automated build and verification

With all four toolchains active, run from the repository root.

```sh
make build-example EXAMPLE=tconfiguration
make check-example EXAMPLE=tconfiguration
```

The check starts each server on an available local port. It sends a normal
request, verifies the expected errors and exit statuses for the rejected
requests, and sends another normal request. It also checks the server log to
confirm that only the two normal requests reached the handler.
`make check-extended` and `make check-all` include this lesson in CI.
