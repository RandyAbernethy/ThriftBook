TARGET = udt
IDL = simple_udt.thrift
SRC = simple_udt.cpp gen-cpp/simple_udt_types.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17
THRIFT ?= thrift

all: udt

GENERATED_HEADERS = gen-cpp/simple_udt_types.h

gen-cpp/simple_udt_types.cpp $(GENERATED_HEADERS) &: $(IDL)
	$(THRIFT) --gen cpp $<

udt: $(SRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) -r gen-cpp
	$(RM) $(TARGET)

.PHONY: all clean
