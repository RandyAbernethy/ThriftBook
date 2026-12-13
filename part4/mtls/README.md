# Quantum-safe mutual TLS

This example demonstrates Apache Thrift mTLS. A Rust server is used to support
the simple Greeting interface over mTLS and a Python client is configured to
call it. The [Thrift IDL](mtls.thrift) uses the Binary protocol over a buffered
TLS socket. In mutual TLS (mTLS), each peer proves it holds the private key for
its certificate.

Python checks for the server's `localhost` DNS name, and Rust checks for
the client's `python-client.localhost` DNS identity. Both names are verified
in the certificate's Subject Alternative Name (SAN). The client identity is
a label that Rust verifies in the certificate. Only `127.0.0.1` is used to
connect.

Both peers trust the same root CA. The CA, client and server keys and
certificates are all created in the walk through.

This example uses quantum-safe public-key cryptography. **ML-DSA-65** signs
the CA and leaf certificates and authenticates both peers in the TLS 1.3
handshake. **X25519MLKEM768** establishes the session keys by combining
classical X25519 with post-quantum ML-KEM-768. Both programs require this
hybrid group. [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final) ·
[TLS 1.3 hybrid key agreement](https://www.rfc-editor.org/rfc/rfc10024.html)

## Ubuntu 24.04 or WSL setup

Use the [Thrift compiler](../../README.md#install-apache-thrift-on-ubuntu-2404),
[Rust](../../part3/rust/README.md), and [uv](../../part3/script/python/README.md)
setup guides.

### Why the client uses Python 3.15

Python 3.15 added the quantum safe standard-library `ssl` methods this client
uses. `SSLContext.set_groups()` requires the `X25519MLKEM768` key exchange
group. `set_client_sigalgs()` and `set_server_sigalgs()` require ML-DSA-65
for both peers. The client also uses the new `SSLSocket` methods to print
the group and signature algorithms that TLS negotiated. The Python build's
OpenSSL library implements the algorithms.
[Python 3.15 TLS API](https://docs.python.org/3.15/whatsnew/3.15.html#ssl)

This walkthrough uses the stable **CPython 3.15.3** build bundled with
OpenSSL 3.5.10. Use **uv 0.13.15 or newer** to download this build. Check with
`uv --version`. If you installed uv using its standalone installer, upgrade
with `uv self update`. [uv 0.13.15 release](https://github.com/astral-sh/uv/releases/tag/0.13.15)

From the repository root, enter the lesson directory and install a local
OpenSSL. The script builds the pinned OpenSSL 3.5.10 release in `.openssl`.
Its command-line tool creates the certificates and Cargo links the server
against its libraries.

```sh
sudo apt update
sudo apt install build-essential ca-certificates curl perl
cd part4/mtls
bash install-openssl.sh
uv python install 3.15.3
```

## Create the CA and self-signed public key certificate (`ca.pem`)

Run these commands from the lesson directory. The CA's private key signs the
certificates. Its self-signed public certificate, `ca.pem`, is the trust
anchor loaded by both programs.

```sh
umask 077
mkdir certs
.openssl/bin/openssl genpkey -algorithm ML-DSA-65 -out certs/ca.key
.openssl/bin/openssl req -new -x509 -key certs/ca.key -out certs/ca.pem \
  -subj '/CN=ThriftBook mTLS Demo CA' -days 30 \
  -config certificates.cnf -extensions root_ca
```

## Rust server key and CSR

Generate the server's key pair, then create a certificate signing request
(CSR) containing its public key. The CA verifies the request and signs
`server.pem`, a certificate for that key. The `server` profile in
[certificates.cnf](certificates.cnf) supplies the `localhost` Subject
Alternative Name (SAN) and the `serverAuth` purpose.

```sh
.openssl/bin/openssl genpkey -algorithm ML-DSA-65 -out certs/server.key
.openssl/bin/openssl req -new -key certs/server.key -out certs/server.csr \
  -subj '/CN=localhost' -config certificates.cnf
.openssl/bin/openssl x509 -req -in certs/server.csr -out certs/server.pem \
  -CA certs/ca.pem -CAkey certs/ca.key -days 7 \
  -extfile certificates.cnf -extensions server
```

## Python client key and CSR

Generate a separate key pair and have the same CA issue a certificate from
the client's CSR. The `client` profile supplies the `python-client.localhost`
SAN and the `clientAuth` purpose.

```sh
.openssl/bin/openssl genpkey -algorithm ML-DSA-65 -out certs/client.key
.openssl/bin/openssl req -new -key certs/client.key -out certs/client.csr \
  -subj '/CN=python-client.localhost' -config certificates.cnf
.openssl/bin/openssl x509 -req -in certs/client.csr -out certs/client.pem \
  -CA certs/ca.pem -CAkey certs/ca.key -days 7 \
  -extfile certificates.cnf -extensions client
```

Each peer keeps its own `.key` file and presents its signed `.pem` file.
With a separate CA machine, each peer sends its `.csr` and receives its
certificate and `ca.pem`. The CA keeps `ca.key` for signing.

To check both certificates before running the programs, verify the trust
chain, purpose, and DNS name. OpenSSL prints `OK` for each certificate.

```sh
.openssl/bin/openssl verify -CAfile certs/ca.pem -purpose sslserver \
  -verify_hostname localhost certs/server.pem
.openssl/bin/openssl verify -CAfile certs/ca.pem -purpose sslclient \
  -verify_hostname python-client.localhost certs/client.pem
```

## Run the client and server

### Terminal 1 — Generate the Rust bindings, build, and start the server

In `part4/mtls`, run the following. The server listens on `127.0.0.1:9090`.

```sh
mkdir -p gen-rs
thrift --gen rs -out gen-rs mtls.thrift
cargo build --locked
./target/debug/thriftbook-mtls
```

### Terminal 2 — Generate the Python bindings and run the client

Open the second terminal in `part4/mtls`. uv uses the shared Thrift runtime in
a temporary environment with the managed CPython 3.15.3 interpreter.

```sh
thrift --gen py mtls.thrift
uv run --python 3.15.3 client.py
```

The client prints the reply, the negotiated key exchange group, and the
signature algorithms used to authenticate both peers.

```text
Hello, Thrift!
TLSv1.3 / X25519MLKEM768
TLS signatures: server mldsa65, client mldsa65
```

The Rust terminal reports the authenticated client and the `hello` request.
Press Ctrl+C in that terminal to stop the server.

If building `thrift` fails with `AttributeError: module 'builtins' has no
attribute 'sentinel'`, check for a Python 3.15 alpha with
`uv python list --only-installed`. Early alpha builds lacked `builtins.sentinel`,
which the current build dependencies expect on Python 3.15. Update uv, install
`3.15.3` using the setup command above, and retry the client with your existing
certificates.

## Automated verification

From the repository root, run `make check-example EXAMPLE=mtls`. The check
creates temporary certificates and chooses an available port. It checks the
reply and negotiated algorithms, then verifies rejection of a wrong server
name, a missing client certificate, a valid client certificate with the
wrong SAN, and classical-only key exchange.
