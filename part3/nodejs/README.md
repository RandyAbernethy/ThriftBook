# Node.js services

Binary over buffered TCP for Hello. Binary over framed TCP for trades. JSON over buffered HTTP for the HTTP service.

The source IDLs are [hello.thrift](hello.thrift), [mux.thrift](mux.thrift), [trade.thrift](trade.thrift).

From the repository root with the [toolchain](../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=nodejs
```

Hello prints a greeting. The named check also verifies the deliberate Hello error and declared errors for invalid trades.

To run the programs yourself, first use `make build-example EXAMPLE=nodejs` from the root.
From this directory, run `node helloServer.js` and `node helloClient.js` in separate terminals. The multiplexed pair is `node muxServer.js` and `node muxClient.js`.
