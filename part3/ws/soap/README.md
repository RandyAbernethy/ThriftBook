# SOAP over HTTP

The servlet exposes the contract as WSDL.

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=soap
```

The client prints a trade priced at `25.5`.

To run the programs yourself, first use `make build-example EXAMPLE=soap` from the root.
From this directory, set `CATALINA_HOME` to a Tomcat 10.1 installation and run the named check. For a manual run, deploy `soap-servlet/target/soap-server.war` and invoke `mvn -f soap-client/pom.xml exec:java -Dexec.args=1`.
