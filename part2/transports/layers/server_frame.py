# Apache Thrift Frame Layer Network Transport Server in Python

import os
from thrift.transport import TSocket
from thrift.transport import TTransport

port = int(os.getenv("THRIFT_PORT", "9090"))
acceptor = TSocket.TServerSocket(port=port)
acceptor.listen();
print(f"[Server] listening on port {port}")

while (True):
    trans_ep = acceptor.accept();
    trans = TTransport.TFramedTransport(trans_ep)
    data = trans.read(1024*8)
    print("[Server] handling request: %s" % (data))
    trans.write(b"Hello Thrift!")
    trans.flush()
    trans.close() 
    if data.startswith(b"STOP"):
        break

print("[Server] exiting")
acceptor.close()

