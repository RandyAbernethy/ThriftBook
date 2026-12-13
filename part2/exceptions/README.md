# Declared and transport exceptions

Binary protocol over buffered TCP for RPCs. The transport examples demonstrate local read and write errors.

The source IDL is [excep.thrift](excep.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../part3/cpp/README.md) and [Python](../../part3/script/python/README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part2/exceptions
thrift --gen cpp excep.thrift
make server
./server
```

### Terminal 2 — Build and run the client

```sh
cd part2/exceptions
make client
./client Halibut
./client Salmon
```

Halibut returns `received: 10`. Salmon triggers the declared `BadFish`
exception with error code 94. The server stays running for both requests.

### Trigger local transport errors

```sh
cd part2/exceptions
make trans_excep trans_excep_c
./trans_excep
./trans_excep_c
uv run trans_excep.py fail
./trans_excep_c fail
```

The Python error demo prints `TTransportException`. The final C command reports a write failure and exits with status 4. For another RPC client, run `thrift --gen py excep.thrift` and `uv run excep_client.py Salmon` while the server runs.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=exceptions
```
