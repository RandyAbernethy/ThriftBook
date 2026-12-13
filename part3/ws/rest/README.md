# REST and JSON

This lesson uses HTTP and JSON. The
[Java resource classes](rest-server/src/main/java) define the contract.
The server and client compile ordinary Java sources.

## Prerequisites

Follow the Ubuntu 24.04 setup for [Java](../../java/README.md).

## Run it yourself

### Terminal 1 — Build and start the standalone Grizzly server

```sh
cd part3/ws/rest/rest-server
mvn package
mvn exec:java
```

### Terminal 2 — Build the client and make one request

```sh
cd part3/ws/rest/rest-client
mvn package
mvn exec:java -Dexec.args=1
```

The client prints a trade priced at `25.5`. The standalone server listens
at `http://localhost:8080/rest-server/`. Stop it with Ctrl+C before
starting the servlet, which uses the same port and URL.

### Terminal 1 — Package and run the servlet in Tomcat

Follow the [Tomcat setup](../../java/README.md#tomcat-for-servlet-lessons)
and set `CATALINA_HOME` in this shell. From the repository root, run

```sh
cd part3/ws/rest/rest-servlet
mvn package
cp target/rest-server.war "$CATALINA_HOME/webapps/"
"$CATALINA_HOME/bin/catalina.sh" run
```

Wait for Tomcat to finish deploying `rest-server.war`, then repeat the
client command from Terminal 2. The trade again shows `25.5`. Stop
Tomcat with Ctrl+C. Set `CATALINA_HOME` in the shell running the
automated check as well.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=rest
```
