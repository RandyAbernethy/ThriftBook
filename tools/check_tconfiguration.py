"""Build and check the decoding limits lesson."""

from lesson_runner import PYTHON, ROOT, build, check, server, wait_for


def build_tconfiguration(directory):
    build(f"{directory}/python", "thrift", "--gen", "py", "../limits.thrift")

    go = f"{directory}/go"
    (ROOT / go / "target").mkdir(exist_ok=True)
    build(go, "thrift", "--gen", "go:skip_remote", "../limits.thrift")
    build(go, "go", "build", "-o", "target/server", "./server")
    build(go, "go", "build", "-o", "target/client", "./client")

    rust = f"{directory}/rust"
    (ROOT / rust / "gen-rs").mkdir(exist_ok=True)
    build(rust, "thrift", "--gen", "rs", "-out", "gen-rs", "../limits.thrift")
    build(rust, "cargo", "build", "--locked", "--bins")

    typescript = f"{directory}/typescript"
    build(typescript, "npm", "ci")
    build(typescript, "thrift", "--gen", "js:node,ts", "../limits.thrift")
    build(typescript, "npm", "run", "build")


def check_tconfiguration(directory):
    cases = (
        ("python", (PYTHON, "server.py"), (PYTHON, "client.py"), (
            ("frame", "RPC failed:", "larger than the maximum (128)"),
            ("string", "RPC failed:", "Length exceeded max allowed: 32"),
        )),
        ("go", ("./target/server",), ("./target/client",), (
            ("message", "RPC failed:", "Incorrect frame size (276)"),
            ("container", "container of 5 elements exceeds the limit of 4", None),
        )),
        ("rust", ("./target/debug/server",), ("./target/debug/client",), (
            ("depth", "Maximum recursion depth 4 exceeded", None),
        )),
        ("typescript", ("node", "target/server.js"), ("node", "target/client.js"), (
            ("frame", "RPC failed:", "larger than the maximum allowed 128 bytes"),
        )),
    )

    for language, server_command, client_command, rejected in cases:
        example = f"{directory}/{language}"
        normal_args = () if language == "python" else ("normal",)
        with server(example, *server_command) as (_, output):
            check(example, "Accepted: 2", *client_command, *normal_args)
            for case, reply, server_error in rejected:
                check(example, reply, *client_command, case, status=1)
                if server_error:
                    wait_for(None, lambda: server_error in output(), server_error, timeout=3)
                if output().count("Handled ") != 1:
                    raise RuntimeError(f"The {language} handler ran for the rejected {case} request")
            check(example, "Accepted: 2", *client_command, *normal_args)
            if output().count("Handled ") != 2:
                raise RuntimeError(f"Expected exactly two handler calls in {language}")
