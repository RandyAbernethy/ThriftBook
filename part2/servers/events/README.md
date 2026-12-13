# Server events

Compact protocol over buffered TCP.

The source IDL is [simple.thrift](simple.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md).

## Run it yourself

### Terminal 1 — Generate, build, and run the server

```sh
cd part2/servers/events
thrift --gen cpp simple.thrift
make server
./server
```

### Terminal 2 — Build and run the client

```sh
cd part2/servers/events
make client
./client
```

The client receives a message of the day over port 9090. Watch the connection
and request events in Terminal 1. Enter `q` in the client to disconnect and press Enter
in the server terminal to stop it. Build and run `client2` with
`make client2` and `./client2` to try the alternate request.

For callbacks around individual RPCs, see [processor events](../../services/processor-events/README.md).

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=servers-events
```
