TARGET = client server
IDL = inherit.thrift
SVRSRC = inherit_server.cpp gen-cpp/SocialUpdate.cpp gen-cpp/SocialLookup.cpp
CLISRC = inherit_client.cpp gen-cpp/SocialUpdate.cpp gen-cpp/SocialLookup.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17
THRIFT ?= thrift

all: client server

GENERATED_HEADERS = gen-cpp/SocialUpdate.h gen-cpp/SocialLookup.h gen-cpp/inherit_types.h gen-cpp/simple_types.h

gen-cpp/SocialUpdate.cpp gen-cpp/SocialLookup.cpp $(GENERATED_HEADERS) &: $(IDL) simple.thrift
	$(THRIFT) -r --gen cpp $<

server: $(SVRSRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SVRSRC) $(LIBS) $(LDLIBS)

client: $(CLISRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(CLISRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) -r gen-cpp
	$(RM) $(TARGET)

.PHONY: all clean
