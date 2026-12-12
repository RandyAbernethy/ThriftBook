# Memory transports

Binary protocol over an in-memory transport.

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=transport-memory
```

Each program prints the decoded `Trade(...)`.

To run the programs yourself, first use `make build-example EXAMPLE=transport-memory` from the root.
From this directory, run `./mem_trans` or `python3 mem_trans.py`.
