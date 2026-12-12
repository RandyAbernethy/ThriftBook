#include "../../../tools/example_port.h"
#include "gen-cpp/SocialLookup.h"

#include <thrift/TApplicationException.h>
#include <thrift/protocol/TBinaryProtocol.h>
#include <thrift/transport/TBufferTransports.h>
#include <thrift/transport/TSocket.h>

#include <exception>
#include <iostream>
#include <memory>
#include <string>

using apache::thrift::TApplicationException;
using namespace apache::thrift::protocol;
using namespace apache::thrift::transport;

int main() {
    try {
        auto socket = std::make_shared<TSocket>("127.0.0.1", lesson_port(9090));
        auto transport = std::make_shared<TBufferedTransport>(socket);
        auto protocol = std::make_shared<TBinaryProtocol>(transport);
        SocialLookupClient client(protocol);
        transport->open();

        std::string site;
        client.GetSiteByRank(site, 2);
        std::cout << "Site at rank 2: " << site << '\n';

        try {
            client.GetSiteByRank(site, -1);
            std::cerr << "Expected an application exception for rank -1\n";
            return 1;
        } catch (const TApplicationException& error) {
            std::cout << "Application exception: " << error.what() << '\n';
        }

        std::cout << "Twitter rank: " << client.GetSiteRankByName("Twitter") << '\n';
        transport->close();
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
