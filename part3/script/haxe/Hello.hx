import org.apache.thrift.*;
import org.apache.thrift.protocol.*;
import org.apache.thrift.transport.*;

class Hello {
    static function main() {
        try {
            var port = Sys.getEnv("THRIFT_PORT");
            var trans_ep = new TSocket("localhost", port == null ? 9095 : Std.parseInt(port));
            var trans_buf = new TBufferedTransport(trans_ep);
            var proto = new TBinaryProtocol(trans_buf);
            var client = new HelloSvcImpl(proto, proto);

            trans_buf.open();
            var msg = client.getMessage("World!");
            trans_buf.close();
            trace(msg);
        } catch(error : TException) {
            trace('Error: $error');
            Sys.exit(1);
        }
    }
}
 
