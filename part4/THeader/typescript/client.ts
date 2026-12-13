import * as thrift from "thrift";
import * as Greeter from "./gen-nodejs/Greeter";

// The 0.25.0 runtime accepts a frame size cap as the third receiver argument.
const receiveFrame: (
  callback: (transport: thrift.TFramedTransport, seqid: number) => void,
  seqid: number,
  maxLength: number,
) => (data: Buffer) => void = thrift.TFramedTransport.receiver;

async function main(): Promise<void> {
  const requestId = "typescript-001";
  let replyId: string | undefined;

  class HeaderTransport extends thrift.TBufferedTransport {
    constructor(buffer?: Buffer, flush?: thrift.TTransportCallback) {
      super(buffer, flush);
      this.setWriteHeader("request-id", requestId);
    }

    static override receiver(
      callback: (transport: thrift.TBufferedTransport, seqid: number) => void,
      seqid: number,
    ): (data: Buffer) => void {
      // Wait for the full reply across TCP chunks. The framed receiver strips
      // the length prefix, so restore it for the native THeader parser.
      const receive = receiveFrame((transport) => {
        const { buf } = transport.borrow();
        const size = Buffer.alloc(4);
        size.writeUInt32BE(buf.length);
        thrift.TBufferedTransport.receiver(callback, seqid)(Buffer.concat([size, buf]));
      }, seqid, 64 * 1024);
      return (data) => {
        try {
          receive(data);
        } catch (error) {
          connection.emit("error", error);
        }
      };
    }
  }

  class HeaderProtocol extends thrift.THeaderProtocol {
    override writeMessageBegin(name: string, type: thrift.Thrift.MessageType, seqid: number): void {
      this.trans.setSeqId(seqid);
      super.writeMessageBegin(name, type, seqid);
    }

    override writeMessageEnd(): void {
      super.writeMessageEnd();
      // The generated Node client flushes the transport directly.
      this.trans.writeHeaders();
    }

    override readMessageBegin(): thrift.TMessage {
      const message = super.readMessageBegin();
      replyId = this.trans.getReadHeaders()["request-id"];
      return message;
    }
  }

  const port = Number(process.env.THRIFT_PORT ?? 9090);
  const connection = thrift.createConnection("127.0.0.1", port, {
    transport: HeaderTransport,
    protocol: HeaderProtocol,
    timeout: 3000,
  });
  const client = thrift.createClient<Greeter.Client>(Greeter, connection);

  try {
    const reply = await new Promise<string>((resolve, reject) => {
      connection.once("error", reject);
      connection.once("close", () => reject(new Error("Connection closed before reply")));
      connection.once("timeout", () => reject(new Error("Timed out waiting for reply")));
      client.hello("Thrift", (error: unknown, greeting: string) => {
        if (error) reject(error);
        else resolve(greeting);
      });
    });
    if (replyId !== requestId) {
      throw new Error(`Expected response request-id ${requestId}, got ${replyId}`);
    }
    console.log(`${reply}\nrequest-id: ${replyId}`);
  } finally {
    connection.destroy();
  }
}

main().catch((error: unknown) => {
  console.error(`RPC failed: ${error instanceof Error ? error.message : String(error)}`);
  process.exitCode = 1;
});
