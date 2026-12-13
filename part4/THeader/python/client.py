import os
import sys
from pathlib import Path

from thrift.protocol.THeaderProtocol import THeaderProtocol
from thrift.transport.THeaderTransport import THeaderClientType, THeaderSubprotocolID
from thrift.transport.TSocket import TSocket

sys.path.insert(0, str(Path(__file__).resolve().parent / "gen-py"))
from greeting import Greeter


def main():
    port = int(os.environ.get("THRIFT_PORT", "9090"))
    socket = TSocket("127.0.0.1", port)
    socket.setTimeout(3000)
    protocol = THeaderProtocol(socket, (THeaderClientType.HEADERS,), THeaderSubprotocolID.COMPACT)
    request_id = b"python-001"
    protocol.set_header(b"request-id", request_id)

    socket.open()
    try:
        client = Greeter.Client(protocol)
        reply = client.hello("Thrift")
        reply_id = protocol.get_headers().get(b"request-id")
        if reply_id != request_id:
            raise RuntimeError(f"expected response request-id {request_id!r}, got {reply_id!r}")
        print(reply)
        print(f"request-id: {reply_id.decode('ascii')}")

        protocol.clear_headers()
        if client.hello("Thrift") != reply or b"request-id" in protocol.get_headers():
            raise RuntimeError("expected the same greeting without a request-id header")
        print("Second call: no request-id")
    finally:
        socket.close()


if __name__ == "__main__":
    main()
