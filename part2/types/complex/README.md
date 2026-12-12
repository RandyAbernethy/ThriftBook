# Complex types

Binary protocol over a local file transport.

The source IDL is [radio_observation.thrift](radio_observation.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=types-complex
```

The decoded observations include `Arecibo`.

To run the programs yourself, first use `make build-example EXAMPLE=types-complex` from the root.
From this directory, run `ant -Darg0=write -Darg1=bmp run` and `python3 disk_ser.py`, or use the named check to write the file in Java and read it in both languages.
