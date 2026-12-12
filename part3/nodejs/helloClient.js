var thrift = require('thrift');
var helloSvc = require('./gen-nodejs/helloSvc.js');

var connection = thrift.createConnection('localhost', Number(process.env.THRIFT_PORT ?? 8585), {
   transport: thrift.TBufferedTransport,
   protocol: thrift.TBinaryProtocol
}).on('error', function(error) {
   console.error(error);
   process.exitCode = 1;
}).on("connect", function() {
   var client = thrift.createClient(helloSvc, connection);
   client.getMessage("Thurston Howell", function(error, result) {
      if (error) {
         console.error("Error from server: " + error.message);
         process.exitCode = 1;
      } else {
         console.log("Msg from server: " + result);
      }
      connection.end();
  });
});

