#include "../../../tools/example_port.h"
#include "gen-cpp/helloSvc.h"
#include <thrift/server/TSimpleServer.h>
#include <thrift/transport/THttpServer.h>
#include <thrift/transport/TServerSocket.h>
#include <thrift/protocol/TBinaryProtocol.h>
#include <iostream>
#include <memory>

using namespace ::apache::thrift::server;
using namespace ::apache::thrift::protocol;
using namespace ::apache::thrift::transport;
using std::make_shared;

class helloSvcHandler : public helloSvcIf {
public:
    void getMessage(std::string& reply, const std::string& name) override {
        std::cout << "Server received: " << name << ", from client" << std::endl;
        reply = "Hello " + name;
    }
};

int main() {
    auto handler = make_shared<helloSvcHandler>();
    auto proc = make_shared<helloSvcProcessor>(handler);
    auto trans_svr = make_shared<TServerSocket>("127.0.0.1", lesson_port(9090));
    auto trans_fac = make_shared<THttpServerTransportFactory>();
    auto proto_fac = make_shared<TBinaryProtocolFactory>();
    TSimpleServer server(proc, trans_svr, trans_fac, proto_fac);
    server.serve();
    return 0;
}
