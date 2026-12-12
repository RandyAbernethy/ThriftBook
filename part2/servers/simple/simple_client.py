#!/usr/bin/env python3

import os
import sys
sys.path.append("gen-py")

from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol
from simple import Message

trans = TSocket.TSocket("localhost", int(os.getenv("THRIFT_PORT", "9090")))
trans = TTransport.TBufferedTransport(trans)
proto = TBinaryProtocol.TBinaryProtocol(trans)
client = Message.Client(proto)

trans.open()
while True:
    print("[Client] received: %s" % client.motd())
    try:
        line = input("Enter 'q' to exit, anything else to continue: ")
    except EOFError:
        break
    if line == 'q':
        break
        
trans.close()  
