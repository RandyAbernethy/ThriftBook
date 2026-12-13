# Browser JavaScript examples

The [Hello](hello.thrift) and [declared exception](helloExc.thrift) IDLs use
Thrift JSON over HTTP or WebSockets.

## Prerequisites

Follow the [Node.js setup](../nodejs/README.md#ubuntu-2404-setup). The browser
needs the JavaScript Thrift runtime installed by the shared Thrift setup. Run
the shell setup in the terminal where you generate the bindings so that
`THRIFT_SHARE` points to the runtime files.

## Run it yourself

### Terminal 1 — Generate the server and browser bindings and start the server

From the repository root, run

```sh
npm --prefix part3 ci
cd part3/js
thrift --gen js:node hello.thrift
thrift --gen js:node helloExc.thrift
thrift --gen js hello.thrift
thrift --gen js helloExc.thrift
mkdir -p gen-js/jquery
thrift --gen js:jquery -out gen-js/jquery helloExc.thrift
cp "${THRIFT_SHARE:-/usr/local/share/thrift}/thrift.js" gen-js/
cp ../node_modules/jquery/dist/jquery.min.js gen-js/
node hello.js
```

### Browser — Run the client

Open [hello.html](http://localhost:9090/hello.html),
[helloAsync.html](http://localhost:9090/helloAsync.html), or
[hellows.html](http://localhost:9090/hellows.html). Enter `Ginger` and
select **Get Message**. Each page displays `Hello Ginger`. The pages
exercise synchronous XHR, asynchronous XHR, and a WebSocket, respectively.
Use the browser’s Network tab to see the HTTP requests and WebSocket frames.

### Other browser examples

- **Declared exceptions and jQuery.** Start `node helloExc.js` and open
  [helloExc.html](http://localhost:9099/helloExc.html) or
  [helloJq.html](http://localhost:9099/helloJq.html). Submit an empty name to
  see the declared exception.
- **CORS.** Run `node cors.js 9099` and `node cors.js 9098` in separate
  terminals. Open [cors.html](http://localhost:9098/cors.html).
- **Content Security Policy.** Keep `node cors.js 9099` running. Use
  `node csp.js 9098` or `node cspXFrame.js 9098` to serve
  [helloCsp.html](http://localhost:9098/helloCsp.html). The second variant adds
  the `X-Frame-Options` response header.
- **HTTP client.** Start `node httpServer.js`, then run `node httpClient.js`
  in another terminal.
- **TLS.** Stop any example using port 9099 and generate a local certificate
  outside the static document directory.

  ```sh
  export THRIFTBOOK_TLS_DIR="$(mktemp -d)"
  openssl req -x509 -newkey rsa:2048 -nodes -days 1 -subj /CN=localhost \
    -addext subjectAltName=DNS:localhost \
    -keyout "$THRIFTBOOK_TLS_DIR/key.pem" -out "$THRIFTBOOK_TLS_DIR/cert.pem"
  node hello.Tls.js
  ```

  Open [hello.html over TLS](https://localhost:9099/hello.html) in a browser
  configured to trust your local certificate.

## Automated verification

From the repository root, run

```sh
npm --prefix part3 ci
npm --prefix part3 exec -- playwright install --with-deps chromium
make check-example EXAMPLE=browser
```
