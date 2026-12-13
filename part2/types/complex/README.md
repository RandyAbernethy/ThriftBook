# Complex types

Binary protocol over a local file transport.

The source IDL is [radio_observation.thrift](radio_observation.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [Java](../../../part3/java/README.md) and [Python](../../../part3/script/python/README.md).

## Run it yourself

### Generate the Java bindings and write the observation

```sh
cd part2/types/complex
thrift --gen java:generated_annotations=suppress radio_observation.thrift
ant compile
java -cp 'target/classes:../../../target/ant-lib/*' DiskSer write bmp
```

The Java writer saves a Binary protocol record in `data`. From the same
directory, read it first in Java and then in Python.

```sh
java -cp 'target/classes:../../../target/ant-lib/*' DiskSer read
thrift --gen py radio_observation.thrift
uv run disk_ser.py
```

Both readers print the `Arecibo` observation.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=types-complex
```
