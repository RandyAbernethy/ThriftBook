#include "../../../tools/example_port.h"
#include "gen-cpp/SocialLookup.h"
#include "processor_event_handler.h"

#include <thrift/protocol/TBinaryProtocol.h>
#include <thrift/server/TSimpleServer.h>
#include <thrift/transport/TBufferTransports.h>
#include <thrift/transport/TServerSocket.h>

#include <algorithm>
#include <array>
#include <cstddef>
#include <cstdint>
#include <iterator>
#include <memory>
#include <stdexcept>
#include <string>

using namespace apache::thrift::protocol;
using namespace apache::thrift::server;
using namespace apache::thrift::transport;

class SocialLookupHandler : public SocialLookupIf {
public:
    void GetSiteByRank(std::string& reply, std::int32_t rank) override {
        if (rank < 1) {
            throw std::invalid_argument("rank must be positive");
        }
        auto index = static_cast<std::size_t>(rank - 1);
        reply = index < sites_.size() ? sites_[index] : "";
    }

    std::int32_t GetSiteRankByName(const std::string& name) override {
        auto site = std::find(sites_.begin(), sites_.end(), name);
        return site == sites_.end() ? 0 : static_cast<std::int32_t>(std::distance(sites_.begin(), site)) + 1;
    }

private:
    const std::array<std::string, 3> sites_{"Facebook", "Twitter", "LinkedIn"};
};

int main() {
    auto handler = std::make_shared<SocialLookupHandler>();
    auto processor = std::make_shared<SocialLookupProcessor>(handler);
    processor->setEventHandler(std::make_shared<ProcessorEvents>());

    auto socket = std::make_shared<TServerSocket>("127.0.0.1", lesson_port(9090));
    auto transport = std::make_shared<TBufferedTransportFactory>();
    auto protocol = std::make_shared<TBinaryProtocolFactory>();
    TSimpleServer server(processor, socket, transport, protocol);
    server.serve();
}
