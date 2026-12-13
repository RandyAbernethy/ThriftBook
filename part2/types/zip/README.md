# Compressed files

Binary protocol over a zlib-compressed file transport.

The source IDL is [radio_observation.thrift](radio_observation.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md),
[Java](../../../part3/java/README.md), and [Python](../../../part3/script/python/README.md).

## Run it yourself

### Write an uncompressed observation

```sh
cd part2/types/complex
thrift --gen java:generated_annotations=suppress radio_observation.thrift
ant -Darg0=write -Darg1=bmp run
```

From the repository root, open the compression lesson and build the C++
program. It reads `data` and writes `data.z`. The Python reader decodes
the compressed file.

### Compress the file and read it in Python

```sh
cd part2/types/zip
cp ../complex/data data
thrift --gen cpp radio_observation.thrift
make disk_ser_z
./disk_ser_z data
thrift --gen py radio_observation.thrift
uv run disk_ser_z.py
```

The C++ verification and Python reader both recover the `Arecibo`
observation. To try the Java compressed writer and reader in the same
directory, run `ant write` and then `ant read`.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=types-zip
```
