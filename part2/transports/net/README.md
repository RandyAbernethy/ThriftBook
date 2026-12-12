# Socket transports

Raw HTTP over a Thrift socket transport.

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=transport-net
```

The client prints an HTTP `200 OK` response.

To run the programs yourself, first use `make build-example EXAMPLE=transport-net` from the root.
From this directory, run `python3 -m http.server 8080 --bind 127.0.0.1` in one terminal and `./sock_trans 8080` in another.
