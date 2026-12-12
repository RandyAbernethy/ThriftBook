# Server events

Compact protocol over buffered TCP.

The source IDL is [simple.thrift](simple.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=servers-events
```

The client receives a message of the day, and the server logs connection and request events.

To run the programs yourself, first use `make build-example EXAMPLE=servers-events` from the root.
From this directory, run `./server` in one terminal and `./client` or `./client2` in another. Enter `q` to exit.

For callbacks around individual RPCs, see the Services chapter’s [processor events example](../../services/processor-events/README.md).
