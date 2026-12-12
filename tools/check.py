#!/usr/bin/env python3
"""Build and exercise the book's core examples or the Go and Rust Hello examples."""

import argparse
from collections import defaultdict
from contextlib import contextmanager
import os
from pathlib import Path
import signal
import shutil
import socket
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent.parent
PYTHON = sys.executable


def build(directory, *command):
    print(f"[{directory}] {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT / directory, check=True)


def check(directory, expected, *command, input_text="", status=0):
    print(f"[{directory}] {' '.join(command)}", flush=True)
    result = subprocess.run(
        command, cwd=ROOT / directory, input=input_text, text=True, errors="replace",
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=45,
    )
    if result.returncode != status or expected not in result.stdout:
        raise RuntimeError(
            f"expected {expected!r} and exit status {status}, "
            f"got exit status {result.returncode}\n{result.stdout}"
        )


@contextmanager
def server(directory, port, *command, ready=None):
    with tempfile.TemporaryFile() as log:
        process = subprocess.Popen(
            command, cwd=ROOT / directory, stdin=subprocess.PIPE,
            stdout=log, stderr=log, start_new_session=True,
        )

        def output():
            return os.pread(log.fileno(), 65536, 0).decode(errors="replace")

        try:
            deadline = time.monotonic() + 15
            while time.monotonic() < deadline and process.poll() is None:
                if ready is not None:
                    if ready in output():
                        break
                else:
                    try:
                        with socket.create_connection(("127.0.0.1", port), timeout=0.2):
                            break
                    except OSError:
                        pass
                time.sleep(0.05)
            else:
                raise RuntimeError(f"{command} failed to listen on port {port}")
            yield
        except Exception:
            print(f"[{directory}] {' '.join(command)}\n{output()}", file=sys.stderr)
            raise
        finally:
            try:
                os.killpg(process.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.wait()


def build_examples(jobs):
    makefiles = defaultdict(list)
    for makefile in sorted(ROOT.glob("part*/**/makefile*")):
        makefiles[makefile.parent.relative_to(ROOT)].append(makefile.name)
    for directory, files in makefiles.items():
        for makefile in files:
            build(directory, "make", "-f", makefile, "clean")
        for makefile in files:
            build(directory, "make", "-f", makefile, f"-j{jobs}", "all")
    build("part2/exceptions", "make", "trans_excep_c")

    build(".", "mvn", "-B", "-ntp", "clean", "verify")
    for antfile in sorted(ROOT.glob("part*/**/build.xml")):
        build(antfile.parent.relative_to(ROOT), "ant", "clean", "all")

    # Every IDL should compile, including the standalone chapter fragments.
    with tempfile.TemporaryDirectory() as generated:
        for idl in sorted(ROOT.glob("part*/**/*.thrift")):
            build(idl.parent.relative_to(ROOT), "thrift", "--gen", "cpp", "-out", generated, idl.name)

    python_idls = {
        "part1/debugging/iferror": "hello_name.thrift",
        "part1/debugging/sniffing": "hello_name.thrift",
        "part1/hello": "hello.thrift",
        "part2/exceptions": "excep.thrift",
        "part2/servers/factories": "simple.thrift",
        "part2/servers/simple": "simple.thrift",
        "part2/services/evolution": "evolved.thrift",
        "part2/types/complex": "radio_observation.thrift",
        "part2/types/zip": "radio_observation.thrift",
        "part3/mq": "trade_report.thrift",
        "part3/nodejs": "hello.thrift",
        "part3/script/python/simple": "hello.thrift",
    }
    for directory, idl in python_idls.items():
        build(directory, "thrift", "--gen", "py", idl)
    for source in sorted(ROOT.glob("part*/**/*.py")):
        if not any(part.startswith("gen-") or part == "node_modules" for part in source.parts):
            build(source.parent.relative_to(ROOT), PYTHON, "-m", "py_compile", source.name)


def java(directory, classname):
    classes = ROOT / directory / "target/classes"
    return ("java", "-cp", f"{ROOT / 'target/ant-lib'}/*:{classes}", classname)


def check_go_rust():
    go = "part3/go/simple"
    rust = "part3/rust/simple"
    build(go, "thrift", "--gen", "go:skip_remote", "hello.thrift")
    (ROOT / rust / "gen-rs").mkdir(exist_ok=True)
    build(rust, "thrift", "--gen", "rs", "-out", "gen-rs", "hello.thrift")
    with tempfile.TemporaryDirectory() as directory:
        binaries = Path(directory)
        build(go, "go", "build", "-o", str(binaries / "go-client"), "./client")
        build(go, "go", "build", "-o", str(binaries / "go-server"), "./server")
        rust_target = ROOT / rust / "target"
        build(rust, "cargo", "build", "--locked", "--target-dir", str(rust_target))
        clients = (binaries / "go-client", rust_target / "debug/client")
        for path, executable in ((go, binaries / "go-server"), (rust, rust_target / "debug/server")):
            with server(path, 9090, str(executable)):
                for client in clients:
                    check(path, "Hello world", str(client))


def check_examples():
    directory = "part1/hello"
    with server(directory, 9090, PYTHON, "hello_server.py"):
        check(directory, "Hello", "./client")
        check(directory, "Hello", PYTHON, "hello_client.py")
        check(directory, "Hello", *java(directory, "HelloClient"))

    for chapter in ("sniffing", "iferror"):
        directory = f"part1/debugging/{chapter}"
        with server(directory, 9090, PYTHON, "hello_server.py"):
            check(directory, "Hello Zaphod Beeblebrox", "./client")
            if chapter == "iferror":
                check(directory, "incompatible response", "./client_old", status=1)
            else:
                check(directory, "Hello Zaphod Beeblebrox", "./client_bad")

    directory = "part2/exceptions"
    with server(directory, 9090, "./server"):
        check(directory, "10", "./client", "Halibut")
        check(directory, "94", PYTHON, "excep_client.py", "Salmon")
        check(directory, "94", *java(directory, "ExcepClient"), "Salmon")
    check(directory, "Trade(", "./trans_excep")
    check(directory, "TTransportException(", PYTHON, "trans_excep.py", "fail")
    check(directory, "Read  Trade", "./trans_excep_c")
    check(directory, "Write failed", "./trans_excep_c", "fail", status=4)
    check(directory, "Trade(", *java(directory, "TransExcep"))
    check(directory, "TTransportException(", *java(directory, "TransExcep"), "fail")

    directory = "part2/protocols"
    check(directory, "Recovered string", "./bin_mem")
    check(directory, "Recovered string", PYTHON, "bin_mem.py")
    check(directory, "Recovered string", *java(directory, "BinMem"))
    check(directory, "bytes to data", "./bin_file_write")
    check(directory, "Trade: F", *java(directory, "BinFileRead"))
    check(directory, "Wrote Trade", PYTHON, "bin_file_write.py")
    check(directory, "Trade: GE", *java(directory, "BinFileRead"))
    check(directory, "Wrote", *java(directory, "CompFileWrite"))
    check(directory, "Wrote Trade", PYTHON, "json_file_write.py")
    check(directory, "Wrote", "./proto_write_times", "m", "b")
    with tempfile.TemporaryDirectory() as output:
        benchmark = ROOT / directory / "proto_write_times"
        check(output, "Wrote 27000000 bytes", str(benchmark), "f", "b", "b")
        if (Path(output) / "data.benchmark").stat().st_size != 27_000_000:
            raise RuntimeError("buffered binary benchmark wrote an incomplete file")

    directory = "part2/transports"
    check(f"{directory}/borrow", "Trade(", "./borrow")
    for folder, executable, classname in (
        ("disk", "file_trans", "FileTrans"), ("memory", "mem_trans", "MemTrans")
    ):
        path = f"{directory}/{folder}"
        check(path, "Trade(", f"./{executable}")
        check(path, "Trade(", PYTHON, f"{executable}.py")
        check(path, "Trade(", *java(path, classname))

    path = f"{directory}/net"
    with server(path, 8080, PYTHON, "-m", "http.server", "8080", "--bind", "127.0.0.1"):
        check(path, "200 OK", "./sock_trans")
        check(path, "200 OK", PYTHON, "sock_trans.py")
        check(path, "200 OK", *java(path, "SockTrans"))
    path = f"{directory}/server"
    for command in (("./server_trans",), (PYTHON, "-u", "server_trans.py"), java(path, "ServerTrans")):
        with server(path, 9090, *command, ready="listening on port"):
            check(path, "Hello Thrift!", PYTHON, "client_trans.py", "STOP")
    path = f"{directory}/layers"
    for command in (("./server",), (PYTHON, "-u", "server_frame.py"), java(path, "ServerFrame")):
        with server(path, 9090, *command, ready="listening on port"):
            check(path, "Hello Thrift!", "./client", "STOP")

    directory = "part2/servers/simple"
    for command in (("./server",), java(directory, "ThreadedServer")):
        with server(directory, 9090, *command):
            check(directory, "Apache Thrift!!", "./client")
            check(directory, "[Client] received:", PYTHON, "simple_client.py")
    directory = "part2/servers/events"
    with server(directory, 9090, "./server"):
        for client in ("./client", "./client2"):
            check(directory, "Enter to call motd", client)
    directory = "part2/servers/factories"
    for command in (("./server",), (PYTHON, "factory_server.py"), java(directory, "FactoryServer")):
        with server(directory, 9090, *command):
            check(directory, "Enter to call motd", "./client")
            check(directory, "received:", PYTHON, "factory_client.py")
            check(directory, "Message from server:", *java(directory, "FactoryClient"), input_text="q\n")
    directory = "part2/servers/multiservice"
    with server(directory, 9090, *java(directory, "MultiServiceServer")):
        check(directory, "Time at server:", *java(directory, "MultiServiceClient"), input_text="q\n")

    directory = "part2/services"
    path = f"{directory}/simple"
    check(path, "Number 1 site:", *java(path, "StandAlone"))
    with server(path, 9090, *java(path, "SimpleServer")):
        check(path, "Twitter rank", *java(path, "SimpleClient"))
    path = f"{directory}/evolution"
    with server(path, 9090, PYTHON, "evolved_server.py"):
        check(path, "Twitter rank : 2", PYTHON, "evolved_client.py")
    path = f"{directory}/inherit"
    with server(path, 9090, "./server"):
        check(path, "Twitter", "./client")

    directory = "part2/types"
    check(f"{directory}/simple", "Read  Position", "./udt")
    path = f"{directory}/recursive"
    with server(path, 9090, "./server"):
        check(path, "", "./client")
    path = f"{directory}/complex"
    check(path, "Writing Observations", *java(path, "DiskSer"), "write", "bmp")
    check(path, "Arecibo", *java(path, "DiskSer"), "read")
    check(path, "Arecibo", PYTHON, "disk_ser.py")
    path = f"{directory}/zip"
    shutil.copyfile(ROOT / directory / "complex/data", ROOT / path / "data")
    check(path, "Verifying compressed file", "./disk_ser_z", "data")
    check(path, "Arecibo", PYTHON, "disk_ser_z.py")
    check(path, "Writing Observations", *java(path, "DiskSerZ"), "write", "bmp")
    check(path, "Arecibo", *java(path, "DiskSerZ"), "read")

    path = "part3/cpp/simple"
    with server(path, 9090, "./server"):
        check(path, "Hello", "./client")
        check("part3/script/python/simple", "Hello", PYTHON, "hello_client.py")
    with server(path, 9090, "./httpserver"):
        check(path, "Hello", "./httpclient")
    path = "part3/cpp/async"
    with server(path, 9090, "./server"):
        check(path, "Hello", "./client")
    path = "part3/cpp/nbsvr"
    with server(path, 9090, "./server"):
        check(path, "127.61", "./client")
    check(path, "service complete, exiting.", "./server")
    path = "part3/cpp/nvi"
    for executable in ("./nvi_server", "./vi_server"):
        with server(path, 8585, executable):
            check(path, "Reported 3 trades", "./client", "3")

    path = "part3/java/simple"
    with server(path, 9090, *java(path, "HelloServer")):
        check(path, "Hello world", *java(path, "HelloClient"))
    path = "part3/java/async"
    with server(path, 9090, *java(path, "AsyncServer")):
        check(path, "Async call timed out", *java(path, "AsyncClient"))
    for path in ("part3/ws/thrift", "part3/ws/thrift-json"):
        with server(path, 9090, *java(path, "ThriftServer")):
            check(path, "25.5", *java(path, "ThriftClient"), "1")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--go-rust", action="store_true", help="build and test the Go and Rust Hello examples")
    parser.add_argument("--skip-build", action="store_true", help="reuse the existing build outputs")
    parser.add_argument("--jobs", type=int, default=4, help="parallel jobs per native build")
    args = parser.parse_args()

    version = subprocess.check_output(["thrift", "--version"], text=True).strip()
    if version != "Thrift version 0.25.0":
        parser.error(f"expected Thrift 0.25.0, found {version}")
    if args.go_rust:
        check_go_rust()
        print("Go and Rust Hello examples passed.")
        return
    if not args.skip_build:
        build_examples(args.jobs)
    check_examples()
    print("Core examples passed.")


if __name__ == "__main__":
    main()
