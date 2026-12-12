# Perl Hello

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](../hello.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=perl
```

The client prints a Hello reply. The named check pairs both ends with Python.

To run the programs yourself, first use `make build-example EXAMPLE=perl` from the root.
From this directory, install `Bit::Vector` and `Class::Accessor`. Set `PERL5LIB=${THRIFT_SHARE:-/usr/local/share/thrift}/perl`. Run `perl HelloServer.pl` and `perl HelloClient.pl` in separate terminals.
