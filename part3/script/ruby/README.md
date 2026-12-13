# Ruby Hello

Binary protocol over buffered TCP. The source IDL is
[hello.thrift](../hello.thrift).

## Ubuntu 24.04 setup

Follow the [Apache Thrift setup](../../../README.md#install-apache-thrift-on-ubuntu-2404)
for the compiler. Install Ruby, the development headers for the native
extension, and the matching Thrift gem.

```sh
sudo apt update
sudo apt install ruby ruby-dev build-essential
gem install --user-install thrift -v 0.25.0 --no-document
ruby --version
ruby -rthrift -e 'puts "Thrift runtime available"'
```

## Run it yourself

### Terminal 1 — Generate the bindings and run the server

```sh
cd part3/script/ruby
thrift --gen rb ../hello.thrift
ruby hello_server.rb
```

### Terminal 2 — Run the two clients

```sh
cd part3/script/ruby
ruby hello_client.rb
ruby hello_client_acc.rb 1
```

The ordinary client prints a Hello reply. The accelerated client makes
one request and reports elapsed time. Both connect on port 9095. Stop
the server with Ctrl+C.

## Automated verification

Follow the [Python setup](../python/README.md) for the cross-language
check. From the repository root, run

```sh
make check-example EXAMPLE=ruby
```
