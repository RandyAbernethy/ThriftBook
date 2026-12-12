import os
import sys
sys.path.append('gen-py')

from hello import helloSvc
from thrift.protocol import TJSONProtocol
from thrift.server import THttpServer

class HelloSvcHandler:
  def getMessage(self, name):
    print("Called with " + name)
    return "hello " + name

processor = helloSvc.Processor(HelloSvcHandler())
protoFactory = TJSONProtocol.TJSONProtocolFactory()
port = int(os.getenv("THRIFT_PORT", "9090"))
server = THttpServer.THttpServer(processor, ("localhost", port), protoFactory)
print(f"Python server running on port {port}")
server.serve()

