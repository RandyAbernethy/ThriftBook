# .NET Hello and trade stream

Binary over TCP for Hello. Compact over a named pipe for trade streaming.

The source IDLs are [hello.thrift](hello.thrift), [tradeStream.thrift](tradeStream.thrift).

From the repository root with the [toolchain](../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=dotnet
```

The client prints `Hello Ginger` or a `Halibut-SanFrancisco` quote.

To run the programs yourself, first use `make build-example EXAMPLE=dotnet` from the root.
From this directory, run `dotnet run --no-build -- hello-server` and `dotnet run --no-build -- hello-client` in separate terminals. Use `trade-server` and `trade-client 1` for the pipe.
