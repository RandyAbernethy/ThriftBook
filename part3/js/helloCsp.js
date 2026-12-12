(function() {
   var rpcPort = new URLSearchParams(location.search).get("rpcPort") || "9099";
   var transport = new Thrift.TXHRTransport("http://localhost:" + rpcPort + "/hello");
   var protocol  = new Thrift.TJSONProtocol(transport);
   var client    = new helloSvcClient(protocol);

   var nameElement = document.getElementById("name_in");
   var outputElement = document.getElementById("output");
   document.getElementById("get_msg")
      .addEventListener("click", function(){
         client.getMessage(nameElement.value, function(result) {
            outputElement.innerHTML = result;
         });
      });
})();

