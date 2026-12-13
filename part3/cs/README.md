# .NET Hello and trade stream

Binary over TCP for Hello. Compact over a named pipe for trade streaming.

The source IDLs are [hello.thrift](hello.thrift) and [tradeStream.thrift](tradeStream.thrift).

## Ubuntu 24.04 setup

Follow the [Apache Thrift setup](../../README.md#install-apache-thrift-on-ubuntu-2404).
Install the .NET 10 SDK from the [Ubuntu package feed](https://learn.microsoft.com/en-us/dotnet/core/install/linux-ubuntu-install#ubuntu-2404).

```sh
sudo apt update
sudo apt install dotnet-sdk-10.0
dotnet --version
thrift --version
```

The project restores the ApacheThrift runtime from NuGet during the build.

## Run it yourself

### Terminal 1 — Generate bindings, build both programs, and start the server

```sh
cd part3/cs
dotnet restore
dotnet msbuild -target:GenerateThrift -property:Configuration=Debug
dotnet build --no-restore
dotnet run --no-build -- hello-server
```

### Terminal 2 — Run the client

```sh
cd part3/cs
dotnet run --no-build -- hello-client
```

The `GenerateThrift` target calls `thrift --gen netstd:net10` for both
IDLs and puts the generated C# files under `obj/`. The build also runs
this target. The client prints `Hello Ginger` on TCP port 8585.
Stop the server with Ctrl+C.

### Terminal 1 — Start the trade server instead

```sh
cd part3/cs
dotnet run --no-build -- trade-server
```

### Terminal 2 — Read one trade over the named pipe

```sh
cd part3/cs
dotnet run --no-build -- trade-client 1
```

The trade includes `Halibut-SanFrancisco`. The named-pipe server and client run on the same machine.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=dotnet
```
