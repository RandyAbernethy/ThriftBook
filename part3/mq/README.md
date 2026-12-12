# Thrift messages over RabbitMQ

Compact protocol in AMQP message bodies.

The source IDLs are [trade_report.thrift](trade_report.thrift), [trade_report.thrift](trade_reader/src/main/thrift/trade_report.thrift).

From the repository root with the [toolchain](../../README.md#build-and-test) installed, run

```sh
make check-example EXAMPLE=rabbitmq
```

In both readers the first published trade decodes to `[1] MSFT @ 25.5 x 500`.

To run the programs yourself, first use `make build-example EXAMPLE=rabbitmq` from the root.
From this directory, with RabbitMQ running, start `python3 -u QuoteMon.py` or `mvn -f trade_reader/pom.xml exec:java`. In another terminal run `python3 QuoteGen.py 1`. The named check starts a temporary broker using `rabbitmq-server`.
