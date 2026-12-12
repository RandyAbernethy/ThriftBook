# Processor events

This C++ example attaches a `TProcessorEventHandler` to the generated
`SocialLookupProcessor`. The client uses the Binary protocol over buffered TCP.
The bindings come from the chapter’s [SocialLookup IDL](../simple/simple.thrift).

From the repository root, build the example and check the replies and callback
order with

```sh
make check-example EXAMPLE=processor-events
```

To run it manually, run `make` from this directory, start `./server` in one
terminal, and run `./client` in another. Both default to `127.0.0.1:9090`. Set
`THRIFT_PORT` in both terminals to use another port.

The client makes three calls on one connection and prints

```text
Site at rank 2: Twitter
Application exception: rank must be positive
Twitter rank: 2
```

The server gives each call its own ID and logs the ID, method, and callback.
Calls 1 and 3 follow the success trace. Call 2 throws an undeclared exception,
which the generated processor sends back as a `TApplicationException`.

```text
Success  getContext → preRead → postRead → preWrite → postWrite → freeContext
Failure  getContext → preRead → postRead → handlerError → freeContext
```

Processor events follow individual RPCs. The companion lesson shows hooks
that follow server and connection lifetimes. [Server events](../../servers/events/README.md)
