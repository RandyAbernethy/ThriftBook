#!/bin/sh
set -eu
for protocol in b c j; do
    ./proto_write_times m "$protocol"
    ./proto_write_times f "$protocol"
    ./proto_write_times f "$protocol" b
done
