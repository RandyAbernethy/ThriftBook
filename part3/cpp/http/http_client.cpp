#include "../../../tools/example_port.h"
#include "gen-cpp/helloSvc.h"
#include <thrift/transport/THttpClient.h>
#include <thrift/protocol/TBinaryProtocol.h>
#include <exception>
#include <memory>
#include <iostream>

using namespace apache::thrift::transport;
using namespace apache::thrift::protocol;
using std::make_shared;

int main() {
    try {
        auto trans = make_shared<THttpClient>("127.0.0.1", lesson_port(9090), "/");
        auto proto = make_shared<TBinaryProtocol>(trans);
        helloSvcClient client(proto);

        trans->open();
        std::string msg;
        client.getMessage(msg, "world!");
        std::cout << msg << std::endl;
        trans->close();
    } catch (const std::exception& error) {
        std::cerr << error.what() << std::endl;
        return 1;
    }
}
