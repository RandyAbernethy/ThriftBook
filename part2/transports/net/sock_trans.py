# Apache Thrift Network Transport in Python

import sys

from thrift.transport import TSocket			
from thrift.transport import TTransport			

def read_trans(t):					
    while (True):
        try:
            data = t.read(4096)
            if len(data) > 0:
                print(data.decode("utf-8", errors="replace"), end="")
            else:
                break
        except TTransport.TTransportException as error:
            if error.type != TTransport.TTransportException.END_OF_FILE:
                raise
            break

#read network
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
trans = TSocket.TSocket("127.0.0.1", port)
trans.open()
trans.write(b"GET / HTTP/1.0\r\n\r\n")
trans.flush()
read_trans(trans)
trans.close()
#Read file
trans = TTransport.TFileObjectTransport(open("sock_trans.py","rb"))
trans.open()
read_trans(trans)
trans.close()

