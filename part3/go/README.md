# Go on Ubuntu 24.04

Start with the [shared Apache Thrift setup](../../README.md#install-apache-thrift-on-ubuntu-2404).
The Go lessons use Go 1.26 or later. Install the Linux build from the
[Go downloads page](https://go.dev/dl/). The commands below install Go 1.26.11
under your home directory on amd64 or arm64 and verify the official checksum.

```sh
go_version=1.26.11
go_arch="$(dpkg --print-architecture)"
go_sha=
case "$go_arch" in
  amd64) go_sha=9849f4e04ee35303714e34fbc3ac8ab44ea3e448a95aa182f91e3b9b79c710ec ;;
  arm64) go_sha=6c2f29b458b5add0835f18b776f69c8881a6d88428f1484a6da55755e620757e ;;
  *) printf 'Use the Go downloads page for %s\n' "$go_arch" ;;
esac
go_archive="$(mktemp)"
test -n "$go_sha" &&
  curl -fsSL --retry 3 "https://go.dev/dl/go$go_version.linux-$go_arch.tar.gz" -o "$go_archive" &&
  printf '%s  %s\n' "$go_sha" "$go_archive" | sha256sum -c - &&
  mkdir -p "$HOME/.local/opt/go$go_version" &&
  tar -xf "$go_archive" --strip-components=1 -C "$HOME/.local/opt/go$go_version"
```

In each lesson terminal, put Go on `PATH` and confirm the compiler versions.

```sh
export PATH="$HOME/.local/opt/go1.26.11/bin:$PATH"
go version
thrift --version
```

`go build` resolves the pinned Apache Thrift Go runtime from the lesson's
`go.mod` and verifies dependencies against `go.sum`. Follow
[Hello over buffered TCP](simple/README.md) or [Thrift over HTTP](http/README.md).
