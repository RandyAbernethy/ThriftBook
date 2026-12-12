# REST and JSON

The examples use HTTP and JSON. Their contract is defined by the Java resource classes.

From the repository root with the [toolchain](../../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=rest
```

Both implementations return a trade priced at `25.5`.

To run the programs yourself, first use `make build-example EXAMPLE=rest` from the root.
From this directory, run `mvn -f rest-server/pom.xml exec:java` in one terminal and `mvn -f rest-client/pom.xml exec:java -Dexec.args=1` in another. The named check also runs the servlet on Tomcat 10.1 using `CATALINA_HOME`.
