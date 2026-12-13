# The Programmer’s Guide to Apache Thrift

[![CI status](https://github.com/RandyAbernethy/ThriftBook/actions/workflows/examples.yml/badge.svg?branch=master)](https://github.com/RandyAbernethy/ThriftBook/actions/workflows/examples.yml)
[![Latest release](https://img.shields.io/github/v/release/RandyAbernethy/ThriftBook)](https://github.com/RandyAbernethy/ThriftBook/releases)

Examples for [The Programmer’s Guide to Apache Thrift](https://www.manning.com/books/programmers-guide-to-apache-thrift), by Randy Abernethy. The examples use the [Apache Thrift 0.25.0 release](https://thrift.apache.org/download) for the compiler and language runtimes.

- [Part I](part1) introduces Thrift, its architecture, and debugging.
- [Part II](part2) builds up transports, protocols, IDL, types, services, and servers.
- [Part III](part3) covers the language libraries, web services, and messaging.
- [Part IV](part4) covers [decoding limits](part4/TConfiguration/README.md),
  [per-RPC metadata with THeader](part4/THeader/README.md),
  [quantum-safe mutual TLS](part4/mtls/README.md), and
  [generating Markdown and Mermaid from IDL](part4/idl-docs/README.md).
- [Tools](tools) includes the development scripts and Thrift IDL highlighting.

Start with the [cross-language Hello lesson](part1/hello/README.md) to generate
bindings, run a Python server, and call it from another terminal. Each lesson
has its own manual commands and expected output. Open each new Bash terminal
in the repository root unless the lesson says otherwise.

## Ubuntu 24.04 toolchains

Use the [shared Thrift setup](#install-apache-thrift-on-ubuntu-2404), then follow
the guide for the language you want to run.

- [C and C++](part3/cpp/README.md)
- [Java, Maven, Ant, and Tomcat](part3/java/README.md)
- [Go](part3/go/README.md) and [Rust](part3/rust/README.md)
- [Node.js and browser JavaScript](part3/nodejs/README.md#ubuntu-2404-setup)
- [.NET](part3/cs/README.md#ubuntu-2404-setup)
- [Python, PHP, Perl, Ruby, and Haxe](part3/script/README.md)
- [RabbitMQ](part3/mq/README.md#ubuntu-2404-setup)

## Install Apache Thrift on Ubuntu 24.04

Install the packages used by the pinned Thrift compiler and native runtime build.

```sh
sudo apt update
sudo apt install ca-certificates curl git build-essential cmake bison flex \
  pkg-config libboost-dev libevent-dev libglib2.0-dev libssl-dev zlib1g-dev
```

If you need a checkout, run `git clone https://github.com/RandyAbernethy/ThriftBook.git`
and `cd ThriftBook`.

From the repository root, build and install the compiler and runtime files in
`.thrift`. The installer verifies the SHA-256 of the Apache source release.

```sh
bash tools/install-thrift.sh "$PWD/.thrift"
```

Run these exports from the repository root in each terminal where you will
build or run a lesson. Set them before changing into the lesson directory.

```sh
export PATH="$PWD/.thrift/bin:$PATH"
export CPPFLAGS="-I$PWD/.thrift/include"
export LDFLAGS="-L$PWD/.thrift/lib"
export LD_LIBRARY_PATH="$PWD/.thrift/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export THRIFT_SHARE="$PWD/.thrift/share/thrift"
thrift --version
```

The compiler reports `Thrift version 0.25.0`. The native lessons use the
headers and libraries under `.thrift`. The browser, Perl, and Haxe lessons
use runtime sources under `THRIFT_SHARE`.

## Build and test

From the repository root on Linux or WSL, use these commands to find, build,
and verify a lesson.

```sh
make examples
make build-example EXAMPLE=evolution
make check-example EXAMPLE=evolution
```

Named checks start and stop their own servers, select available ports, and
assert the documented response or error. The checks use the shared
[uv environment](part3/script/python/README.md) for their Python runner.
For a manual TCP run, set `THRIFT_PORT` in both terminals when the lesson
supports it. To try a pair
across machines or containers, make the server listen on a reachable interface
and set the client to that server's address. Some lessons show those addresses
as literals in the sources. The [sniffing lesson](part1/debugging/sniffing/README.md)
shows how to capture request and response traffic on the loopback interface.

On Linux or WSL with Podman and Trivy installed, build the development image and
run the core suite.

```sh
make check-image
podman run --rm localhost/thrift-book:0.25.0 make check
```

The image contains the compiler, C and C++ libraries, JDK 21, Maven, Ant,
Python 3, and uv. The build verifies downloaded release checksums and sets
the image’s OCI creation time from the actual build start. The image check
requires zero HIGH or CRITICAL findings in both the image and its unpacked
filesystem.

For the core native checks, follow the [Thrift](#install-apache-thrift-on-ubuntu-2404),
[Java](part3/java/README.md), and [Python](part3/script/python/README.md) setup
guides. Then run from the repository root.

```sh
make check
```

`make check` builds the native and Java examples, checks the IDL files, and runs
the core lessons. `make check-all` also runs the Go, Rust, HTTP interoperability,
and extended lessons.
To reuse build outputs for one lesson, run
`uv run --locked tools/check.py --example evolution --skip-build`.
For a Windows compiler, see [Apache’s release downloads](https://thrift.apache.org/download).

The [GitHub Actions workflow](.github/workflows/examples.yml) runs
`make check-all` on pushes and pull requests using a standard Ubuntu runner.
Standard runners are free for public repositories. See the workflow for exact
Ubuntu packages and toolchain setup, including the [browser](part3/js/README.md),
[scripting](part3/script/README.md), [web service](part3/ws/rest/README.md), and
[RabbitMQ](part3/mq/README.md) dependencies. For local servlet checks, set
`CATALINA_HOME` to a Tomcat 10.1 installation.

Some named checks exercise every language variant of a lesson. Install the
toolchains for those variants before running the automated check.

Individual C++ and Java builds still run from the example directory using
`make` or `ant`. Maven modules also build individually with `mvn verify`.
Generate Python bindings with `thrift --gen py <file>.thrift` before running a
Python client or server that uses that IDL.

For a first cross-language run, open two terminals in `part1/hello`. In one, run
`thrift --gen py hello.thrift` followed by `uv run hello_server.py`. In the
other, run `make && ./client`, `uv run hello_client.py`, or `ant run`.

## Part III examples

### Go and Rust

These standalone Hello examples use buffered TCP and the binary protocol on
`127.0.0.1:9090`. Each client calls `getMessage("world")` and prints `Hello world`.
Start one server at a time. Either client works with either server.

For [Go](part3/go/simple), use Go 1.26 or later. From `part3/go/simple`, generate
the bindings with `thrift --gen go:skip_remote hello.thrift`. Run
`go run ./server` in one terminal and `go run ./client` in another.

For [Rust](part3/rust/simple), use Rust and Cargo 1.89 or later.
From `part3/rust/simple`, run `mkdir -p gen-rs` and
`thrift --gen rs -out gen-rs hello.thrift`. Run `cargo run --locked --bin server`
in one terminal and `cargo run --locked --bin client` in another.

From the repository root, `make check-go-rust` generates the bindings, builds
the examples, and tests all four client and server combinations.

### Thrift over HTTP

The [C++](part3/cpp/http/README.md), [Go](part3/go/http/README.md), and
[Rust](part3/rust/http/README.md) clients send a Binary protocol Hello call in
an HTTP POST and print `Hello world!`. Run `make check-http` from the repository
root to test all nine client and server combinations. For manual runs, start
one server at a time or set a separate `THRIFT_PORT` for each pair.

### Node.js and browser JavaScript

Use Node.js 22 or later. Run `npm --prefix part3 ci` and
`npm --prefix part3 run build` from the repository root. The build uses the
browser runtime installed by `tools/install-thrift.sh` and defaults to
`/usr/local/share/thrift`.

Under `part3/nodejs`, run these server and client pairs in separate terminals.
Each pair uses the same port as some of the other pairs.

- `node helloServer.js` with `node helloClient.js` or `node helloQClient.js`.
  The promise client uses built-in JavaScript promises. Pair the callback client
  with `node helloServerBad.js` to demonstrate the error path.
- `node muxServer.js` with `node muxClient.js`.
- `node tradeServer.js` with `node tradeClient.js`. The client prints quotes
  periodically until you stop it.
- `node httpServer.js` with `node httpClient.js`. You can also generate the
  Python binding with `thrift --gen py hello.thrift` and run
  `uv run httpServer.py` as the server.

See [the browser examples](part3/js/README.md) for XHR, WebSockets, TLS, CORS,
and CSP.

### C# and .NET

The SDK-style project in `part3/cs` uses .NET 10 and the Thrift `netstd`
generator. Run the following from the repository root. Start the server and
client in separate terminals.

```sh
dotnet build part3/cs
dotnet run --project part3/cs --no-build -- hello-server
dotnet run --project part3/cs --no-build -- hello-client
```

Use `trade-server` and `trade-client 1` for a single poll of the compact protocol
named-pipe service. `trade-client` defaults to 100 polls.

### PHP, Perl, Ruby, and Haxe

These clients can share the Python Hello server. From
`part3/script/python/simple`, run `thrift --gen py hello.thrift`, then
`uv run hello_server.py 9095`.

- **PHP.** Follow the [PHP example instructions](part3/script/php/README.md).
- **Perl.** Install `Bit::Vector` and `Class::Accessor`. In
  `part3/script/perl`, run `thrift --gen perl ../hello.thrift`, set
  `PERL5LIB="${THRIFT_SHARE:-/usr/local/share/thrift}/perl"`, and run
  `perl HelloClient.pl`. To run `perl HelloServer.pl`, first stop the Python
  server.
- **Ruby.** Install the runtime with `gem install thrift -v 0.25.0`. In
  `part3/script/ruby`, run `thrift --gen rb ../hello.thrift` and
  `ruby hello_client.rb` or `ruby hello_client_acc.rb 1`. The accelerated client
  defaults to 100,000 calls. To run `ruby hello_server.rb`, first stop the Python
  server.
- **Haxe.** Install Haxe, Neko, and the `uuid` library with
  `haxelib install uuid 2.4.1`. In `part3/script/haxe`, run
  `thrift --gen haxe ../hello.thrift`,
  `haxe -cp "${THRIFT_SHARE:-/usr/local/share/thrift}/haxe" Hello.hxml`, and
  `neko hello.n`.

### Java web services and RabbitMQ

Build all eight Maven modules from the repository root with `mvn clean verify`.
In `part3/ws/rest/rest-server`, use `mvn exec:java` for the standalone Grizzly
server. For servlet examples, deploy the WARs below in Tomcat 10.1 on port 8080.
The WAR names set the paths used by the existing clients.

- `part3/ws/rest/rest-servlet/target/rest-server.war`
- `part3/ws/soap/soap-servlet/target/soap-server.war`
- `part3/ws/thrift-servlet/target/thrift-servlet.war`

For a single request, run `mvn exec:java -Dexec.args=1` from the REST client,
SOAP client, or Thrift servlet module. The clients default to the book’s
benchmark loops when called without an argument. The standalone REST server and
REST servlet both use the `/rest-server` path on port 8080, so use one at a time.

For messaging, start RabbitMQ on localhost port 5672. In `part3/mq`, run
`thrift --gen py trade_report.thrift`. Start either `uv run python -u QuoteMon.py` in
that directory or `mvn exec:java` in its built `trade_reader` module. Run
`uv run python -u QuoteGen.py` from `part3/mq` in a second terminal. The consumer
prints market quotes received from the broker.
