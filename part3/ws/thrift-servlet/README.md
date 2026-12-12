# Thrift HTTP servlet

Binary protocol over HTTP.

The source IDL is [trade_report.thrift](src/main/thrift/trade_report.thrift).

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=thrift-servlet
```

The client prints a trade priced at `25.5`.

To run the programs yourself, first use `make build-example EXAMPLE=thrift-servlet` from the root.
From this directory, set `CATALINA_HOME` to a Tomcat 10.1 installation and run the named check. For a manual run, deploy `target/thrift-servlet.war` and use `mvn exec:java -Dexec.args=1`.
