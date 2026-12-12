TARGET = client client_bad
IDL = hello_name.thrift
CLISRC = hello_client.cpp gen-cpp/HelloSvc.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17
THRIFT ?= thrift

all: $(TARGET)

GENERATED_HEADERS = gen-cpp/HelloSvc.h gen-cpp/hello_name_types.h

gen-cpp/HelloSvc.cpp $(GENERATED_HEADERS) &: $(IDL)
	$(THRIFT) --gen cpp $<

client: $(CLISRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(CLISRC) $(LIBS) $(LDLIBS)

client_bad: hello_client_bad.cpp gen-cpp/HelloSvc.cpp $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(filter %.cpp,$^) $(LIBS) $(LDLIBS)

clean:
	$(RM) -r gen-cpp
	$(RM) $(TARGET)

.PHONY: all clean
