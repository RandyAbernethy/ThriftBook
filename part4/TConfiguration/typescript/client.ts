import * as thrift from "thrift";
import * as Decoder from "./gen-nodejs/Decoder";
import { Sample } from "./gen-nodejs/limits_types";

async function main(): Promise<void> {
  const choice = process.argv[2];
  if (choice !== "normal" && choice !== "frame") {
    throw new Error("usage: node target/client.js normal|frame");
  }
  const sample = new Sample({
    note: choice === "frame" ? "a".repeat(192) : "ok",
    values: [10, 20],
  });

  const port = Number(process.env.THRIFT_PORT ?? 9090);
  const connection = thrift.createConnection("127.0.0.1", port, {
    protocol: thrift.TBinaryProtocol,
    transport: thrift.TFramedTransport,
    timeout: 3000,
  });
  const client = thrift.createClient<Decoder.Client>(Decoder, connection);

  try {
    const count = await new Promise<number>((resolve, reject) => {
      connection.once("error", reject);
      connection.once("close", () => reject(new Error("Connection closed before reply")));
      connection.once("timeout", () => reject(new Error("Timed out waiting for reply")));
      client.count_values(sample, (error: unknown, reply: number) => {
        if (error) reject(error);
        else resolve(reply);
      });
    });
    console.log(`Accepted: ${count}`);
  } finally {
    connection.destroy();
  }
}

main().catch((error: unknown) => {
  console.error(`RPC failed: ${error instanceof Error ? error.message : String(error)}`);
  process.exitCode = 1;
});
