#!/usr/bin/env bash
set -euo pipefail

version=0.25.0
checksum=66da4707214c54c94bac082103dc67adaf9e08925662700f269170a7b534b214
prefix=${1:-/usr/local}
workdir=$(mktemp -d)
trap 'rm -rf "$workdir"' EXIT
archive="$workdir/thrift-$version.tar.gz"

curl --fail --silent --show-error --location --retry 3 \
    "https://archive.apache.org/dist/thrift/$version/thrift-$version.tar.gz" -o "$archive"
printf '%s  %s\n' "$checksum" "$archive" | sha256sum -c -
tar -xf "$archive" -C "$workdir"
source_dir="$workdir/thrift-$version"

cmake -S "$source_dir" -B "$workdir/build" \
    -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$prefix" -DCMAKE_INSTALL_LIBDIR=lib \
    -DBUILD_SHARED_LIBS=ON -DBUILD_TESTING=OFF -DBUILD_TUTORIALS=OFF \
    -DWITH_LIBEVENT=ON -DWITH_ZLIB=ON -DWITH_OPENSSL=ON -DWITH_C_GLIB=ON \
    -DWITH_QT5=OFF -DWITH_JAVA=OFF -DWITH_PYTHON=OFF -DWITH_NODEJS=OFF -DWITH_JAVASCRIPT=OFF
cmake --build "$workdir/build" --parallel "${BUILD_JOBS:-4}"
cmake --install "$workdir/build"

test -e "$prefix/lib/libthrift_c_glib.so"
test -e "$prefix/lib/libthriftnb.so"
test -e "$prefix/lib/libthriftz.so"

install -Dm644 "$source_dir/lib/js/src/thrift.js" "$prefix/share/thrift/thrift.js"
mkdir -p "$prefix/share/thrift/perl" "$prefix/share/thrift/haxe"
cp -R "$source_dir/lib/perl/lib/." "$prefix/share/thrift/perl/"
cp -R "$source_dir/lib/haxe/src/." "$prefix/share/thrift/haxe/"
