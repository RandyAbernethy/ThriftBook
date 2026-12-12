# Haxe Hello

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](../hello.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=haxe
```

The client prints `Hello World!`.

To run the programs yourself, first use `make build-example EXAMPLE=haxe` from the root.
From this directory, install Haxe, Neko, and `haxelib install uuid 2.4.1`. Start the Python Hello server on port 9095 and run `neko hello.n`.
