# Perl Hello

Binary protocol over buffered TCP. The source IDL is
[hello.thrift](../hello.thrift).

## Ubuntu 24.04 setup

Follow the [Apache Thrift setup](../../../README.md#install-apache-thrift-on-ubuntu-2404)
to install the compiler and matching Perl runtime sources. Install the
modules used by that runtime.

```sh
sudo apt update
sudo apt install perl libbit-vector-perl libclass-accessor-perl
perl -MBit::Vector -MClass::Accessor -e 'print "Perl dependencies available\n"'
```

## Run it yourself

### Terminal 1 — Generate the bindings and run the server

```sh
cd part3/script/perl
thrift --gen perl ../hello.thrift
export PERL5LIB="${THRIFT_SHARE:-/usr/local/share/thrift}/perl${PERL5LIB:+:$PERL5LIB}"
perl HelloServer.pl
```

### Terminal 2 — Run the client

```sh
cd part3/script/perl
export PERL5LIB="${THRIFT_SHARE:-/usr/local/share/thrift}/perl${PERL5LIB:+:$PERL5LIB}"
perl HelloClient.pl
```

The client prints `Hello World!`. Each process needs the same runtime
path. The server listens on port 9095. To try a Python client, generate
its bindings using the [Python lesson](../python/simple/README.md) and
run `uv run hello_client.py 9095` from that lesson directory.

## Automated verification

Follow the [Python setup](../python/README.md) for the cross-language
check. From the repository root, run

```sh
make check-example EXAMPLE=perl
```
