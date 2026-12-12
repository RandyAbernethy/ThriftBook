# Compressed files

Binary protocol over a zlib-compressed file transport.

The source IDL is [radio_observation.thrift](radio_observation.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=types-zip
```

Both readers recover the `Arecibo` observation.

To run the programs yourself, first use `make build-example EXAMPLE=types-zip` from the root.
From this directory, use the named check to generate the input observation file, compress it, and read it in Python and Java.
