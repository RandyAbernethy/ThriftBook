import com.rabbitmq.client.Channel;
import com.rabbitmq.client.Connection;
import com.rabbitmq.client.ConnectionFactory;
import com.rabbitmq.client.DeliverCallback;
import java.io.IOException;
import java.util.concurrent.CountDownLatch;
import org.apache.thrift.TException;
import org.apache.thrift.protocol.TCompactProtocol;
import org.apache.thrift.transport.TMemoryInputTransport;

public class TradeReader {
    private static final String QUEUE_NAME = "trade_reports";

    public static void main(String[] args) throws Exception {
        ConnectionFactory factory = new ConnectionFactory();
        factory.setHost("localhost");
        factory.setPort(Integer.parseInt(System.getenv().getOrDefault("THRIFT_PORT", "5672")));
        CountDownLatch stopped = new CountDownLatch(1);

        try (Connection connection = factory.newConnection();
             Channel channel = connection.createChannel()) {
            channel.queueDeclare(QUEUE_NAME, false, false, false, null);

            DeliverCallback onTrade = (consumerTag, delivery) -> {
                try {
                    TradeReport trade = new TradeReport();
                    trade.read(new TCompactProtocol(new TMemoryInputTransport(delivery.getBody())));
                    System.out.println("[" + trade.seq_num + "] " + trade.symbol +
                                       " @ " + trade.price + " x " + trade.size);
                } catch (TException e) {
                    throw new IOException("Could not read trade report", e);
                }
            };
            channel.basicConsume(QUEUE_NAME, true, onTrade, tag -> stopped.countDown());
            System.out.println("Waiting for trade reports...");
            stopped.await();
        }
    }
}
