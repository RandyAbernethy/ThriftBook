# Memory transports

Binary protocol over an in-memory transport.

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md).

## Run it yourself

### Build and run

```sh
cd part2/transports/memory
make mem_trans
./mem_trans
```

For the [Python](../../../part3/script/python/README.md) version, run `uv run mem_trans.py` from this directory. For [Java](../../../part3/java/README.md), run `ant compile` and `ant run`.

The program writes and reads fields directly through the transport and Binary protocol.

The output includes the decoded `Trade(...)`.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=transport-memory
```
