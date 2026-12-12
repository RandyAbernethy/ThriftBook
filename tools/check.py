#!/usr/bin/env python3
"""Build and verify individual lessons or suites of book examples."""

import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile

from check_extended import EXTENDED
from lesson_runner import PYTHON, ROOT, available_port, build, check, server, wait_for

PYTHON_IDLS = {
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


def build_directory(directory, jobs):
    makefiles = sorted((ROOT / directory).glob("makefile*"))
    for makefile in makefiles:
        build(directory, "make", "-f", makefile.name, "clean")
    for makefile in makefiles:
        build(directory, "make", "-f", makefile.name, f"-j{jobs}", "all")
    if directory == "part2/exceptions":
        build(directory, "make", "trans_excep_c")
    if (ROOT / directory / "build.xml").is_file():
        build(directory, "ant", "clean", "all")
    if directory in PYTHON_IDLS:
        build(directory, "thrift", "--gen", "py", PYTHON_IDLS[directory])


def check_idl(directory):
    with tempfile.TemporaryDirectory() as generated:
        for idl in sorted((ROOT / directory).rglob("*.thrift")):
            if any(part.startswith("gen-") or part in ("target", "node_modules", "obj", "bin") for part in idl.parts):
                continue
            build(idl.parent.relative_to(ROOT), "thrift", "--gen", "cpp", "-out", generated, idl.name)


def build_examples(jobs):
    build(".", "mvn", "-B", "-ntp", "clean", "verify")
    for directory in dict.fromkeys([*(path for path, _ in CORE.values()), *PYTHON_IDLS]):
        build_directory(directory, jobs)
    for part in ("part1", "part2", "part3"):
        check_idl(part)
        for source in sorted((ROOT / part).rglob("*.py")):
            if not any(part.startswith("gen-") or part == "node_modules" for part in source.parts):
                build(source.parent.relative_to(ROOT), PYTHON, "-m", "py_compile", source.name)


def java(directory, classname):
    classes = ROOT / directory / "target/classes"
    return ("java", "-cp", f"{ROOT / 'target/ant-lib'}/*:{classes}", classname)


def build_go(directory):
    build(directory, "thrift", "--gen", "go:skip_remote", "hello.thrift")
    (ROOT / directory / "target").mkdir(exist_ok=True)
    for program in ("client", "server"):
        build(directory, "go", "build", "-o", f"target/{program}", f"./{program}")


def build_rust(directory):
    (ROOT / directory / "gen-rs").mkdir(exist_ok=True)
    build(directory, "thrift", "--gen", "rs", "-out", "gen-rs", "hello.thrift")
    build(directory, "cargo", "build", "--locked", "--target-dir", "target")


def check_go(directory):
    with server(directory, "./target/server"):
        check(directory, "Hello world", "./target/client")


def check_rust(directory):
    with server(directory, "./target/debug/server"):
        check(directory, "Hello world", "./target/debug/client")


GO_RUST = {
    "go": ("part3/go/simple", build_go, check_go),
    "rust": ("part3/rust/simple", build_rust, check_rust),
}


def check_go_rust(skip_build):
    for directory, prepare, _ in GO_RUST.values():
        if not skip_build:
            prepare(directory)
    programs = (ROOT / "part3/go/simple/target", ROOT / "part3/rust/simple/target/debug")
    for location in programs:
        with server(".", location / "server"):
            for client in programs:
                check(".", "Hello world", client / "client")


def build_cpp_http(directory):
    build(directory, "make", "all")


HTTP = {
    "cpp-http": ("part3/cpp/http", build_cpp_http, "."),
    "go-http": ("part3/go/http", build_go, "target"),
    "rust-http": ("part3/rust/http", build_rust, "target/debug"),
}


def check_http(examples, skip_build, build_only=False):
    if not skip_build:
        for directory, prepare, _ in examples:
            prepare(directory)
    if build_only:
        return
    for directory, _, binaries in examples:
        with server(directory, ROOT / directory / binaries / "server"):
            for client_dir, _, client_bins in examples:
                check(client_dir, "Hello world!", ROOT / client_dir / client_bins / "client")


def check_hello(directory):
    with server(directory, PYTHON, "hello_server.py"):
        check(directory, "Hello", "./client")
        check(directory, "Hello", PYTHON, "hello_client.py")
        check(directory, "Hello", *java(directory, "HelloClient"))


def check_sniffing(directory):
    with server(directory, PYTHON, "hello_server.py"):
        check(directory, "Hello Zaphod Beeblebrox", "./client")
        check(directory, "Hello Zaphod Beeblebrox", "./client_bad")


def check_iferror(directory):
    with server(directory, PYTHON, "hello_server.py"):
        check(directory, "Hello Zaphod Beeblebrox", "./client")
        check(directory, "incompatible response", "./client_old", status=1)


def check_exceptions(directory):
    with server(directory, "./server"):
        check(directory, "received: 10", "./client", "Halibut")
        check(directory, "failed for fish: Salmon, error: 94", "./client", "Salmon")
        check(directory, "failed for fish: Salmon, error 94", PYTHON, "excep_client.py", "Salmon")
        check(directory, "failed for fish: Salmon, error 94", *java(directory, "ExcepClient"), "Salmon")
    check(directory, "Trade(", "./trans_excep")
    check(directory, "TTransportException(", PYTHON, "trans_excep.py", "fail")
    check(directory, "Read  Trade", "./trans_excep_c")
    check(directory, "Write failed", "./trans_excep_c", "fail", status=4)
    check(directory, "Trade(", *java(directory, "TransExcep"))
    check(directory, "TTransportException(", *java(directory, "TransExcep"), "fail")


def check_protocols(directory):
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


def check_transport_borrow(directory):
    check(directory, "Trade(", "./borrow")


def check_transport_disk(directory):
    check(directory, "Trade(", "./file_trans")
    check(directory, "Trade(", PYTHON, "file_trans.py")
    check(directory, "Trade(", *java(directory, "FileTrans"))


def check_transport_memory(directory):
    check(directory, "Trade(", "./mem_trans")
    check(directory, "Trade(", PYTHON, "mem_trans.py")
    check(directory, "Trade(", *java(directory, "MemTrans"))


def check_transport_net(directory):
    with server(directory, PYTHON, "-m", "http.server", "{port}", "--bind", "127.0.0.1"):
        check(directory, "200 OK", "./sock_trans", "{port}")
        check(directory, "200 OK", PYTHON, "sock_trans.py", "{port}")
        check(directory, "200 OK", *java(directory, "SockTrans"), "{port}")


def check_transport_server(directory):
    for command in (("./server_trans",), (PYTHON, "-u", "server_trans.py"), java(directory, "ServerTrans")):
        with server(directory, *command, ready="listening on port"):
            check(directory, "Hello Thrift!", PYTHON, "client_trans.py", "STOP")


def check_transport_layers(directory):
    for command in (("./server",), (PYTHON, "-u", "server_frame.py"), java(directory, "ServerFrame")):
        with server(directory, *command, ready="listening on port"):
            check(directory, "Hello Thrift!", "./client", "STOP")


def check_servers_simple(directory):
    for command in (("./server",), java(directory, "ThreadedServer")):
        with server(directory, *command):
            check(directory, "Apache Thrift!!", "./client")
            check(directory, "[Client] received:", PYTHON, "simple_client.py")


def check_servers_events(directory):
    with server(directory, "./server"):
        check(directory, "Childhood is a short season", "./client")
        check(directory, "'Twas brillig", "./client2")


def check_servers_factories(directory):
    for command in (("./server",), (PYTHON, "factory_server.py"), java(directory, "FactoryServer")):
        with server(directory, *command):
            check(directory, "Childhood is a short season", "./client")
            check(directory, "received:", PYTHON, "factory_client.py")
            check(directory, "Message from server:", *java(directory, "FactoryClient"), input_text="q\n")


def check_servers_multiservice(directory):
    with server(directory, *java(directory, "MultiServiceServer")):
        check(directory, "Time at server:", *java(directory, "MultiServiceClient"), input_text="q\n")


def check_services_simple(directory):
    check(directory, "Number 1 site:", *java(directory, "StandAlone"))
    with server(directory, *java(directory, "SimpleServer")):
        check(directory, "Twitter rank", *java(directory, "SimpleClient"))


def check_processor_events(directory):
    reply = ("Site at rank 2: Twitter\n"
             "Application exception: rank must be positive\n"
             "Twitter rank: 2\n")
    success = ("preWrite", "postWrite")
    calls = (("GetSiteByRank", success),
             ("GetSiteByRank", ("handlerError",)),
             ("GetSiteRankByName", success))
    expected = []
    for call_id, (method, outcome) in enumerate(calls, start=1):
        callbacks = ("getContext", "preRead", "postRead", *outcome, "freeContext")
        expected.extend(f"[processor] {call_id} SocialLookup.{method} {event}" for event in callbacks)

    with server(directory, "./server") as (_, output):
        check(directory, reply, "./client")
        # The client can receive the last reply before freeContext runs.
        wait_for(None, lambda: expected[-1] in output().splitlines(), "the last processor callback", timeout=5)
        events = [line for line in output().splitlines() if line.startswith("[processor] ")]
        if events != expected:
            raise RuntimeError(f"Unexpected processor trace\nExpected {expected}\nObserved {events}")


def check_evolution(directory):
    with server(directory, PYTHON, "evolved_server.py"):
        check(directory, "Twitter rank : 2", PYTHON, "evolved_client.py")


def check_inherit(directory):
    with server(directory, "./server"):
        check(directory, "Twitter", "./client")


def check_types_recursive(directory):
    with server(directory, "./server") as (_, output):
        check(directory, "", "./client")
        if "hello msg: Hi, tree nodes: 3" not in output():
            raise RuntimeError("The server did not receive the three-node tree")


def check_types_complex(directory):
    check(directory, "Writing Observations", *java(directory, "DiskSer"), "write", "bmp")
    check(directory, "Arecibo", *java(directory, "DiskSer"), "read")
    check(directory, "Arecibo", PYTHON, "disk_ser.py")


def check_types_zip(directory):
    check("part2/types/complex", "Writing Observations", *java("part2/types/complex", "DiskSer"), "write", "bmp")
    shutil.copyfile(ROOT / "part2/types/complex/data", ROOT / directory / "data")
    check(directory, "Verifying compressed file", "./disk_ser_z", "data")
    check(directory, "Arecibo", PYTHON, "disk_ser_z.py")
    check(directory, "Writing Observations", *java(directory, "DiskSerZ"), "write", "bmp")
    check(directory, "Arecibo", *java(directory, "DiskSerZ"), "read")


def check_types_simple(directory):
    check(directory, "Read  Position", "./udt")


def check_cpp_simple(directory):
    with server(directory, "./server"):
        check(directory, "Hello", "./client")
        check("part3/script/python/simple", "Hello", PYTHON, "hello_client.py")
    with server(directory, "./httpserver"):
        check(directory, "Hello", "./httpclient")


def check_cpp_async(directory):
    with server(directory, "./server"):
        check(directory, "Hello", "./client")


def check_cpp_nbsvr(directory):
    with server(directory, "./server"):
        check(directory, "127.61", "./client")
    check(directory, "service complete, exiting.", "./server", env={"THRIFT_PORT": str(available_port())})


def check_cpp_nvi(directory):
    for executable in ("./nvi_server", "./vi_server"):
        with server(directory, executable):
            check(directory, "Reported 3 trades", "./client", "3")


def check_java_simple(directory):
    with server(directory, *java(directory, "HelloServer")):
        check(directory, "Hello world", *java(directory, "HelloClient"))


def check_java_async(directory):
    with server(directory, *java(directory, "AsyncServer")):
        check(directory, "Async call timed out", *java(directory, "AsyncClient"))


def check_thrift(directory):
    with server(directory, *java(directory, "ThriftServer")):
        check(directory, "25.5", *java(directory, "ThriftClient"), "1")


def check_thrift_json(directory):
    with server(directory, *java(directory, "ThriftServer")):
        check(directory, "25.5", *java(directory, "ThriftClient"), "1")


CORE = {
    "architecture": ("part1/arch", check_idl),
    "hello": ("part1/hello", check_hello),
    "sniffing": ("part1/debugging/sniffing", check_sniffing),
    "iferror": ("part1/debugging/iferror", check_iferror),
    "exceptions": ("part2/exceptions", check_exceptions),
    "idl": ("part2/IDL", check_idl),
    "protocols": ("part2/protocols", check_protocols),
    "transport-borrow": ("part2/transports/borrow", check_transport_borrow),
    "transport-disk": ("part2/transports/disk", check_transport_disk),
    "transport-memory": ("part2/transports/memory", check_transport_memory),
    "transport-net": ("part2/transports/net", check_transport_net),
    "transport-server": ("part2/transports/server", check_transport_server),
    "transport-layers": ("part2/transports/layers", check_transport_layers),
    "servers-simple": ("part2/servers/simple", check_servers_simple),
    "servers-events": ("part2/servers/events", check_servers_events),
    "servers-factories": ("part2/servers/factories", check_servers_factories),
    "servers-multiservice": ("part2/servers/multiservice", check_servers_multiservice),
    "services-simple": ("part2/services/simple", check_services_simple),
    "processor-events": ("part2/services/processor-events", check_processor_events),
    "evolution": ("part2/services/evolution", check_evolution),
    "inherit": ("part2/services/inherit", check_inherit),
    "types-recursive": ("part2/types/recursive", check_types_recursive),
    "types-complex": ("part2/types/complex", check_types_complex),
    "types-zip": ("part2/types/zip", check_types_zip),
    "types-simple": ("part2/types/simple", check_types_simple),
    "cpp-simple": ("part3/cpp/simple", check_cpp_simple),
    "cpp-async": ("part3/cpp/async", check_cpp_async),
    "cpp-nbsvr": ("part3/cpp/nbsvr", check_cpp_nbsvr),
    "cpp-nvi": ("part3/cpp/nvi", check_cpp_nvi),
    "java-simple": ("part3/java/simple", check_java_simple),
    "java-async": ("part3/java/async", check_java_async),
    "thrift": ("part3/ws/thrift", check_thrift),
    "thrift-json": ("part3/ws/thrift-json", check_thrift_json),
}


EXTRA_BUILD = {
    "cpp-simple": ("part3/script/python/simple",),
    "types-zip": ("part2/types/complex",),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--go-rust", action="store_true", help="build and test the Go and Rust Hello examples")
    modes.add_argument("--http", action="store_true", help="check HTTP interoperability across C++, Go, and Rust")
    modes.add_argument("--extended", action="store_true", help="check lessons with additional dependencies")
    parser.add_argument("--skip-build", action="store_true", help="reuse the existing build outputs")
    parser.add_argument("--jobs", type=int, default=4, help="parallel jobs per native build")
    modes.add_argument("--example", help="check one named lesson")
    modes.add_argument("--list", action="store_true", help="list the named lessons")
    parser.add_argument("--build-only", action="store_true", help="build the selected lesson without running it")
    args = parser.parse_args()

    optional = {**GO_RUST, **EXTENDED}
    if args.list:
        for name, (directory, *_) in {**CORE, **optional, **HTTP}.items():
            print(f"{name:24} {directory}")
        return
    if args.example is not None and args.example not in (CORE.keys() | optional.keys() | HTTP.keys()):
        parser.error("unknown example. Run make examples to list available names")
    if args.build_only and (args.example is None or args.skip_build):
        parser.error("--build-only requires --example and a build")

    version = subprocess.check_output(["thrift", "--version"], text=True).strip()
    if version != "Thrift version 0.25.0":
        parser.error(f"expected Thrift 0.25.0, found {version}")
    if args.go_rust:
        check_go_rust(args.skip_build)
        print("Go and Rust Hello examples passed.")
        return
    if args.http:
        check_http(HTTP.values(), args.skip_build)
        print("C++, Go, and Rust HTTP examples passed.")
        return
    if args.extended:
        for name, (directory, prepare, verify) in EXTENDED.items():
            print(f"Checking {name}", flush=True)
            if not args.skip_build:
                prepare(directory)
            verify(directory)
        print("Extended examples passed.")
        return
    if args.example in HTTP:
        check_http([HTTP[args.example]], args.skip_build, args.build_only)
    elif args.example:
        if args.example in optional:
            directory, prepare, verify = optional[args.example]
            if not args.skip_build:
                prepare(directory)
        else:
            directory, verify = CORE[args.example]
            if not args.skip_build:
                build_directory(directory, args.jobs)
                for dependency in EXTRA_BUILD.get(args.example, ()):
                    build_directory(dependency, args.jobs)
        if not args.build_only or verify == check_idl:
            verify(directory)
    if args.example:
        print(f"{args.example} {'built' if args.build_only else 'passed'}.")
        return
    if not args.skip_build:
        build_examples(args.jobs)
    for name, (directory, verify) in CORE.items():
        if verify != check_idl:
            print(f"Checking {name}", flush=True)
            verify(directory)
    print("Core examples passed.")


if __name__ == "__main__":
    main()
