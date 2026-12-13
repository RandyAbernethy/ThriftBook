"""Build the THeader lesson and check all four clients against one Go server."""

from lesson_runner import PYTHON, ROOT, build, check, server


def build_theader(directory):
    build(f"{directory}/python", "thrift", "--gen", "py", "../greeting.thrift")

    go = f"{directory}/go"
    (ROOT / go / "target").mkdir(exist_ok=True)
    build(go, "thrift", "--gen", "go:skip_remote", "../greeting.thrift")
    build(go, "go", "build", "-o", "target/server", "./server")
    build(go, "go", "build", "-o", "target/client", "./client")

    rust = f"{directory}/rust"
    (ROOT / rust / "gen-rs").mkdir(exist_ok=True)
    build(rust, "thrift", "--gen", "rs", "-out", "gen-rs", "../greeting.thrift")
    build(rust, "cargo", "build", "--locked")

    typescript = f"{directory}/typescript"
    build(typescript, "npm", "ci")
    build(typescript, "thrift", "--gen", "js:node,ts", "../greeting.thrift")
    build(typescript, "npm", "run", "build")


def check_theader(directory):
    clients = (
        ("go", ("./target/client",)),
        ("python", (PYTHON, "client.py")),
        ("rust", ("./target/debug/thriftbook-theader",)),
        ("typescript", ("node", "target/client.js")),
    )
    with server(f"{directory}/go", "./target/server") as (_, output):
        for language, command in clients:
            request_id = f"{language}-001"
            expected = f"Hello, Thrift!\nrequest-id: {request_id}"
            if language == "python":
                expected += "\nSecond call: no request-id"
            check(f"{directory}/{language}", expected, *command)
            if f'Handled hello with request-id="{request_id}"' not in output():
                raise RuntimeError(f"Go server did not receive request-id {request_id!r}")
