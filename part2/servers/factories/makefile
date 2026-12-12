TARGET = client server
IDL = simple.thrift
SVRSRC = factory_server.cpp gen-cpp/Message.cpp
CLISRC = factory_client.cpp gen-cpp/Message.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17
THRIFT ?= thrift

all: client server

GENERATED_HEADERS = gen-cpp/Message.h gen-cpp/simple_types.h

gen-cpp/Message.cpp $(GENERATED_HEADERS) &: $(IDL)
	$(THRIFT) --gen cpp $<

server: $(SVRSRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SVRSRC) $(LIBS) $(LDLIBS)

client: $(CLISRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(CLISRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) -r gen-cpp
	$(RM) $(TARGET)

.PHONY: all clean
