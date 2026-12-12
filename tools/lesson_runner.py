"""Shared process and port handling for the lesson checks."""

from contextlib import contextmanager
from contextvars import ContextVar
import os
from pathlib import Path
import signal
import socket
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent.parent
PYTHON = sys.executable
PORT = ContextVar("port", default=None)


def available_port():
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        return listener.getsockname()[1]


def command_args(command):
    port = PORT.get()
    return [str(arg).replace("{port}", str(port)) if port else str(arg) for arg in command]


def command_env(extra=None):
    env = os.environ.copy()
    if PORT.get():
        env["THRIFT_PORT"] = str(PORT.get())
    env.update(extra or {})
    return env


def build(directory, *command):
    print(f"[{directory}] {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT / directory, check=True)


def check(directory, expected, *command, input_text="", status=0, env=None):
    command = command_args(command)
    print(f"[{directory}] {' '.join(command)}", flush=True)
    result = subprocess.run(
        command, cwd=ROOT / directory, input=input_text, text=True, errors="replace",
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=45, env=command_env(env),
    )
    if result.returncode != status or expected not in result.stdout:
        raise RuntimeError(
            f"expected {expected!r} and exit status {status}, "
            f"got exit status {result.returncode}\n{result.stdout}"
        )


@contextmanager
def running(directory, *command, env=None, shutdown_signal=signal.SIGTERM):
    command = command_args(command)
    with tempfile.TemporaryFile() as log:
        process = subprocess.Popen(
            command, cwd=ROOT / directory, stdin=subprocess.PIPE,
            stdout=log, stderr=log, start_new_session=True, env=command_env(env),
        )

        def output():
            size = os.fstat(log.fileno()).st_size
            return os.pread(log.fileno(), 65536, max(0, size - 65536)).decode(errors="replace")

        try:
            yield process, output
        except Exception:
            print(f"[{directory}] {' '.join(command)}\n{output()}", file=sys.stderr)
            raise
        finally:
            try:
                os.killpg(process.pid, shutdown_signal)
            except ProcessLookupError:
                pass
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.wait()


def wait_for(process, condition, description, timeout=20):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline and (process is None or process.poll() is None):
        if condition():
            return
        time.sleep(0.05)
    status = f" (exit status {process.poll()})" if process is not None else ""
    raise RuntimeError(f"Timed out waiting for {description}{status}")


def listening(port):
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=0.2):
            return True
    except OSError:
        return False


@contextmanager
def server(directory, *command, ready=None, port=None, env=None):
    port = port or available_port()
    token = PORT.set(port)
    try:
        print(f"[{directory}] starting {command[0]} on port {port}", flush=True)
        with running(directory, *command, env=env) as (process, output):
            def started():
                return ready in output() if ready else listening(port)

            wait_for(process, started, f"{command[0]} on port {port}")
            yield port, output
    finally:
        PORT.reset(token)
