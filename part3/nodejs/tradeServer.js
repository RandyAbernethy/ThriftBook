//PNWF Node.js Price Server Mock
var Thrift = require('thrift');
var TradeTypes = require('./gen-nodejs/trade_types.js');
var TradeHistory = require('./gen-nodejs/TradeHistory.js');
var tradeUtils = require('./tradeUtils.js');

const tradedFish = new Set(["Halibut", "Salmon", "Ono", "Tuna"]);
const invalidFishCode = 5;

// Thrift 0.25's generated JS map writer uses methods on the map object.
// Write this map from entries so fish symbols can be any string.
class BadFishesReply extends TradeTypes.BadFishes {
  constructor(errors) {
    super();
    this.fish_errors = Object.fromEntries(errors);
  }

  [Symbol.for("write")](output) {
    const { MAP, STRING, I16 } = Thrift.Thrift.Type;
    const errors = Object.entries(this.fish_errors);
    output.incrementRecursionDepth();
    try {
      output.writeStructBegin("BadFishes");
      output.writeFieldBegin("fish_errors", MAP, 1);
      output.writeMapBegin(STRING, I16, errors.length);
      for (const [fish, code] of errors) {
        output.writeString(fish);
        output.writeI16(code);
      }
      output.writeMapEnd();
      output.writeFieldEnd();
      output.writeFieldStop();
      output.writeStructEnd();
    } finally {
      output.decrementRecursionDepth();
    }
  }
}

//Mock trade support
var getMockTrade = (function() {
  let next_trade_id = 1;
  return function(fish) {
    const timestamp = tradeUtils.getTimeStamp();
    return new TradeTypes.Trade({
      fish: fish,
      date_time: timestamp,
      price: (1055 + timestamp.second) / 100,
      amount: new TradeTypes.FishSizeUnit({pounds: 175 + (next_trade_id%12 * 20)}),
      market: (next_trade_id % 2 == 0) ? 
                TradeTypes.Market['SanFrancisco'] :
                TradeTypes.Market['Portland'],  
      id: next_trade_id++
    });
  };
})();

//TradeHistory service behavior
var TradeHistoryHandler = {
  GetLastSale: function(fish, result) {
    if (!tradedFish.has(fish)) {
      result(new TradeTypes.BadFish({fish: fish ?? "", error_code: invalidFishCode}), null);
    } else {
      var trade = getMockTrade(fish);
      tradeUtils.logTrade(trade);
      result(null, trade);
    }
  },
  GetLastSaleList: function(fishes, fail_fast, result) {
    if (!fishes) {
      result(new TradeTypes.BadFish({fish: "", error_code: invalidFishCode}), null);
      return;
    }

    const errors = [];
    for (const fish of fishes) {
      if (tradedFish.has(fish)) {
        continue;
      }
      if (fail_fast) {
        result(new TradeTypes.BadFish({fish: fish, error_code: invalidFishCode}), null);
        return;
      }
      errors.push([fish, invalidFishCode]);
    }
    if (errors.length) {
      result(new BadFishesReply(errors), null);
      return;
    }

    const trades = fishes.map(getMockTrade);
    trades.forEach(tradeUtils.logTrade);
    result(null, trades);
  }
};

//Setup and run the server
var ServerOpt = {
  protocol: Thrift.TBinaryProtocol,
  transport: Thrift.TFramedTransport
}
var port = Number(process.env.THRIFT_PORT ?? 8585);
Thrift.createServer(TradeHistory, TradeHistoryHandler, ServerOpt).listen(port, function() {
  console.log("Thrift Server running on port: " + port);
});

