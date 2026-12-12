var thrift = require('thrift');                         
var helloSvc = require('./gen-nodejs/helloSvc');    

//ServiceHandler: Implement the hello service 
var helloHandler = {                        
  getMessage: function(name, result) {             
    var msg = "Hello " + name + "!";
    console.log(msg);
    result(null, msg);     
  }                                 
}                                   

//ServiceOptions: The I/O stack for the service
var helloSvcOpt = {                                 
    handler: helloHandler,                              
    processor: helloSvc,                                
    protocol: thrift.TJSONProtocol,                     
    transport: thrift.TBufferedTransport            
};                                  

//ServerOptions: Define server features
var serverOpt = {                               
    files: __dirname,
    services: {"/hello": helloSvcOpt},
    cors: {[process.env.THRIFT_PAGE_ORIGIN ?? "http://localhost:9098"]: true},
    headers: {"Content-Security-Policy": 
                 "default-src 'self'; connect-src " + (process.env.THRIFT_RPC_ORIGIN ?? "http://localhost:9099")}
}                                   

//Create and start the web server
var port = Number(process.argv[2] ?? process.env.THRIFT_PORT ?? 9098);
thrift.createWebServer(serverOpt).listen(port);                                 
console.log("Http/Thrift Server running on port: " + port);
console.log("Serving files from: " + __dirname);

