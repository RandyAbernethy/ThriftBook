TARGET = server client
IDL = tree.thrift
SVRSRC = server.cpp gen-cpp/simple.cpp gen-cpp/tree_types.cpp
CLISRC = client.cpp gen-cpp/simple.cpp gen-cpp/tree_types.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17
THRIFT ?= thrift

all: server client

GENERATED_HEADERS = gen-cpp/simple.h gen-cpp/tree_types.h

gen-cpp/simple.cpp gen-cpp/tree_types.cpp $(GENERATED_HEADERS) &: $(IDL)
	$(THRIFT) --gen cpp $<

server: $(SVRSRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SVRSRC) $(LIBS) $(LDLIBS)

client: $(CLISRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(CLISRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) -r gen-cpp
	$(RM) $(TARGET)

.PHONY: all clean
