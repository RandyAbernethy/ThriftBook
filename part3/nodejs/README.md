# Node.js services

Hello uses Binary over buffered TCP. The trade service uses Binary over
framed TCP. The HTTP service carries Thrift JSON.

The source IDLs are [hello.thrift](hello.thrift), [mux.thrift](mux.thrift),
and [trade.thrift](trade.thrift).

## Ubuntu 24.04 setup

Follow the [Apache Thrift setup](../../README.md#install-apache-thrift-on-ubuntu-2404)
for the compiler. Install Node.js 22 and npm with
[nvm](https://github.com/nvm-sh/nvm/tree/v0.40.4).

```sh
curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.4/install.sh | bash
export NVM_DIR="$HOME/.nvm"
. "$NVM_DIR/nvm.sh"
nvm install 22
node --version
npm --version
```

Use `nvm use 22` in both terminals if you keep multiple Node.js versions.
The npm lockfile specifies the JavaScript Thrift runtime.

## Run it yourself

Install the packages from the repository root.

```sh
npm --prefix part3 ci
```

### Terminal 1 — Generate the bindings and start the Hello server

```sh
cd part3/nodejs
thrift --gen js:node hello.thrift
node helloServer.js
```

### Terminal 2 — Run the callback and Promise clients

```sh
cd part3/nodejs
node helloClient.js
node helloQClient.js
```

The callback client prints `Hello Thurston Howell`, and the Promise
client prints several greetings. Stop the server with Ctrl+C before
changing examples.

### Other pairs to run

For the multiplexed service, generate `mux.thrift` using
`thrift --gen js:node mux.thrift`. Run `node muxServer.js` in Terminal 1
and `node muxClient.js` in Terminal 2. Look for both Hello and Bye replies.

For framed trades, run `thrift --gen js:node trade.thrift` and
`node tradeServer.js` in Terminal 1. Run `node tradeClient.js` in
Terminal 2 and stop it with Ctrl+C after it prints quotes.

For HTTP, run `node httpServer.js` in Terminal 1 and `node httpClient.js`
in Terminal 2. To try the Python HTTP server, follow the
[Python setup](../script/python/README.md), then run
`thrift --gen py hello.thrift` and `uv run httpServer.py` in Terminal 1
and reuse the Node.js HTTP client. The TCP examples default to port 8585.
HTTP defaults to port 9090.

To observe a deliberate error, replace the Hello server with
`node helloServerBad.js` and rerun `node helloClient.js`. The client
reports `Error from server: yikes!!` and exits with status 1.

## Automated verification

Follow the [Python setup](../script/python/README.md) to include the Python HTTP server. From the repository root, run

```sh
make check-example EXAMPLE=nodejs
```
