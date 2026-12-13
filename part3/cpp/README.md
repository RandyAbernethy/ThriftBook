# C and C++ on Ubuntu 24.04

Follow the [shared Apache Thrift setup](../../README.md#install-apache-thrift-on-ubuntu-2404).
It installs GCC, GNU Make, and the dependencies for the Thrift 0.25.0
compiler and C and C++ runtimes. The C++ examples use C++17 and GNU Make
4.3 or later. Run the shared shell exports in both terminals so the linker
and the programs can find the installed libraries.

From the repository root, check your setup.

```sh
cc --version
c++ --version
make --version
thrift --version
ls .thrift/lib/libthrift{,_c_glib,nb,z}.so
```

Start with [Hello over TCP](simple/README.md) or [Hello over HTTP](http/README.md).
Try [the asynchronous client](async/README.md), [the nonblocking server](nbsvr/README.md),
or [virtual and nonvirtual interfaces](nvi/README.md) next.
