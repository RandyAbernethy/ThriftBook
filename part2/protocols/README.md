# Binary, Compact, and JSON protocols

The programs encode fields directly with Binary, Compact, or JSON over memory or file transports.

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../part3/cpp/README.md).

## Run it yourself

### Build and run

```sh
cd part2/protocols
make bin_mem bin_file_write proto_write_times
./bin_mem
./bin_file_write
./proto_write_times f b b
```

The memory example recovers its string. The buffered Binary benchmark writes 27,000,000 bytes to `data.benchmark`.

### Read the Binary file in Java

Follow the [Java setup](../../part3/java/README.md), then run these from
the lesson directory after the C++ file writer.

```sh
ant compile
ant runBinFileRead
```

With the [Python setup](../../part3/script/python/README.md), try
`uv run bin_mem.py`, `uv run bin_file_write.py`, or
`uv run json_file_write.py`. These programs call the protocol API directly.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=protocols
```
