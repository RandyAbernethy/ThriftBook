# Interface definition language

The fragments exercise the compiler and do not open a transport.

The source IDLs are [album.thrift](album.thrift), [const.thrift](const.thrift), [fish_trade.thrift](fish_trade.thrift), [literals.thrift](literals.thrift), [radio.thrift](radio.thrift), [radio_contest.thrift](radio_contest.thrift), [store.thrift](store.thrift), [track.thrift](track.thrift), [typedef.thrift](typedef.thrift).

From the repository root with the [toolchain](../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=idl
```

The compiler accepts the chapter's IDLs.

From this directory, run `thrift -r --gen cpp album.thrift` to inspect the generated types for the album schema.
