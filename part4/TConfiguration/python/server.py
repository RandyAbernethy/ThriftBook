import os
import sys

from thrift.protocol.TBinaryProtocol import TBinaryProtocolFactory
from thrift.server.TServer import TSimpleServer
from thrift.transport.TSocket import TServerSocket
from thrift.transport.TTransport import TFramedTransportFactory, TTransportException

sys.path.insert(0, "gen-py")
from limits import Decoder


class Handler:
    def count_values(self, sample):
        count = len(sample.values)
        print(f"Handled {count} values", flush=True)
        return count


class LoggingProcessor(Decoder.Processor):
    def process(self, iprot, oprot):
        try:
            return super().process(iprot, oprot)
        except TTransportException as error:
            if error.type == TTransportException.SIZE_LIMIT:
                print(f"Rejected: {error}", flush=True)
            raise


if __name__ == "__main__":
    port = int(os.getenv("THRIFT_PORT", "9090"))
    server = TSimpleServer(
        LoggingProcessor(Handler()),
        TServerSocket(host="127.0.0.1", port=port),
        TFramedTransportFactory(max_frame_size=128),
        TBinaryProtocolFactory(string_length_limit=32),
    )
    print(f"Serving on 127.0.0.1:{port}", flush=True)
    server.serve()
