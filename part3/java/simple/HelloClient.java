// Apache Thrift Hello World Java Client

import org.apache.thrift.protocol.TBinaryProtocol;
import org.apache.thrift.transport.TSocket;
import org.apache.thrift.TException;

public class HelloClient {

    public static void main(String[] args) throws TException {
        try (TSocket trans = new TSocket("localhost", Integer.parseInt(System.getenv().getOrDefault("THRIFT_PORT", "9090")))) {
            TBinaryProtocol proto = new TBinaryProtocol(trans);
            helloSvc.Client client = new helloSvc.Client(proto);
            trans.open();
            String str = client.getMessage("world");
            System.out.println("[Client] received: " + str);
        }
    }
}

