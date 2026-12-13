# Haxe Hello

Binary protocol over buffered TCP. The source IDL is
[hello.thrift](../hello.thrift).

## Ubuntu 24.04 setup

Follow the [Python setup](../python/README.md) for the Hello server. The
shared Thrift install also provides the Haxe runtime sources through
`THRIFT_SHARE`. Install the compiler and the Neko runtime.

```sh
sudo apt update
sudo apt install haxe neko
mkdir -p "$HOME/.local/share/haxelib"
haxelib setup "$HOME/.local/share/haxelib"
haxelib install uuid 2.4.1 --quiet
haxe --version
neko -version
```

## Run it yourself

### Terminal 1 — Generate the Python bindings and run the server

```sh
cd part3/script/python/simple
thrift --gen py hello.thrift
uv run hello_server.py 9095
```

### Terminal 2 — Generate, compile, and run the Haxe client

```sh
cd part3/script/haxe
thrift --gen haxe ../hello.thrift
haxe -cp "${THRIFT_SHARE:-/usr/local/share/thrift}/haxe" Hello.hxml
neko hello.n
```

The client prints `Hello World!`. Stop the Python server with Ctrl+C.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=haxe
```
