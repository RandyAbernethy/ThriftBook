"""Checks for lessons with toolchains or services beyond the core suite."""

from contextlib import contextmanager
import os
from pathlib import Path
import secrets
import select
import shutil
import signal
import tempfile
import xml.etree.ElementTree as ET

from check_idl_docs import build_idl_docs, check_idl_docs
from check_mtls import build_mtls, check_mtls
from check_tconfiguration import build_tconfiguration, check_tconfiguration
from check_theader import build_theader, check_theader
from lesson_runner import PYTHON, ROOT, available_port, build, check, listening, running, server, wait_for

PYTHON_HELLO = "part3/script/python/simple"
BROWSER = ROOT / "tools/browser-check.cjs"


def build_nodejs(directory):
    build("part3", "npm", "ci")
    build("part3", "npm", "run", "build:node")
    build(directory, "thrift", "--gen", "py", "hello.thrift")


def build_browser(_directory):
    build("part3", "npm", "ci")
    build("part3", "npm", "run", "build:browser")


def check_nodejs(directory):
    with server(directory, "node", "helloServer.js"):
        check(directory, "Hello Thurston Howell", "node", "helloClient.js")
        check(directory, "Hello 4", "node", "helloQClient.js")
    with server(directory, "node", "helloServerBad.js"):
        check(directory, "Error from server: yikes!!", "node", "helloClient.js", status=1)
    with server(directory, "node", "muxServer.js"):
        check(directory, "Bye msg from server: 1", "node", "muxClient.js")
    with server(directory, "node", "tradeServer.js"):
        check(directory, "Trade replies verified", "node", ROOT / "tools/trade-check.cjs")
    for command, expected in ((("node", "httpServer.js"), "Hello Thurston Howell"),
                              ((PYTHON, "httpServer.py"), "hello Thurston Howell")):
        with server(directory, *command):
            check(directory, expected, "node", "httpClient.js")


def check_browser(directory):
    with server(directory, "node", "hello.js"):
        for page in ("hello.html", "helloAsync.html", "hellows.html"):
            check(directory, "Hello Ginger", "node", BROWSER, f"http://localhost:{{port}}/{page}")
    with server(directory, "node", "httpServer.js"):
        check(directory, "Hello Thurston Howell", "node", "httpClient.js")
    with server(directory, "node", "helloExc.js"):
        for page in ("helloExc.html", "helloJq.html"):
            url = f"http://localhost:{{port}}/{page}"
            check(directory, "Hello Ginger", "node", BROWSER, url)
            check(directory, "No name", "node", BROWSER, url, "", "No name")
    for source, page in (("cors.js", "cors.html"), ("csp.js", "helloCsp.html"), ("cspXFrame.js", "helloCsp.html")):
        page_port = available_port()
        with server(directory, "node", "cors.js", env={"THRIFT_PAGE_ORIGIN": f"http://localhost:{page_port}"}) as (rpc_port, _):
            with server(directory, "node", source, port=page_port, env={"THRIFT_RPC_ORIGIN": f"http://localhost:{rpc_port}"}):
                check(directory, "Hello Ginger", "node", BROWSER, f"http://localhost:{{port}}/{page}?rpcPort={rpc_port}")
    with tempfile.TemporaryDirectory() as keys:
        build(directory, "openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "1",
              "-subj", "/CN=localhost", "-addext", "subjectAltName=DNS:localhost",
              "-keyout", str(Path(keys) / "key.pem"), "-out", str(Path(keys) / "cert.pem"))
        with server(directory, "node", "hello.Tls.js", env={"THRIFTBOOK_TLS_DIR": keys}):
            check(directory, "Hello Ginger", "node", BROWSER, "https://localhost:{port}/hello.html")


def build_dotnet(directory):
    build(directory, "dotnet", "build")


def check_dotnet(directory):
    command = ("dotnet", "bin/Debug/net10.0/ThriftBook.dll")
    with server(directory, *command, "hello-server"):
        check(directory, "Hello Ginger", *command, "hello-client")
    env = {"THRIFT_PIPE": f"ThriftBook-{os.getpid()}"}
    with running(directory, *command, "trade-server", env=env, shutdown_signal=signal.SIGINT) as (process, output):
        wait_for(process, lambda: "Server ready" in output(), "the trade pipe")
        check(directory, "Halibut-SanFrancisco", *command, "trade-client", "1", env=env)


def build_python_hello(_directory):
    build(PYTHON_HELLO, "thrift", "--gen", "py", "hello.thrift")


def check_python_hello(directory):
    with server(directory, PYTHON, "hello_server.py"):
        check(directory, "Hello world", PYTHON, "hello_client.py")


def build_script(directory):
    language = Path(directory).name
    generator = "rb" if language == "ruby" else language
    build_python_hello(directory)
    build(directory, "thrift", "--gen", generator, "../hello.thrift")
    if language == "php":
        build(directory, "composer", "install", "--no-interaction", "--no-progress")
    if language == "haxe":
        share = Path(os.environ.get("THRIFT_SHARE", "/usr/local/share/thrift"))
        build(directory, "haxe", "-cp", str(share / "haxe"), "Hello.hxml")


def check_php(directory):
    with server(PYTHON_HELLO, PYTHON, "hello_server.py") as (rpc_port, _):
        with server(directory, "php", "-S", "127.0.0.1:{port}", env={"THRIFT_PORT": str(rpc_port)}):
            for page in ("hello_client.php", "hello_test.php"):
                check(directory, "Hello Ginger", "curl", "-fsS", "--data", "hello_form=Submit&user_name=Ginger",
                      f"http://127.0.0.1:{{port}}/{page}")


def check_haxe(directory):
    with server(PYTHON_HELLO, PYTHON, "hello_server.py"):
        check(directory, "Hello World!", "neko", "hello.n")


def check_perl(directory):
    share = Path(os.environ.get("THRIFT_SHARE", "/usr/local/share/thrift"))
    env = {"PERL5LIB": os.pathsep.join(filter(None, (str(share / "perl"), os.getenv("PERL5LIB"))))}
    with server(PYTHON_HELLO, PYTHON, "hello_server.py"):
        check(directory, "Hello World!", "perl", "HelloClient.pl", env=env)
    with server(directory, "perl", "HelloServer.pl", env=env):
        check(PYTHON_HELLO, "Hello world", PYTHON, "hello_client.py")


def check_ruby(directory):
    with server(PYTHON_HELLO, PYTHON, "hello_server.py"):
        check(directory, "Hello", "ruby", "hello_client.rb")
        check(directory, "time:", "ruby", "hello_client_acc.rb", "1")
    with server(directory, "ruby", "hello_server.rb"):
        check(PYTHON_HELLO, "Hello world", PYTHON, "hello_client.py")


MAVEN = ("mvn", "-B", "-ntp")
REST = "part3/ws/rest"
SOAP = "part3/ws/soap"
THRIFT_SERVLET = "part3/ws/thrift-servlet"


def build_maven(directory):
    build(directory, *MAVEN, "verify")


def check_maven_hello(directory):
    jar = "target/simple-1.0-SNAPSHOT-jar-with-dependencies.jar"
    with server(directory, "java", "-cp", jar, "HelloServer"):
        check(directory, "Hello world", "java", "-cp", jar, "HelloClient")


def build_maven_hello(directory):
    build(directory, *MAVEN, "verify", "assembly:single")


def build_rest(_directory):
    for module in ("rest-client", "rest-server", "rest-servlet"):
        build_maven(f"{REST}/{module}")


def build_soap(_directory):
    for module in ("soap-client", "soap-servlet"):
        build_maven(f"{SOAP}/{module}")


@contextmanager
def tomcat(war):
    home = Path(os.environ.get("CATALINA_HOME", "")).resolve()
    if not (home / "bin/catalina.sh").is_file():
        raise RuntimeError("Set CATALINA_HOME to an Apache Tomcat 10.1 installation")
    with tempfile.TemporaryDirectory() as directory:
        base = Path(directory)
        shutil.copytree(home / "conf", base / "conf")
        for folder in ("logs", "temp", "webapps", "work"):
            (base / folder).mkdir()
        shutil.copy2(war, base / "webapps")
        port = available_port()
        config = base / "conf/server.xml"
        tree = ET.parse(config)
        tree.getroot().set("port", "-1")
        connector = tree.find("Service/Connector")
        connector.set("address", "127.0.0.1")
        connector.set("port", str(port))
        tree.write(config, encoding="utf-8")
        env = {"CATALINA_BASE": str(base), "CATALINA_HOME": str(home)}
        with server(".", home / "bin/catalina.sh", "run", port=port, env=env):
            yield


def check_rest(_directory):
    with server(f"{REST}/rest-server", *MAVEN, "exec:java"):
        check(f"{REST}/rest-client", "25.5", *MAVEN, "exec:java", "-Dexec.args=1")
    with tomcat(ROOT / REST / "rest-servlet/target/rest-server.war"):
        check(f"{REST}/rest-client", "25.5", *MAVEN, "exec:java", "-Dexec.args=1")


def check_soap(_directory):
    with tomcat(ROOT / SOAP / "soap-servlet/target/soap-server.war"):
        check(f"{SOAP}/soap-client", "25.5", *MAVEN, "exec:java", "-Dexec.args=1")


def check_thrift_servlet(directory):
    with tomcat(ROOT / directory / "target/thrift-servlet.war"):
        check(directory, "25.5", *MAVEN, "exec:java", "-Dexec.args=1")


def build_rabbitmq(directory):
    build(directory, "thrift", "--gen", "py", "trade_report.thrift")
    build_maven(f"{directory}/trade_reader")


def stop_rabbitmq(pid_file):
    try:
        descriptor = os.pidfd_open(int(pid_file.read_text()))
    except (FileNotFoundError, ProcessLookupError):
        return
    try:
        # Wait for the VM itself. The launcher can exit while RabbitMQ is still
        # flushing data to the temporary broker directory.
        signal.pidfd_send_signal(descriptor, signal.SIGTERM)
        if not select.select([descriptor], [], [], 15)[0]:
            signal.pidfd_send_signal(descriptor, signal.SIGKILL)
            if not select.select([descriptor], [], [], 5)[0]:
                raise RuntimeError("The temporary RabbitMQ process did not exit")
    except ProcessLookupError:
        pass
    finally:
        os.close(descriptor)


@contextmanager
def rabbitmq(directory):
    with tempfile.TemporaryDirectory() as folder:
        port = available_port()
        epmd = available_port()
        dist_port = available_port()
        cookie = secrets.token_hex(24)
        pid_file = Path(folder) / "rabbitmq.pid"
        env = {
            "ERL_EPMD_PORT": str(epmd),
            "RABBITMQ_NODENAME": f"thriftbook{port}@localhost",
            "RABBITMQ_NODE_IP_ADDRESS": "127.0.0.1",
            "RABBITMQ_NODE_PORT": str(port),
            "RABBITMQ_DIST_PORT": str(dist_port),
            "RABBITMQ_MNESIA_BASE": f"{folder}/mnesia",
            "RABBITMQ_LOGS": "-",
            "RABBITMQ_PID_FILE": str(pid_file),
            "RABBITMQ_SERVER_ADDITIONAL_ERL_ARGS": f"+S 2:2 -start_epmd false -setcookie {cookie}",
        }
        with running(directory, "epmd", "-address", "127.0.0.1", "-port", epmd) as (process, _):
            wait_for(process, lambda: listening(epmd), "the Erlang port mapper")
            with server(directory, "rabbitmq-server", port=port, env=env):
                try:
                    yield
                finally:
                    stop_rabbitmq(pid_file)


def check_rabbitmq(directory):
    with rabbitmq(directory):
        for path, command in ((directory, (PYTHON, "-u", "QuoteMon.py")),
                              (f"{directory}/trade_reader", (*MAVEN, "exec:java"))):
            with running(path, *command) as (process, output):
                wait_for(process, lambda: "Waiting for trade reports..." in output(), "the RabbitMQ consumer")
                check(directory, "Sent trade for MSFT", PYTHON, "QuoteGen.py", "1")
                wait_for(process, lambda: "[1] MSFT @ 25.5 x 500" in output(), "the decoded trade")


EXTENDED = {
    "nodejs": ("part3/nodejs", build_nodejs, check_nodejs),
    "browser": ("part3/js", build_browser, check_browser),
    "dotnet": ("part3/cs", build_dotnet, check_dotnet),
    "python": (PYTHON_HELLO, build_python_hello, check_python_hello),
    "php": ("part3/script/php", build_script, check_php),
    "perl": ("part3/script/perl", build_script, check_perl),
    "ruby": ("part3/script/ruby", build_script, check_ruby),
    "haxe": ("part3/script/haxe", build_script, check_haxe),
    "java-maven": ("part3/java/simple_mvn", build_maven_hello, check_maven_hello),
    "rest": (REST, build_rest, check_rest),
    "soap": (SOAP, build_soap, check_soap),
    "thrift-servlet": (THRIFT_SERVLET, build_maven, check_thrift_servlet),
    "rabbitmq": ("part3/mq", build_rabbitmq, check_rabbitmq),
    "tconfiguration": ("part4/TConfiguration", build_tconfiguration, check_tconfiguration),
    "theader": ("part4/THeader", build_theader, check_theader),
    "mtls": ("part4/mtls", build_mtls, check_mtls),
    "idl-docs": ("part4/idl-docs", build_idl_docs, check_idl_docs),
}
