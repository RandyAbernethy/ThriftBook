TARGET = nvi_server vi_server client
SIDL = nvi.thrift
NVISVRSRC = nvi_server.cpp gen-cpp/NVITest.cpp gen-cpp/nvi_types.cpp
VISVRSRC = vi_server.cpp gen-cpp/NVITest.cpp gen-cpp/nvi_types.cpp
CLISRC = client.cpp gen-cpp/NVITest.cpp gen-cpp/nvi_types.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17
THRIFT ?= thrift

all: nvi_server vi_server client

GENERATED_HEADERS = gen-cpp/nvi_types.h gen-cpp/NVITest.h

gen-cpp/nvi_types.cpp gen-cpp/NVITest.cpp $(GENERATED_HEADERS) &: $(SIDL)
	$(THRIFT) --gen cpp $<

nvi_server: $(NVISVRSRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(NVISVRSRC) $(LIBS) $(LDLIBS)

vi_server: $(VISVRSRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(VISVRSRC) $(LIBS) $(LDLIBS)

client: $(CLISRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(CLISRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) -r gen-cpp
	$(RM) $(TARGET)

.PHONY: all clean
