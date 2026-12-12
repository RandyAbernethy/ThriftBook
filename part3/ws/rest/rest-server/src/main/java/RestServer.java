import jakarta.ws.rs.GET;
import jakarta.ws.rs.Path;
import jakarta.ws.rs.Produces;
import jakarta.ws.rs.QueryParam;
import jakarta.ws.rs.core.MediaType;
import org.glassfish.jersey.grizzly2.httpserver.GrizzlyHttpServerFactory;
import org.glassfish.jersey.server.ResourceConfig;
import org.glassfish.grizzly.http.server.HttpServer;
import java.io.IOException;
import java.net.URI;

@Path("tradehistory")
public class RestServer {
    public static final String BASE_URI = "http://localhost:"
        + System.getenv().getOrDefault("THRIFT_PORT", "8080") + "/rest-server/";

    public static void main(String[] args) throws IOException {
        GrizzlyHttpServerFactory.createHttpServer(URI.create(BASE_URI), 
                    new ResourceConfig().registerClasses(RestServer.class)
                        .property("jersey.config.server.wadl.disableWadl", true));
    }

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

    @GET
    @Path("/get_last_sale")
    @Produces(MediaType.APPLICATION_JSON)
    public TradeReport get_last_sale(@QueryParam("symbol") String symbol) {
        return new TradeReport(symbol, 25.50, 100, 1);
    }
}
