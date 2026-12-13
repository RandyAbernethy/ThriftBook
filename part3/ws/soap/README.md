# SOAP over HTTP

The Tomcat servlet exposes the contract as WSDL. Maven builds with the
[JAX-WS client bindings](soap-client/src/main/java/org/thriftbook) already
checked in. Follow the [Tomcat setup](../../java/README.md#tomcat-for-servlet-lessons)
and set `CATALINA_HOME` for the server terminal and the automated check.

## Prerequisites

Follow the Ubuntu 24.04 setup for [Java](../../java/README.md).

## Run it yourself

### Terminal 1 — Package and start the SOAP servlet

```sh
cd part3/ws/soap/soap-servlet
mvn package
cp target/soap-server.war "$CATALINA_HOME/webapps/"
"$CATALINA_HOME/bin/catalina.sh" run
```

### Terminal 2 — Build the SOAP client and call the service

```sh
cd part3/ws/soap/soap-client
mvn package
mvn exec:java -Dexec.args=1
```

After Tomcat deploys the WAR, its service publishes the
[WSDL](http://localhost:8080/soap-server/tradehistory?wsdl). The client
prints a trade priced at `25.5`. Stop Tomcat with Ctrl+C.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=soap
```
