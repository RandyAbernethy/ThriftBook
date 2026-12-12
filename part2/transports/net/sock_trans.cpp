// Apache Thrift Network Transport in C++ 

#include <thrift/transport/TSocket.h>			
#include <thrift/transport/TSimpleFileTransport.h>	
#include <memory>
#include <iostream>

using namespace apache::thrift::transport;

void read_trans(TTransport * trans) {	
    const int buf_size = 1024*8;
    char buf[buf_size];

    while (true) {
        int bytes_read = trans->read(reinterpret_cast<uint8_t *>(buf), buf_size-1);
        if (bytes_read <= 0 || buf_size <= bytes_read)
            break;
        buf[bytes_read] = '\0';
        std::cout << buf << std::endl;
    } 
}

int main(int argc, char** argv)
{
    //Display web page
    const int port = argc > 1 ? std::stoi(argv[1]) : 8080;
    std::unique_ptr<TTransport> trans(new TSocket("127.0.0.1", port));
    trans->open();     							                     
    constexpr char request[] = "GET / HTTP/1.0\r\n\r\n";
    trans->write(reinterpret_cast<const uint8_t*>(request), sizeof(request) - 1);
    trans->flush();                           				
    read_trans(trans.get());
    trans->close();       						
    //Display file
    trans.reset(new TSimpleFileTransport("sock_trans.cpp"));  		
    trans->open();                            				
    read_trans(trans.get());							
    trans->close();       
}

