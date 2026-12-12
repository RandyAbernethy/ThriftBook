# Apache Thrift Server Transport in Python

import os
from thrift.transport import TSocket

port = int(os.getenv("THRIFT_PORT", "9090"))
acceptor = TSocket.TServerSocket(port=port)
acceptor.listen();
print(f"[Server] listening on port {port}")

while (True):
    trans = acceptor.accept();
    data = trans.read(1024*8)
    print("[Server] handling request: " + data.decode("utf-8"))
    trans.write(b"Hello Thrift!")
    trans.flush()
    trans.close() 
    if data.startswith(b"STOP"):
        break

print("[Server] exiting")
acceptor.close()

