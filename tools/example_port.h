#pragma once

#include <cstdlib>
#include <string>

inline int lesson_port(int default_port) {
    const char* port = std::getenv("THRIFT_PORT");
    return port ? std::stoi(port) : default_port;
}
