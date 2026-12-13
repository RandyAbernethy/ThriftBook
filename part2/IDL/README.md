# Interface definition language

The fragments exercise the compiler and do not open a transport.

The source IDLs are [album.thrift](album.thrift), [const.thrift](const.thrift), [fish_trade.thrift](fish_trade.thrift), [literals.thrift](literals.thrift), [radio.thrift](radio.thrift), [radio_contest.thrift](radio_contest.thrift), [store.thrift](store.thrift), [track.thrift](track.thrift), [typedef.thrift](typedef.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Apache Thrift](../../README.md#install-apache-thrift-on-ubuntu-2404).

## Run it yourself

### Generate C++ code from the album IDL

```sh
cd part2/IDL
thrift -r --gen cpp album.thrift
ls gen-cpp
```

Open `gen-cpp/album_types.h` to compare the generated declarations with the
IDL. The `-r` flag also processes included IDLs. To try every fragment,
run `for idl in *.thrift; do thrift --gen cpp "$idl" || break; done`.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=idl
```
