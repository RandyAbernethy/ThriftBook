TARGET = client client2 server
IDL = simple.thrift
SVRSRC = event_server.cpp gen-cpp/Message.cpp
CLISRC = event_client.cpp gen-cpp/Message.cpp
CLI2SRC = event_client2.cpp gen-cpp/Message.cpp

LIBS = -lthrift -pthread
CXXFLAGS ?= -Wall -std=c++17
THRIFT ?= thrift

all: client client2 server

GENERATED_HEADERS = gen-cpp/Message.h gen-cpp/simple_types.h

gen-cpp/Message.cpp $(GENERATED_HEADERS) &: $(IDL)
	$(THRIFT) --gen cpp $<

server: $(SVRSRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SVRSRC) $(LIBS) $(LDLIBS)

client: $(CLISRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(CLISRC) $(LIBS) $(LDLIBS)

client2: $(CLI2SRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(CLI2SRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) -r gen-cpp
	$(RM) $(TARGET)

.PHONY: all clean
