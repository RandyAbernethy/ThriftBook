# Disk transports

Binary protocol over a local file transport.

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=transport-disk
```

Each program prints the decoded `Trade(...)`.

To run the programs yourself, first use `make build-example EXAMPLE=transport-disk` from the root.
From this directory, run `./file_trans` or `python3 file_trans.py`.
