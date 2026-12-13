# Borrowing a transport buffer

Binary operations over a memory buffer.

## Prerequisites

Follow the Ubuntu 24.04 setup for [C and C++](../../../part3/cpp/README.md).

## Run it yourself

### Build and run

```sh
cd part2/transports/borrow
make borrow
./borrow
```

The program writes and reads fields directly through the transport and Binary protocol.

The output includes the decoded `Trade(...)`.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=transport-borrow
```
