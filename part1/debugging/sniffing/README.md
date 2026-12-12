# Inspecting Hello traffic

Binary protocol over buffered TCP.

The source IDL is [hello_name.thrift](hello_name.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=sniffing
```

Both clients print `Hello Zaphod Beeblebrox`. The latter illustrates the book's problematic client behavior.

To run the programs yourself, first use `make build-example EXAMPLE=sniffing` from the root.
From this directory, run `python3 hello_server.py`, then run `./client` or `./client_bad` in another terminal.
