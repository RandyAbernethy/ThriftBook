# Thrift messages over RabbitMQ

Compact protocol in AMQP message bodies. The Python producer and consumer
use [trade_report.thrift](trade_report.thrift), and the Java consumer
[uses the same contract](trade_reader/src/main/thrift/trade_report.thrift).

## Ubuntu 24.04 setup

Follow the [Python setup](../script/python/README.md) for the Thrift and
Pika runtimes. Install the local message broker and check that it is ready.

```sh
sudo apt update
sudo apt install rabbitmq-server
sudo systemctl start rabbitmq-server
sudo rabbitmq-diagnostics -q ping
```

The broker listens on port 5672. The example uses the local RabbitMQ guest account.

## Run it yourself

### Terminal 1 — Generate the bindings and start the consumer

```sh
cd part3/mq
thrift --gen py trade_report.thrift
uv run python -u QuoteMon.py
```

### Terminal 2 — Publish one message

```sh
cd part3/mq
uv run QuoteGen.py 1
```

The producer prints `Sent trade for MSFT`, and the consumer decodes
`[1] MSFT @ 25.5 x 500`. Stop the consumer with Ctrl+C.

### Try the Java consumer

Follow the [Java setup](../java/README.md). With the Python consumer
stopped, run these from the repository root in Terminal 1.

```sh
cd part3/mq/trade_reader
mvn generate-sources
mvn package
mvn exec:java
```

Publish again from Terminal 2. Run one consumer at a time so you can see which process receives the message.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=rabbitmq
```
