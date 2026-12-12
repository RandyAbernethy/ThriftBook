TARGET = bin_file_write bin_mem proto_write_times
BINSRC = bin_file_write.cpp
MEMSRC = bin_mem.cpp
PROTOSRC = proto_write_times.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17

all: bin_file_write bin_mem proto_write_times

bin_file_write: $(BINSRC)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(BINSRC) $(LIBS) $(LDLIBS)

bin_mem: $(MEMSRC)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(MEMSRC) $(LIBS) $(LDLIBS)

proto_write_times: $(PROTOSRC)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(PROTOSRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) $(TARGET)
	$(RM) data data.benchmark

.PHONY: all clean
