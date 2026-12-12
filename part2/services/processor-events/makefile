IDL = ../simple/simple.thrift
GENERATED = gen-cpp/SocialLookup.cpp gen-cpp/SocialLookup.h gen-cpp/simple_types.h
PORT_HEADER = ../../../tools/example_port.h

CXXFLAGS ?= -Wall -std=c++17
THRIFT ?= thrift

all: server client

$(GENERATED) &: $(IDL)
	$(THRIFT) --gen cpp $<

server: server.cpp processor_event_handler.h $(GENERATED) $(PORT_HEADER)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $< gen-cpp/SocialLookup.cpp -lthrift $(LDLIBS)

client: client.cpp $(GENERATED) $(PORT_HEADER)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $< gen-cpp/SocialLookup.cpp -lthrift $(LDLIBS)

clean:
	$(RM) -r gen-cpp
	$(RM) server client

.PHONY: all clean
