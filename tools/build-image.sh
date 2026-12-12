#!/usr/bin/env bash
set -euo pipefail

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
image=${1:-localhost/thrift-book:0.25.0}
build_epoch=$(date +%s)
podman build --pull=missing --timestamp "$build_epoch" --tag "$image" "$repo"
image_id=$(podman image inspect --format '{{.Id}}' "$image")

# Refresh upstream databases before using one consistent snapshot for both scans.
trivy image --download-db-only
trivy image --download-java-db-only

scan_dir=$(mktemp -d)
trap 'rm -rf "$scan_dir"' EXIT
podman save --format docker-archive --output "$scan_dir/image.tar" "$image_id"

scan_status=0
trivy image --input "$scan_dir/image.tar" --scanners vuln --severity HIGH,CRITICAL \
    --skip-db-update --skip-java-db-update --exit-code 1 || scan_status=1
podman unshare bash -euc '
    rootfs=$(podman image mount "$1")
    trap '\''podman image unmount "$1" >/dev/null'\'' EXIT
    trivy rootfs --scanners vuln --severity HIGH,CRITICAL \
        --skip-db-update --skip-java-db-update --exit-code 1 "$rootfs"
' bash "$image_id" || scan_status=1
exit "$scan_status"
