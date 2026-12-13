# Working on the ThriftBook examples

- Run `make examples` to find a lesson and open its README. The README links to
  the source IDL, explains the wire format, and gives the expected result.
- For a Thrift lesson, edit the source `.thrift` file to change its contract. Edit the handwritten
  client and handler in the same lesson. Build with `make build-example
  EXAMPLE=<name>` to regenerate the bindings using Apache Thrift 0.25.0.
  Keep generated bindings and build artifacts out of commits.
- Verify the change with `make check-example EXAMPLE=<name>` from the root.
  Preserve deliberately failing examples and assert their documented error.
  For new TCP lessons, honor `THRIFT_PORT` in both client and server and keep the
  book's port as the manual default. Keep servers scoped to the check.
- Run Python lessons with `uv run` from their example directories. Keep the
  shared Python dependencies in `pyproject.toml` and `uv.lock`.
- `make check` covers the core examples. `make check-all` runs the same checks as
  GitHub Actions, including the additional language and service lessons.

## Container build and Kubernetes standards

- After every container image build, fetch or verify the latest Trivy vulnerability database from upstream.
  Scan both the built image and its unpacked root filesystem with Trivy for vulnerabilities.
- Patch and rebuild until both scans report zero HIGH or CRITICAL findings. Scan the final build before
  handing it off or publishing it.
- For NASIC deployments, provide reproducible container builds that can be tagged and pushed to Storehouse.
  Most environments require a certificate to operate (CTO) for deployed images. Green dev is the exception.
- Use the actual build time in OCI creation metadata for every Storehouse-bound container image across all repositories.
  Fixed or synthetic build timestamps are permitted only for local comparison images.
- Set CPU and memory requests and limits for every Kubernetes container, including init containers and Jobs.
