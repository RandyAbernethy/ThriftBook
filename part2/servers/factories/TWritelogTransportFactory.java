
import java.util.concurrent.atomic.AtomicInteger;
import org.apache.thrift.transport.layered.TFramedTransport;
import org.apache.thrift.transport.TSimpleFileTransport;
import org.apache.thrift.transport.TTransport;
import org.apache.thrift.transport.TTransportException;
import org.apache.thrift.transport.TTransportFactory;

public class TWritelogTransportFactory extends TTransportFactory {

  private final AtomicInteger clientID;

  public TWritelogTransportFactory(int clientStartID) {
    clientID = new AtomicInteger(clientStartID);
  }

  @Override
  public TTransport getTransport(TTransport trans) throws TTransportException {
    TFramedTransport frame = new TFramedTransport(trans);
    TSimpleFileTransport log = new TSimpleFileTransport(
        "svr_log_" + clientID.incrementAndGet(), false, true);
    return new TTeeTransport(frame, log);
  }
}
