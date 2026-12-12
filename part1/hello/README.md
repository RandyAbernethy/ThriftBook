# Cross-language Hello

Binary protocol over buffered TCP.

The source IDLs are [hello.thrift](hello.thrift), [sail_stats.thrift](sail_stats.thrift).

From the repository root with the [toolchain](../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=hello
```

Each client prints a Hello reply.

To run the programs yourself, first use `make build-example EXAMPLE=hello` from the root.
From this directory, run `python3 hello_server.py` in one terminal. Run `./client`, `python3 hello_client.py`, or `ant run` in another.
