var thrift = require('thrift');                 	
var helloSvc = require('./gen-nodejs/helloSvc');		

//ServiceHandler: Implement the hello service 
var helloHandler = {
  getMessage: function (name, result) {
    console.log("Received: " + name);
    result(null, "Hello " + name);
  }
};

//ServiceOptions: The I/O stack for the service
var helloSvcOpt = {                       		
    handler: helloHandler,                      	
    processor: helloSvc,                         	
    protocol: thrift.TJSONProtocol,                 
    transport: thrift.TBufferedTransport 		
};                                  

//ServerOptions: Define server features
var serverOpt = {                          	
   services: {                         
      "/hello": helloSvcOpt                 
   }                               
}                                   

//Create and start the web server 
var port = Number(process.env.THRIFT_PORT ?? 9090);
thrift.createWebServer(serverOpt).listen(port);                        		
console.log("Http/Thrift Server running on port: " + port);

