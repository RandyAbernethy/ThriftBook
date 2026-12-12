TARGET = server client
IDL = hello.thrift
SVRSRC = hello_server.cpp gen-cpp/helloSvc.cpp
CLISRC = async_client.cpp gen-cpp/helloSvc.cpp

LIBS = -lthrift -pthread
CXXFLAGS ?= -Wall -std=c++17
THRIFT ?= thrift

all: server client

GENERATED_HEADERS = gen-cpp/helloSvc.h gen-cpp/hello_types.h

gen-cpp/helloSvc.cpp $(GENERATED_HEADERS) &: $(IDL)
	$(THRIFT) --gen cpp $<

server: $(SVRSRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SVRSRC) $(LIBS) $(LDLIBS)

client: $(CLISRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(CLISRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) -r gen-cpp
	$(RM) $(TARGET)

.PHONY: all clean
