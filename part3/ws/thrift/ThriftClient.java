import java.io.IOException;
import org.apache.thrift.TException;
import org.apache.thrift.transport.TSocket;
import org.apache.thrift.protocol.TBinaryProtocol;

public class ThriftClient {
    public static void main(String[] args) 
            throws IOException, TException {
        TSocket trans = new TSocket("localhost", Integer.parseInt(System.getenv().getOrDefault("THRIFT_PORT", "9090")));
        TBinaryProtocol proto = new TBinaryProtocol(trans);
        TradeHistory.Client client = new TradeHistory.Client(proto);

        trans.open();
        int count = args.length == 0 ? 1_000_000 : Integer.parseInt(args[0]);
        TradeReport trade = null;
        for (int i = 0; i < count; i++) {
            trade = client.get_last_sale("APPL");
        }
        if (trade != null) {
            System.out.println(trade.symbol + " " + trade.size + " @ " + trade.price);
        }
        trans.close();
    }
}

