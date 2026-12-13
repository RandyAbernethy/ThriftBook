# Disk transports

Binary protocol over a local file transport.

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md).

## Run it yourself

### Build and run

```sh
cd part2/transports/disk
make file_trans
./file_trans
```

For the [Python](../../../part3/script/python/README.md) version, run `uv run file_trans.py` from this directory. For [Java](../../../part3/java/README.md), run `ant compile` and `ant run`.

The program writes and reads fields directly through the transport and Binary protocol.

The output includes the decoded `Trade(...)`.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=transport-disk
```
