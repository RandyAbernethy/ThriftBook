#!/usr/bin/env python3
import os
import sys
import pika
import time

sys.path.append("gen-py")
from thrift.transport import TTransport
from thrift.protocol import TCompactProtocol
from trade_report import ttypes

connection = pika.BlockingConnection(
        pika.ConnectionParameters(host="localhost", port=int(os.getenv("THRIFT_PORT", "5672"))))
channel = connection.channel()
channel.queue_declare(queue='trade_reports')

tr = ttypes.TradeReport()

count = int(sys.argv[1]) if len(sys.argv) > 1 else 19
for seq_num in range(1, count + 1):
    time.sleep(seq_num%4)

    tr.symbol = ["CSCO", "MSFT", "IBM", "VMW", "INTC"][seq_num%5]
    tr.price = 25.50
    tr.size = 500
    tr.seq_num = seq_num

    trans = TTransport.TMemoryBuffer()
    proto = TCompactProtocol.TCompactProtocol(trans)
    tr.write(proto)
    channel.basic_publish(exchange='',
                          routing_key='trade_reports',
                          body=trans.getvalue())
    print("Sent trade for " + tr.symbol)

connection.close()


