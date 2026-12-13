import argparse
import os
import sys

from thrift.protocol.TBinaryProtocol import TBinaryProtocol
from thrift.transport.TSocket import TSocket
from thrift.transport.TTransport import TFramedTransport, TTransportException

sys.path.insert(0, "gen-py")
from limits import Decoder
from limits.ttypes import Sample


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("case", nargs="?", default="normal", choices=("normal", "frame", "string"))
    case = parser.parse_args().case
    note_sizes = {"normal": 2, "frame": 192, "string": 40}
    sample = Sample(note="a" * note_sizes[case], values=[10, 20])

    port = int(os.getenv("THRIFT_PORT", "9090"))
    socket = TSocket("127.0.0.1", port)
    socket.setTimeout(3000)
    transport = TFramedTransport(socket)
    client = Decoder.Client(TBinaryProtocol(transport))

    try:
        transport.open()
        print(f"Accepted: {client.count_values(sample)}")
    except TTransportException as error:
        print(f"RPC failed: {error}", file=sys.stderr)
        return 1
    finally:
        transport.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
