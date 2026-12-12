TARGET = disk_ser_z
IDL = radio_observation.thrift
SRC = disk_ser_z.cpp gen-cpp/radio_observation_types.cpp

LIBS = -lthrift -lthriftz -lz
CXXFLAGS ?= -Wall -std=c++17
THRIFT ?= thrift

all: disk_ser_z

GENERATED_HEADERS = gen-cpp/radio_observation_types.h

gen-cpp/radio_observation_types.cpp $(GENERATED_HEADERS) &: $(IDL)
	$(THRIFT) --gen cpp $<

disk_ser_z: $(SRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) -r gen-cpp
	$(RM) $(TARGET)

.PHONY: all clean
