# Interface definition language

These examples demonstrate the Apache Thrift Interface Definition Language and
illustrate the various types and interfaces that can be defined. The IDL compiler
generates interoperable code in any target languages from the same IDL source.

The source IDLs are [album.thrift](album.thrift), [const.thrift](const.thrift),
[fish_trade.thrift](fish_trade.thrift), [literals.thrift](literals.thrift),
[radio.thrift](radio.thrift), [radio_contest.thrift](radio_contest.thrift),
[store.thrift](store.thrift), [track.thrift](track.thrift),
[typedef.thrift](typedef.thrift), and [uuid_example.thrift](uuid_example.thrift).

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

### Generate UUID bindings for the recording catalog

```sh
cd part2/IDL
thrift --gen cpp uuid_example.thrift
thrift --gen py uuid_example.thrift
```

Find `recording_id` in `gen-cpp/uuid_example_types.h` and its reader in
`gen-py/recording_catalog/ttypes.py`. The C++ field uses `apache::thrift::TUuid`
and the Python protocol reader returns `uuid.UUID`.

The catalog uses the same UUID as the recording's ID and as the lookup key
in the service call. The source comments describe the format and wire encoding.
[RFC 9562 UUID format](https://www.rfc-editor.org/rfc/rfc9562.html#section-4) ·
[Thrift Binary protocol](https://github.com/apache/thrift/blob/v0.25.0/doc/specs/thrift-binary-protocol.md#universal-unique-identifier-encoding) ·
[Thrift Compact protocol](https://github.com/apache/thrift/blob/v0.25.0/doc/specs/thrift-compact-protocol.md#universal-unique-identifier-encoding)

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=idl
```
