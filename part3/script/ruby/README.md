# Ruby Hello

Binary protocol over buffered TCP.

The source IDL is [hello.thrift](../hello.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=ruby
```

The client prints a Hello reply. The accelerated client reports the elapsed time.

To run the programs yourself, first use `make build-example EXAMPLE=ruby` from the root.
From this directory, install `gem install thrift -v 0.25.0`. Run `ruby hello_server.rb` and `ruby hello_client.rb` in separate terminals. Try `ruby hello_client_acc.rb 1` for the accelerated client.
