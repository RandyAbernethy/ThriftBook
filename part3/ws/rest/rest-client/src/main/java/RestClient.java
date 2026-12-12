import jakarta.ws.rs.client.Client;
import jakarta.ws.rs.client.ClientBuilder;
import jakarta.ws.rs.client.WebTarget;
import jakarta.ws.rs.core.MediaType;
import java.io.IOException;

public class RestClient {
    public static class TradeReport {
        public String  symbol;
        public double  price;
        public int     size;
        public int     seq_num;

        public TradeReport(){}
        public TradeReport(String symbol, double price, int size, int seq_num) {
            this.symbol = symbol;
            this.price = price;
            this.size = size;
            this.seq_num = seq_num;
        }
    } 

    public static void main(String[] args) throws IOException {
        int count = args.length == 0 ? 1_000_000 : Integer.parseInt(args[0]);
        try (Client client = ClientBuilder.newClient()) {
            WebTarget target = client.target("http://localhost:" + System.getenv().getOrDefault("THRIFT_PORT", "8080") + "/rest-server/");
            TradeReport trade = null;
            for (int i = 0; i < count; i++) {
                trade = target.path("tradehistory/get_last_sale")
                              .queryParam("symbol", "AAPL")
                              .request(MediaType.APPLICATION_JSON_TYPE)
                              .get(TradeReport.class);
            }
            if (trade != null) {
                System.out.println(trade.symbol + " " + trade.size + " @ " + trade.price);
            }
        }
    }
}
