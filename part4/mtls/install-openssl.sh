#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "$0")"
prefix="$PWD/.openssl"
version=3.5.10
archive="openssl-$version.tar.gz"
sha256=809c73022dfbda5dc7c6c6908cb838d59cbbace61c02f4e6b5cbf0b3c456ca03

if [[ -f "$prefix/lib/libssl.a" && -f "$prefix/lib/libcrypto.a" &&
      -f "$prefix/include/openssl/ssl.h" && -x "$prefix/bin/openssl" &&
      $("$prefix/bin/openssl" version) == "OpenSSL $version "* ]]; then
    "$prefix/bin/openssl" version
    exit 0
fi

work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd -- "$work"
curl -fsSL --retry 3 "https://github.com/openssl/openssl/releases/download/openssl-$version/$archive" -o "$archive"
printf '%s  %s\n' "$sha256" "$archive" | sha256sum -c -
tar -xzf "$archive"
cd "openssl-$version"

./Configure --prefix="$prefix" --libdir=lib no-shared no-tests
make -s -j"${BUILD_JOBS:-4}" build_sw
make -s install_sw
"$prefix/bin/openssl" version
