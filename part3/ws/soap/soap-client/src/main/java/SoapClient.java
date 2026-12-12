import org.thriftbook.TradeHistory;
import org.thriftbook.TradeHistoryService;
import org.thriftbook.TradeReport;

public class SoapClient {
    public static void main(String[] args) {
        TradeHistoryService svc = new TradeHistoryService();
        TradeHistory th = svc.getTradeHistoryPort();

        int count = args.length == 0 ? 1_000_000 : Integer.parseInt(args[0]);
        TradeReport trade = null;
        for (int i = 0; i < count; i++) {
            trade = th.getLastSale("AAPL");
        }
        if (trade != null) {
            System.out.println(trade.getSymbol() + " " + trade.getSize() + " @ " + trade.getPrice());
        }
    }
}
