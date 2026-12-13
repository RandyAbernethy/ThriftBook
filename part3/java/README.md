# Java on Ubuntu 24.04

Follow the [shared Apache Thrift setup](../../README.md#install-apache-thrift-on-ubuntu-2404)
for the compiler. Install JDK 21 and Ant from Ubuntu. The Maven examples and
Ant's dependency target fetch the Java Thrift runtime from Maven Central.

```sh
sudo apt update
sudo apt install openjdk-21-jdk ant
```

Install Maven 3.10.3 using the same Apache release archive as the development
image. Extract it under your home directory.

```sh
maven_version=3.10.3
maven_archive="$(mktemp)"
curl -fsSL --retry 3 \
  "https://repo.maven.apache.org/maven2/org/apache/maven/apache-maven/$maven_version/apache-maven-$maven_version-bin.tar.gz" \
  -o "$maven_archive"
printf '%s  %s\n' \
  7d3df2acfb4fd2a6e0e2bd19509e336484cc7c205e6c26bdba4cf5656a6513ee64d97e8de0350eb484b8e905c9b4b0058b9a14086293fed788599b593a3c16ff \
  "$maven_archive" | sha512sum -c - &&
  mkdir -p "$HOME/.local/opt" &&
  tar -xf "$maven_archive" -C "$HOME/.local/opt"
```

Run these in both lesson terminals. `mvn -version` shows which JDK Maven uses
for the build and test processes.

```sh
export JAVA_HOME="/usr/lib/jvm/java-21-openjdk-$(dpkg --print-architecture)"
export PATH="$JAVA_HOME/bin:$HOME/.local/opt/apache-maven-3.10.3/bin:$PATH"
java -version
javac -version
mvn -version
ant -version
thrift --version
```

If you manage Java and Maven with [SDKMAN](https://sdkman.io/usage/), select
a JDK compatible with the repository's Java 21 build in each terminal and
confirm it with `mvn -version`.

Start with Hello using [Ant](simple/README.md) or [Maven](simple_mvn/README.md).
The [asynchronous client](async/README.md) demonstrates a timed-out call.

## Tomcat for servlet lessons

For [REST](../ws/rest/README.md), [SOAP](../ws/soap/README.md), and
[Thrift over HTTP](../ws/thrift-servlet/README.md), install the Tomcat 10.1
archive used by CI.

```sh
tomcat_version=10.1.63
tomcat_archive="$(mktemp)"
curl -fsSL --retry 3 \
  "https://archive.apache.org/dist/tomcat/tomcat-10/v$tomcat_version/bin/apache-tomcat-$tomcat_version.tar.gz" \
  -o "$tomcat_archive"
printf '%s  %s\n' \
  389f995f6b4abd81a5862b11ab3f239dcd22a158cd62ef97020aed6b1d6780a286f451a75db955d75495185217151373234970ddaf0de91ab3ed29cb0ded3ec3 \
  "$tomcat_archive" | sha512sum -c - &&
  mkdir -p "$HOME/.local/opt" &&
  tar -xf "$tomcat_archive" -C "$HOME/.local/opt"
```

Set `CATALINA_HOME` in each shell where you run Tomcat or its automated checks.

```sh
export CATALINA_HOME="$HOME/.local/opt/apache-tomcat-10.1.63"
"$CATALINA_HOME/bin/version.sh"
```

For manual runs, the named WAR file goes in `webapps/` and Tomcat starts in the
foreground with `bin/catalina.sh run`. The lesson lists the deployment name and
client command. The automated checks start their own temporary Tomcat instance.
