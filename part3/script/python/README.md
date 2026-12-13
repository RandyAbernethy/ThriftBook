# Python on Ubuntu 24.04

You need the Thrift 0.25.0 compiler on your `PATH` to generate Python bindings.
If `thrift --version` already reports `Thrift version 0.25.0`, you can use that
compiler. Otherwise, follow the [shared Apache Thrift setup](../../../README.md#install-apache-thrift-on-ubuntu-2404).

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) once on
Ubuntu or WSL.

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Open a fresh terminal at the repository root and sync the locked dependencies.
uv creates the shared Python environment for the Python Thrift runtime and
Pika, which the RabbitMQ lesson uses.

```sh
uv sync --locked
uv run python --version
thrift --version
```

Open either terminal in a lesson directory and run its scripts with `uv run`.
uv finds the project environment from that directory. Start with
[Python Hello](simple/README.md) or use Python as the server in
[cross-language Hello](../../../part1/hello/README.md).
