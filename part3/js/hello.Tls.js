var path = require("node:path");
var tlsDir = process.env.THRIFTBOOK_TLS_DIR;
if (!tlsDir) throw new Error("Set THRIFTBOOK_TLS_DIR to the directory containing key.pem and cert.pem");

var fs = require("fs");					
var thrift = require('thrift');
var helloSvc = require('./gen-nodejs/helloSvc');

var helloHandler = {
  getMessage: function(name, result) {
    var msg = "Hello " + name + "!";
    console.log(msg);
    result(null, msg);
  }
}

var helloSvcOpt = {
    transport: thrift.TBufferedTransport,
    protocol: thrift.TJSONProtocol,
    processor: helloSvc,
    handler: helloHandler
};

var serverOpt = {
    files: __dirname,
    tls: {						
      key: fs.readFileSync(path.join(tlsDir, "key.pem")),
      cert: fs.readFileSync(path.join(tlsDir, "cert.pem"))
    },						
    services: {
        "/hello": helloSvcOpt
    }
}

var port = Number(process.env.THRIFT_PORT ?? 9099);
thrift.createWebServer(serverOpt).listen(port);
console.log("Https/Thrift Server running on port: " + port);

