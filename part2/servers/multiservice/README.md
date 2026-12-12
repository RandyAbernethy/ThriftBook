# Multiple services on one server

Multiplexed JSON protocol over framed TCP.

The source IDLs are [simple.thrift](simple.thrift), [time.thrift](time.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=servers-multiservice
```

The client prints the time at the server and a message of the day.

To run the programs yourself, first use `make build-example EXAMPLE=servers-multiservice` from the root.
From this directory, run `ant runserver` and `ant runclient` in separate terminals. Enter `q` to exit.
