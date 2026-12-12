// Apache Thrift Network Transport in Java

import java.nio.charset.StandardCharsets;
import org.apache.thrift.transport.TSocket;
import org.apache.thrift.transport.TSimpleFileTransport;
import org.apache.thrift.transport.TTransport;
import org.apache.thrift.transport.TTransportException;

public class SockTrans {

    public static void main(String[] args) throws TTransportException {
        //Display web page
        int port = args.length > 0 ? Integer.parseInt(args[0]) : 8080;
        TTransport trans = new TSocket("127.0.0.1", port);
        final String msg = "GET / HTTP/1.0\r\n\r\n";
        trans.open();
        trans.write(msg.getBytes(StandardCharsets.US_ASCII));
        trans.flush();							
        read_trans(trans);
        trans.close();
        //Display file
        trans = new TSimpleFileTransport("SockTrans.java");
        trans.open();
        read_trans(trans);
        trans.close();
    }

    public static void read_trans(TTransport trans) {
        final int buf_size = 1024*8;
        byte[] buf = new byte[buf_size];

        while (true) {
            try {							
                int bytes_read = trans.read(buf, 0, buf_size);
                if (bytes_read <= 0 || buf_size < bytes_read) {
                   break;
                }
                System.out.print(new String(buf, 0, bytes_read, StandardCharsets.UTF_8));
            } catch (Throwable t) {
                break;
            }
        }
    }
}

