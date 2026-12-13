# Thrift HTTP servlet

This lesson uses Binary protocol over HTTP with the
[trade_report.thrift](src/main/thrift/trade_report.thrift) IDL.
Follow the [Tomcat setup](../../java/README.md#tomcat-for-servlet-lessons)
and set `CATALINA_HOME` for the server terminal and the automated check.

## Prerequisites

Follow the Ubuntu 24.04 setup for [Java](../../java/README.md).

## Run it yourself

### Terminal 1 — Generate bindings, package the project, and run the servlet

```sh
cd part3/ws/thrift-servlet
mvn generate-sources
mvn package
cp target/thrift-servlet.war "$CATALINA_HOME/webapps/"
"$CATALINA_HOME/bin/catalina.sh" run
```

### Terminal 2 — Run the packaged project’s client

```sh
cd part3/ws/thrift-servlet
mvn exec:java -Dexec.args=1
```

Maven generates Java bindings in `target/generated-sources/thrift` and
compiles both sides in the same module. Wait for Tomcat to finish deploying
the WAR. The client calls `http://localhost:8080/thrift-servlet/` and
prints a trade priced at `25.5`. Stop Tomcat with Ctrl+C.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=thrift-servlet
```
