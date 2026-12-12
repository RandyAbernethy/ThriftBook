# Browser JavaScript examples

The [Hello](hello.thrift) and [declared exception](helloExc.thrift) IDLs use
Thrift JSON over HTTP or WebSockets. The named check exercises the pages in
Chromium and expects `Hello Ginger` or the declared `No name` error.

```sh
npm --prefix part3 ci
npm --prefix part3 exec -- playwright install --with-deps chromium
make check-example EXAMPLE=browser
```

From the repository root, install the locked npm dependencies and generate the
browser and Node.js bindings. Set `THRIFT_SHARE` if you installed Thrift outside
`/usr/local`.

```sh
npm --prefix part3 ci
npm --prefix part3 run build
cd part3/js
```

Start `node hello.js`, then open [hello.html](http://localhost:9090/hello.html),
[helloAsync.html](http://localhost:9090/helloAsync.html), or
[hellows.html](http://localhost:9090/hellows.html). Enter a name and select
**Get Message**. The pages exercise synchronous XHR, asynchronous XHR, and a
WebSocket, respectively.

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
