import java.util.Scanner;
import org.apache.thrift.TException;
import org.apache.thrift.protocol.TProtocol;
import org.apache.thrift.protocol.TJSONProtocol;
import org.apache.thrift.transport.layered.TFramedTransport;
import org.apache.thrift.transport.TSocket;
import org.apache.thrift.transport.TTransport;

public class FactoryClient {
    public static void main(String[] args) throws TException {
        try (TTransport trans = new TFramedTransport(new TSocket("localhost", Integer.parseInt(System.getenv().getOrDefault("THRIFT_PORT", "9090"))));
             Scanner input = new Scanner(System.in)) {
            TProtocol proto = new TJSONProtocol(trans);
            Message.Iface client = new Message.Client(proto);
            trans.open();
            do {
                System.out.println("Message from server: " + client.motd());
                System.out.println("Enter to continue, 'q' to quit: ");
            } while (input.hasNextLine() && !input.nextLine().equalsIgnoreCase("q"));
        }
    }
}
