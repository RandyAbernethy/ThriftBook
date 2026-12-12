#include "../../../tools/example_port.h"
#include "gen-cpp/trade_report_types.h"
#include "gen-cpp/TradeHistory.h"
#include <thrift/TProcessor.h>
#include <thrift/transport/TBufferTransports.h>
#include <thrift/protocol/TCompactProtocol.h>
#include <thrift/transport/TNonblockingServerSocket.h>
#include <thrift/server/TNonblockingServer.h>
#include <thrift/concurrency/ThreadManager.h>
#include <thrift/concurrency/ThreadFactory.h>
#include <future>
#include <memory>
#include <thread>
#include <iostream>
#include <string>
#include <atomic>

using namespace ::apache::thrift::transport;
using namespace ::apache::thrift::protocol;
using namespace ::apache::thrift::server;
using namespace ::apache::thrift::concurrency;
using namespace ::apache::thrift;
using namespace TradeReporting;
using std::shared_ptr;
using std::make_shared;
using std::dynamic_pointer_cast;

class TradeHistoryHandler : virtual public TradeHistoryIf {
public:
    TradeHistoryHandler(const TConnectionInfo & ci, int con_count) :
            con_id(con_count), call_count(0) {
        auto sock = dynamic_pointer_cast<TSocket>(ci.transport);
        std::string soc_info;
        if (sock) {
            soc_info = sock->getSocketInfo();
        }
        std::cout << "[Server] ConCreate : " <<  std::this_thread::get_id()
                  << ':' << con_id << ':' << call_count
                  << " (" << soc_info << ')' << std::endl;
    }
    virtual ~TradeHistoryHandler() {
        std::cout << "[Server] ConDelete : " <<  std::this_thread::get_id()
                  << ':' << con_id << ':' << call_count << std::endl;
    }
    void get_last_sale(TradeReport& trade, const std::string& symbol) override {
        trade.seq_num = (con_id * 10000) + (++call_count);
        trade.symbol = symbol;
        if (0 == symbol.compare("APPL")) {
            trade.price = 127.61;
            trade.size = 500;
        } else if (0 == symbol.compare("MSFT")) {
            trade.price = 46.23;
            trade.size = 400;
        } else {
            trade.price = 0.0;
            trade.size = 0;
        }

        std::cout << "[Server] GetLastSale(" <<  std::this_thread::get_id()
                  << ':' << con_id << ':' << call_count << ") returning: "
                  << trade.seq_num << "> "
                  << trade.symbol << " - " << trade.size << " @ "
                  << trade.price << std::endl;
    }
private:
    const int con_id;
    int call_count;
};

class TradeHistoryFactory : virtual public TradeHistoryIfFactory {
public:
    TradeHistoryFactory() : con_count(0) {;}
    virtual TradeHistoryIf* getHandler(const TConnectionInfo & ci) override {
        return new TradeHistoryHandler(ci, ++con_count);
    }
    virtual void releaseHandler(TradeHistoryIf * handler) override { delete handler; }
private:
    int con_count;
};


int main() {
    //Setup server parameters
    auto port = lesson_port(9090);
    auto hw_threads = std::thread::hardware_concurrency();
    int worker_threads = hw_threads * 1.5 + 1;
    auto trans = make_shared<TNonblockingServerSocket>(port);


    //Create I/O factories
    auto handler_fac = make_shared<TradeHistoryFactory>();
    auto proc_fac = make_shared<TradeHistoryProcessorFactory>(handler_fac);
    auto proto_fac = make_shared<TCompactProtocolFactoryT<TMemoryBuffer>>();

    //Setup the worker-thread manager
    auto thread_man = ThreadManager::newSimpleThreadManager(worker_threads);
    thread_man->threadFactory(make_shared<ThreadFactory>());
    thread_man->start();

    //Start the server on a background thread
    TNonblockingServer server(proc_fac, proto_fac, trans, thread_man);
    //One I/O thread lets this example wait for its stop notification pipe.
    server.setNumIOThreads(1);
    std::promise<void> ready;
    auto listening = ready.get_future();
    std::thread server_thread([&server, &ready]() {
        server.registerEvents(nullptr);
        ready.set_value();
        server.serve();
    });
    listening.wait();

    //Log status and wait for user to quit
    std::string str;
    do {
        std::cout << "[Server (" << hw_threads << ", "
                  << server.getNumIOThreads() << '/'
                  << thread_man->workerCount() << "):"
                  << port << "] Enter 'q' to quit" << std::endl;
    } while (std::getline(std::cin, str) && str[0] != 'q');

    //Stop the server, wait for I/O and worker threads then exit
    server.stop();
    std::cout   << "waiting for server to exit..." << std::endl;
    server_thread.join();
    std::cout << "service complete, exiting." << std::endl;
    return 0;
}

