# Rust on Ubuntu 24.04

Follow the [shared Apache Thrift setup](../../README.md#install-apache-thrift-on-ubuntu-2404)
for the compiler and system linker. Install Rust and Cargo with
[rustup](https://rust-lang.org/tools/install/). The lessons support Rust 1.89
or later. These commands use the same version as CI.

```sh
curl --proto '=https' --tlsv1.2 -fsSL https://sh.rustup.rs | \
  sh -s -- -y --profile minimal --default-toolchain 1.89.0
. "$HOME/.cargo/env"
rustc --version
cargo --version
thrift --version
```

Source `$HOME/.cargo/env` in a fresh shell if Cargo is unavailable there.
`cargo build --locked` fetches the Rust Thrift runtime and other dependencies
from the versions in the lesson's `Cargo.lock`.

Follow [Hello over buffered TCP](simple/README.md) or [Thrift over HTTP](http/README.md).
