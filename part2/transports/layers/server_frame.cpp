// Apache Thrift Frame Layer Network Transport Server in C++ 

#include "../../../tools/example_port.h"
#include <thrift/transport/TServerSocket.h>
#include <thrift/transport/TBufferTransports.h>
#include <memory>
#include <string>
#include <iostream>

using namespace apache::thrift::transport;
using std::shared_ptr;
using std::make_shared;

int main()
{
    const std::string msg("Hello Thrift!\n");
    const std::string stop_cmd("STOP");
    const int buf_size = 1024*8;
    char buf[buf_size] = "";
    auto port = lesson_port(9090);

    auto acceptor = std::make_shared<TServerSocket>(port);
    acceptor->listen();
    std::cout << "[Server] listening on port " << port << std::endl;

    while (true) {
        auto trans_ep = acceptor->accept();
        auto trans = make_shared<TFramedTransport>(trans_ep);
        auto len = trans->read(reinterpret_cast<uint8_t *>(buf), buf_size);
        std::string request(buf, len);
        std::cout << "[Server] handling request: " << request << std::endl;
        trans->write(reinterpret_cast<const uint8_t *>(msg.c_str()), msg.length());
        trans->flush();
        trans->close();
        if (request.compare(0, stop_cmd.size(), stop_cmd) == 0) {
            break;
        }
    }

    std::cout << "[Server] exiting" << std::endl;
    acceptor->close();
}

