import os
import logging
import sys
sys.path.append("gen-py")

from thrift.transport import TTransport
from thrift.transport import TSocket
from thrift.protocol import TBinaryProtocol
from thrift.server import TProcessPoolServer
from hello_name import HelloSvc

class HelloHandler:
    def hello_func(self, fname, lname):
        print("[Server] Handling client request")
        return "Hello " + fname + " " + lname


if __name__ == "__main__":
    logging.basicConfig()
    handler = HelloHandler()
    proc = HelloSvc.Processor(handler)
    trans_svr = TSocket.TServerSocket(port=int(os.getenv("THRIFT_PORT", "9090")))
    trans_fac = TTransport.TBufferedTransportFactory()
    proto_fac = TBinaryProtocol.TBinaryProtocolFactory()
    server = TProcessPoolServer.TProcessPoolServer(proc, trans_svr, trans_fac, proto_fac)

    print("[Server] Started")
    server.serve()

