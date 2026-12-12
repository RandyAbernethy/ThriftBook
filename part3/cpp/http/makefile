IDL = hello.thrift
GENERATED = gen-cpp/helloSvc.cpp gen-cpp/helloSvc.h gen-cpp/hello_types.h
PORT_HEADER = ../../../tools/example_port.h

CXXFLAGS ?= -Wall -std=c++17
THRIFT ?= thrift

all: server client

$(GENERATED) &: $(IDL)
	$(THRIFT) --gen cpp $<

server: http_server.cpp $(GENERATED) $(PORT_HEADER)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $< gen-cpp/helloSvc.cpp -lthrift $(LDLIBS)

client: http_client.cpp $(GENERATED) $(PORT_HEADER)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $< gen-cpp/helloSvc.cpp -lthrift $(LDLIBS)

clean:
	$(RM) -r gen-cpp
	$(RM) server client

.PHONY: all clean
