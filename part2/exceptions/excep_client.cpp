// Apache Thrift User Defined Exception Client in C++

#include "../../tools/example_port.h"
#include "gen-cpp/TradeHistory.h"
#include "gen-cpp/excep_types.h"
#include <thrift/transport/TSocket.h>
#include <thrift/transport/TBufferTransports.h>
#include <thrift/protocol/TBinaryProtocol.h>
#include <memory>
#include <iostream>

using namespace apache::thrift::transport;
using namespace apache::thrift::protocol;
using std::shared_ptr;
using std::make_shared;

int main(int argv, char * argc[]) {
    shared_ptr<TTransport> trans;
    trans = make_shared<TSocket>("localhost", lesson_port(9090));
    trans = make_shared<TBufferedTransport>(trans);
    auto proto = make_shared<TBinaryProtocol>(trans);
    TradeHistoryClient client(proto);

    try {
        trans->open();
        auto price = client.GetLastSale(argc[1]);
        std::cout << "[Client] received: " << price << std::endl;
    } catch (const BadFish & bf) {
        std::cout << "[Client] GetLastSale() call failed for fish: "
                  << bf.fish << ", error: " << bf.error_code << std::endl;
    } catch (...) {
        std::cout << "[Client] GetLastSale() call failed" << std::endl;
    }
    trans->close();
}
