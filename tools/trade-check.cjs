const assert = require("node:assert/strict");
const thrift = require("../part3/node_modules/thrift");
const { BadFish, BadFishes } = require("../part3/nodejs/gen-nodejs/trade_types");
const TradeHistory = require("../part3/nodejs/gen-nodejs/TradeHistory");

const connection = thrift.createConnection("localhost", Number(process.env.THRIFT_PORT), {
  transport: thrift.TFramedTransport,
  protocol: thrift.TBinaryProtocol,
});
connection.on("error", error => { throw error; });
const client = thrift.createClient(TradeHistory, connection);
const call = (method, ...args) => new Promise((resolve, reject) => {
  client[method](...args, (error, value) => error ? reject(error) : resolve(value));
});

async function main() {
  const trades = await call("GetLastSaleList", ["Halibut", "Salmon"], false);
  assert.deepEqual(trades.map(trade => trade.fish), ["Halibut", "Salmon"]);
  assert.equal(typeof trades[0].price, "number");
  await assert.rejects(call("GetLastSale", "Cod"), error =>
    error instanceof BadFish && error.fish === "Cod" && error.error_code === 5);
  await assert.rejects(call("GetLastSaleList", ["Halibut", "Cod", "Eel"], true), error =>
    error instanceof BadFish && error.fish === "Cod" && error.error_code === 5);
  await assert.rejects(call("GetLastSaleList", ["Cod", "Eel"], false), error =>
    error instanceof BadFishes && error.fish_errors.Cod === 5 && error.fish_errors.Eel === 5);
  console.log("Trade replies verified");
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
}).finally(() => connection.end());
