# Apache Thrift Network Transport Client in Python

import os
import sys

from thrift.transport import TSocket			

trans = TSocket.TSocket("localhost", int(os.getenv("THRIFT_PORT", "9090")))
trans.open()
trans.write(sys.argv[1].encode("utf-8"))
trans.flush()
data = trans.read(4096)
if len(data) > 0:
    print("[Client] received: " + data.decode("utf-8"))
trans.close()

