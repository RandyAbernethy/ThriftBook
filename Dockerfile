# Development image for The Programmer's Guide to Apache Thrift.
FROM docker.io/library/alpine:3.25.0@sha256:69447917796609cfd4bc55d0e4989e311549510ca3c5ee4eb768e25dce5f78bc AS thrift-build

RUN apk upgrade --no-cache \
    && apk add --no-cache \
        bash bison boost-dev ca-certificates cmake curl flex g++ glib-dev \
        libevent-dev linux-headers make openssl-dev pkgconf zlib-dev
COPY tools/install-thrift.sh /tmp/install-thrift.sh
RUN BUILD_JOBS=6 bash /tmp/install-thrift.sh /usr/local

FROM docker.io/library/alpine:3.25.0@sha256:69447917796609cfd4bc55d0e4989e311549510ca3c5ee4eb768e25dce5f78bc
LABEL org.opencontainers.image.title="ThriftBook development environment" \
      org.opencontainers.image.source="https://github.com/RandyAbernethy/ThriftBook"

RUN apk upgrade --no-cache \
    && apk add --no-cache \
        bash ca-certificates curl g++ glib-dev libevent-dev linux-headers make \
        openjdk21-jdk openssl-dev pkgconf python3 uv zlib-dev

RUN curl -fsSL --retry 3 \
        https://repo.maven.apache.org/maven2/org/apache/maven/apache-maven/3.10.3/apache-maven-3.10.3-bin.tar.gz \
        -o /tmp/maven.tar.gz \
    && echo '7d3df2acfb4fd2a6e0e2bd19509e336484cc7c205e6c26bdba4cf5656a6513ee64d97e8de0350eb484b8e905c9b4b0058b9a14086293fed788599b593a3c16ff  /tmp/maven.tar.gz' | sha512sum -c - \
    && tar -xf /tmp/maven.tar.gz -C /opt \
    && rm /tmp/maven.tar.gz

RUN curl -fsSL --retry 3 \
        https://archive.apache.org/dist/ant/binaries/apache-ant-1.10.18-bin.tar.gz \
        -o /tmp/ant.tar.gz \
    && echo 'c510d744876d8da48dabc9495b023b6ec5284a0f18b40ee50d98ce099e791ca5c73e3cd4c80d3c90d3efc03f9620be43aad0a373ed47198284f7e3373e0db2c3  /tmp/ant.tar.gz' | sha512sum -c - \
    && tar -xf /tmp/ant.tar.gz -C /opt \
        apache-ant-1.10.18/bin/ant apache-ant-1.10.18/lib/ant.jar \
        apache-ant-1.10.18/lib/ant-launcher.jar apache-ant-1.10.18/LICENSE \
        apache-ant-1.10.18/NOTICE \
    && rm /tmp/ant.tar.gz
COPY --from=thrift-build /usr/local/ /usr/local/

WORKDIR /ThriftBook
ENV PATH="/ThriftBook/.venv/bin:/opt/apache-maven-3.10.3/bin:/opt/apache-ant-1.10.18/bin:${PATH}"
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-cache --python /usr/bin/python3

COPY AGENTS.md LICENSE Makefile README.md pom.xml ./
COPY part1/ part1/
COPY part2/ part2/
COPY part3/ part3/
COPY part4/ part4/
COPY tools/ tools/
CMD ["/bin/bash"]
