import java.io.IOException;
import org.apache.thrift.TException;
import org.apache.thrift.transport.THttpClient;
import org.apache.thrift.protocol.TJSONProtocol;

public class ThriftClient {
    public static void main(String[] args) 
            throws IOException, TException {
        THttpClient trans = new THttpClient("http://localhost:" + System.getenv().getOrDefault("THRIFT_PORT", "8080") + "/thrift-servlet/");
        TJSONProtocol proto = new TJSONProtocol(trans);
        TradeHistory.Client client = new TradeHistory.Client(proto);

        int count = args.length == 0 ? 1_000_000 : Integer.parseInt(args[0]);
        TradeReport trade = null;
        for (int i = 0; i < count; i++) {
            trans.open();
            trade = client.get_last_sale("AAPL");
            trans.close();
        }
        if (trade != null) {
            System.out.println(trade.symbol + " " + trade.size + " @ " + trade.price);
        }
    }
}
