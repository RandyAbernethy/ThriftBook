"""Build and check the quantum-safe mutual TLS lesson."""

from pathlib import Path
import tempfile

from lesson_runner import ROOT, build, check, server


UV_PYTHON = ("uv", "run", "--locked", "--isolated", "--managed-python", "--python", "3.15.3")
OPENSSL = "./.openssl/bin/openssl"
CERT_CONFIG = "certificates.cnf"


def build_mtls(directory):
    build(directory, "bash", "install-openssl.sh")
    build(directory, "thrift", "--gen", "py", "mtls.thrift")
    (ROOT / directory / "gen-rs").mkdir(exist_ok=True)
    build(directory, "thrift", "--gen", "rs", "-out", "gen-rs", "mtls.thrift")
    build(directory, "cargo", "build", "--locked")
    build(directory, *UV_PYTHON, "python", "-c", "import ssl, thrift; print(ssl.OPENSSL_VERSION)")


def issue_cert(directory, certs, name, common_name, profile, config=CERT_CONFIG):
    key, csr, cert = (str(certs / f"{name}.{extension}") for extension in ("key", "csr", "pem"))
    build(directory, OPENSSL, "genpkey", "-algorithm", "ML-DSA-65", "-out", key)
    build(directory, OPENSSL, "req", "-new", "-key", key, "-subj", f"/CN={common_name}",
          "-config", config, "-out", csr)
    build(directory, OPENSSL, "x509", "-req", "-in", csr, "-days", "7", "-out", cert,
          "-CA", str(certs / "ca.pem"), "-CAkey", str(certs / "ca.key"),
          "-extfile", config, "-extensions", profile)


def check_mtls(directory):
    with tempfile.TemporaryDirectory() as temporary:
        certs = Path(temporary)
        ca_key, ca_cert = str(certs / "ca.key"), str(certs / "ca.pem")
        build(directory, OPENSSL, "genpkey", "-algorithm", "ML-DSA-65", "-out", ca_key)
        build(directory, OPENSSL, "req", "-new", "-x509", "-key", ca_key, "-out", ca_cert,
              "-subj", "/CN=ThriftBook mTLS Demo CA", "-days", "30",
              "-config", CERT_CONFIG, "-extensions", "root_ca")
        issue_cert(directory, certs, "server", "localhost", "server")
        issue_cert(directory, certs, "client", "python-client.localhost", "client")

        # Give this client the expected common name and a different SAN.
        other_config = certs / CERT_CONFIG
        config = (ROOT / directory / CERT_CONFIG).read_text()
        other_config.write_text(config.replace("DNS:python-client.localhost", "DNS:other-client.localhost"))
        issue_cert(directory, certs, "other", "python-client.localhost", "client", str(other_config))

        env = {"THRIFT_CERT_DIR": str(certs)}
        with server(directory, "./target/debug/thriftbook-mtls", ready="Serving mTLS", env=env) as (_, log):
            greeting = "Hello, Thrift!\nTLSv1.3 / X25519MLKEM768\nTLS signatures: server mldsa65, client mldsa65"
            check(directory, greeting, *UV_PYTHON, "client.py", env=env)
            check(directory, "Hostname mismatch", *UV_PYTHON, "python", "-c",
                  'from client import main; main("other-server.localhost")', status=1, env=env)

            probe = (OPENSSL, "s_client", "-quiet", "-connect", "127.0.0.1:{port}", "-tls1_3",
                     "-verify_return_error", "-verify_hostname", "localhost", "-CAfile", ca_cert)
            check(directory, "alert certificate required", *probe, "-groups", "X25519MLKEM768", status=1)
            check(directory, "alert bad certificate", *probe, "-groups", "X25519MLKEM768",
                  "-cert", str(certs / "other.pem"), "-key", str(certs / "other.key"), status=1)
            check(directory, "alert handshake failure", *probe, "-groups", "X25519", status=1)
            check(directory, greeting, *UV_PYTHON, "client.py", env=env)
            if log().count("Handling hello for Thrift") != 2:
                raise RuntimeError("Only the two authenticated connections should reach the Thrift handler")
