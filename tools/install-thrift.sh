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

# OpenSSL 3 loads BIO error strings during initialization. Keep the explicit
# call for older OpenSSL releases and LibreSSL.
ssl_source="$source_dir/lib/c_glib/src/thrift/c_glib/transport/thrift_ssl_socket.c"
if ! grep -Fxq '  ERR_load_BIO_strings();' "$ssl_source"; then
    printf 'Expected the legacy BIO error string initializer in %s\n' "$ssl_source" >&2
    exit 1
fi
sed -i '/^  ERR_load_BIO_strings();$/c\
#if OPENSSL_VERSION_NUMBER < 0x30000000L || defined(LIBRESSL_VERSION_NUMBER)\
  ERR_load_BIO_strings();\
#endif' "$ssl_source"

# Prefer the POSIX poll header, with sys/poll.h as the fallback.
sed -i '/^#include <poll\.h>$/ {
    N
    N
    s/\n#endif\n#ifdef HAVE_SYS_POLL_H$/\n#elif defined(HAVE_SYS_POLL_H)/
}' "$source_dir/lib/cpp/src/thrift/transport/"{TSocket,TServerSocket,TSSLSocket,TNonblockingServerSocket}.cpp

# Thrift defines its own library install path. ClangTools is only used for lint targets.
cmake -S "$source_dir" -B "$workdir/build" \
    -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$prefix" -DLIB_INSTALL_DIR:STRING=lib \
    -DCMAKE_DISABLE_FIND_PACKAGE_ClangTools=ON \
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
