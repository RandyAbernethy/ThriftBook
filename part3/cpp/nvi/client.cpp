#include "../../../tools/example_port.h"
#include "gen-cpp/NVITest.h"
#include "gen-cpp/nvi_types.h"
#include <thrift/transport/TSocket.h>
#include <thrift/transport/TBufferTransports.h>
#include <thrift/protocol/TBinaryProtocol.h>
#include <memory>
#include <iostream>
#include <string>

using namespace apache::thrift::transport;
using namespace apache::thrift::protocol;
using namespace apache::thrift::protocol;
using std::shared_ptr;
using std::make_shared;

int main(int argc, char** argv) {
    shared_ptr<TTransport> trans;
    trans = make_shared<TSocket>("localhost", lesson_port(8585));
    trans = make_shared<TBufferedTransport>(trans);
    auto proto = make_shared<TBinaryProtocol>(trans);
    NVITestClient client(proto);

    trans->open();
    Trade trade;
    trade.symbol = "F";
    trade.price = 13.10;
    trade.size = 2500;
    const int count = argc > 1 ? std::stoi(argv[1]) : 1000000;
    for (int i = 0; i < count; ++i) {
        client.report_trade(trade);
    }
    trans->close();
    std::cout << "Reported " << count << " trades" << std::endl;
}
