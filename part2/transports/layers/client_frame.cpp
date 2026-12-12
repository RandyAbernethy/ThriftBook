// Apache Thrift Manual Framing Network Transport Client in C++ 

#include "../../../tools/example_port.h"
#include <thrift/transport/TSocket.h>
#include <string>
#include <iostream>

using namespace apache::thrift::transport;

int main(int argc, char **argv)
{
    TSocket trans("localhost", lesson_port(9090));
    const auto max_frame_size = static_cast<uint32_t>(trans.getConfiguration()->getMaxFrameSize());
    const std::string msg = (argc > 1) ? argv[1] : "Test";
    if (msg.size() > max_frame_size) {
        std::cerr << "[Client] Request exceeds the maximum frame size" << std::endl;
        return 1;
    }

    try {
        trans.open();

        //Send a framed message
        uint32_t frame_size = htonl(msg.size());
        trans.write(reinterpret_cast<const uint8_t *>(&frame_size), sizeof(frame_size));
        trans.write(reinterpret_cast<const uint8_t *>(msg.data()), msg.size());
        trans.flush();

        //TCP can deliver both the header and the payload in multiple reads.
        trans.readAll(reinterpret_cast<uint8_t *>(&frame_size), sizeof(frame_size));
        frame_size = ntohl(frame_size);
        if (frame_size > max_frame_size) {
            std::cerr << "[Client] Response exceeds the maximum frame size" << std::endl;
            return 1;
        }

        std::string response(frame_size, '\0');
        trans.readAll(reinterpret_cast<uint8_t *>(response.data()), frame_size);
        std::cout << "[Client] " << response << std::endl;
    } catch (const TTransportException& error) {
        std::cerr << "[Client] " << error.what() << std::endl;
        return 1;
    }
}

