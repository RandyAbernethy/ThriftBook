# Declared and transport exceptions

Binary protocol over buffered TCP for RPCs. The transport examples demonstrate local read and write errors.

The source IDL is [excep.thrift](excep.thrift).

From the repository root with the [toolchain](../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=exceptions
```

The RPC prints 10 for Halibut and reports the declared `BadFish` error 94 for
Salmon. The transport demo prints `TTransportException`.

To run the programs yourself, first use `make build-example EXAMPLE=exceptions` from the root.
From this directory, run `./server` and `./client Halibut` in separate terminals. Run `python3 trans_excep.py fail` for a transport exception.
