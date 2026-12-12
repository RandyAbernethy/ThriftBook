# Apache Thrift Hello World Python Server

import os
import sys
sys.path.append("gen-py")

from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol
from thrift.server import TServer
from hello import helloSvc

class HelloHandler(helloSvc.Iface):
    def getMessage(self, name):
        print("[Server] Handling client request: " + name)
        return "Hello " + name

handler = HelloHandler()
proc = helloSvc.Processor(handler)
port = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.getenv("THRIFT_PORT", "9090"))
trans_svr = TSocket.TServerSocket(port=port)
trans_fac = TTransport.TBufferedTransportFactory()
proto_fac = TBinaryProtocol.TBinaryProtocolFactory()
server = TServer.TSimpleServer(proc, trans_svr, trans_fac, proto_fac)

print(f"[Server] Listening on port {port}")
server.serve()

