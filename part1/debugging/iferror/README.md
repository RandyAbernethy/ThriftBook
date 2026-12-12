# An incompatible client

Binary protocol over buffered TCP.

The source IDLs are [hello_name.thrift](hello_name.thrift), [hello_name_old.thrift](hello_name_old.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=iferror
```

The current client prints `Hello Zaphod Beeblebrox`. The old client reports an incompatible response and exits with status 1.

To run the programs yourself, first use `make build-example EXAMPLE=iferror` from the root.
From this directory, run `python3 hello_server.py`, then run `./client` and `./client_old` in another terminal.
