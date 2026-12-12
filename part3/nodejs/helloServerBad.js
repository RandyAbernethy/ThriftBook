var thrift = require('thrift');
var helloSvc = require('./gen-nodejs/helloSvc.js');

var helloHandler = {
  getMessage: function (name, result) {
    console.log("Received: " + name);
    result(new Error("yikes!!"), null);
  }
};

var serverOpt = {
  protocol: thrift.TBinaryProtocol,
  transport: thrift.TBufferedTransport
}
var port = Number(process.env.THRIFT_PORT ?? 8585);

thrift.createServer(helloSvc, helloHandler, serverOpt)
  .on('error', function(error) { console.log(error); })
  .listen(port);
console.log("Thrift Server running on port: " + port);


