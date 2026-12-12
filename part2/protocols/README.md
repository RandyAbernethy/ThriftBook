# Binary, Compact, and JSON protocols

The programs encode fields directly with Binary, Compact, or JSON over memory or file transports.

From the repository root with the [toolchain](../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=protocols
```

The memory example recovers its string. The buffered Binary benchmark writes 27,000,000 bytes to `data.benchmark`.

To run the programs yourself, first use `make build-example EXAMPLE=protocols` from the root.
From this directory, run `./bin_mem` and `./proto_write_times f b b`.
