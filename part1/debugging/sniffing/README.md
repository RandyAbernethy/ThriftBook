# Inspecting Hello traffic

Binary protocol over buffered TCP.

The source IDL is [hello_name.thrift](hello_name.thrift).

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md) and [Python](../../../part3/script/python/README.md).

## Run it yourself

### Terminal 1 — Generate the Python bindings and run the server

```sh
cd part1/debugging/sniffing
thrift --gen py hello_name.thrift
uv run hello_server.py
```

### Terminal 2 — Build and run the client

```sh
cd part1/debugging/sniffing
thrift --gen cpp hello_name.thrift
make client
./client
```

### Try the second client

With the server still running, use Terminal 2.

```sh
make client_bad
./client_bad
```

Both clients print `Hello Zaphod Beeblebrox`. The second demonstrates the
book’s problematic client behavior. To observe the traffic, install
`tcpdump` with `sudo apt install tcpdump`, then run the capture in a
third terminal while you invoke each client.

```sh
sudo tcpdump -i lo -nn -X 'tcp port 9090'
```

Stop the capture and server with Ctrl+C when you finish.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=sniffing
```
