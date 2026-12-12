#!/usr/bin/env python3
import os
import sys
import pika

sys.path.append("gen-py")
from thrift.transport import TTransport
from thrift.protocol import TCompactProtocol
from trade_report import ttypes

def callback(ch, method, properties, body):
    trans = TTransport.TMemoryBuffer(body)
    proto = TCompactProtocol.TCompactProtocol(trans)
    tr = ttypes.TradeReport()
    trans.open()
    tr.read(proto)
    trans.close()
    print("[" + str(tr.seq_num) + "] " + tr.symbol + 
            " @ " + str(tr.price) + " x " + str(tr.size))

connection = pika.BlockingConnection(
        pika.ConnectionParameters(host="localhost", port=int(os.getenv("THRIFT_PORT", "5672"))))
channel = connection.channel()
channel.queue_declare(queue='trade_reports')
print('Waiting for trade reports...')
channel.basic_consume(queue='trade_reports',
                      on_message_callback=callback,
                      auto_ack=True)
channel.start_consuming()
