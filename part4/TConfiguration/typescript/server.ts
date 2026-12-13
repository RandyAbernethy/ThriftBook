import * as thrift from "thrift";
import * as Decoder from "./gen-nodejs/Decoder";
import { Sample } from "./gen-nodejs/limits_types";

const options = {
  protocol: thrift.TBinaryProtocol,
  transport: thrift.TFramedTransport,
  maxLength: 128,
};

const handler = {
  count_values(sample: Sample): number {
    const count = sample.values.length;
    console.log(`Handled ${count} values`);
    return count;
  },
};

const port = Number(process.env.THRIFT_PORT ?? 9090);
const server = thrift.createServer(Decoder, handler, options);
server.on("error", (error: Error) => console.error(`Server error: ${error.message}`));
server.listen(port, "127.0.0.1", () => console.log(`Serving on 127.0.0.1:${port}`));
