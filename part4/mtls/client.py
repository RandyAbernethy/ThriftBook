import os
from pathlib import Path
import socket
import ssl
import sys

from thrift.protocol.TBinaryProtocol import TBinaryProtocol
from thrift.transport.TSocket import TSocket
from thrift.transport.TTransport import TBufferedTransport

sys.path.insert(0, str(Path(__file__).with_name("gen-py")))
from mtls import Greeting


def main(server_name="localhost"):
    certs = Path(os.getenv("THRIFT_CERT_DIR", "certs"))
    context = ssl.create_default_context(cafile=str(certs / "ca.pem"))
    context.hostname_checks_common_name = False
    context.minimum_version = context.maximum_version = ssl.TLSVersion.TLSv1_3
    context.set_groups("X25519MLKEM768")
    context.set_server_sigalgs("mldsa65")
    context.set_client_sigalgs("mldsa65")
    context.load_cert_chain(certs / "client.pem", certs / "client.key")

    port = int(os.getenv("THRIFT_PORT", "9090"))
    with socket.create_connection(("127.0.0.1", port), timeout=5) as tcp:
        with context.wrap_socket(tcp, server_hostname=server_name) as tls:
            transport = TSocket()
            transport.setHandle(tls)
            client = Greeting.Client(TBinaryProtocol(TBufferedTransport(transport)))
            print(client.hello("Thrift"))
            print(f"{tls.version()} / {tls.group()}")
            print(f"TLS signatures: server {tls.server_sigalg()}, client {tls.client_sigalg()}")


if __name__ == "__main__":
    main()
