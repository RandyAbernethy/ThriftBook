import "thrift";

// THeader is exported by thrift 0.25.0 but omitted by @types/thrift.
declare module "thrift" {
  interface TBufferedTransport {
    setWriteHeader(key: string, value: string): void;
    getReadHeaders(): Record<string, string | undefined>;
    setSeqId(id: number): void;
    writeHeaders(): void;
  }

  interface TFramedTransport {
    borrow(): { buf: Buffer };
  }

  const THeaderProtocol: new (transport: TTransport) => TProtocol & {
    readonly trans: TBufferedTransport;
  };
}
