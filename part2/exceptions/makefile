TARGET = client server trans_excep
IDL = excep.thrift
SVRSRC = excep_server.cpp gen-cpp/TradeHistory.cpp gen-cpp/excep_types.cpp
CLISRC = excep_client.cpp gen-cpp/TradeHistory.cpp gen-cpp/excep_types.cpp
TESRC = trans_excep.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17
THRIFT ?= thrift

all: client server trans_excep

GENERATED_HEADERS = gen-cpp/TradeHistory.h gen-cpp/excep_types.h

gen-cpp/TradeHistory.cpp gen-cpp/excep_types.cpp $(GENERATED_HEADERS) &: $(IDL)
	$(THRIFT) --gen cpp $<

server: $(SVRSRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SVRSRC) $(LIBS) $(LDLIBS)

client: $(CLISRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(CLISRC) $(LIBS) $(LDLIBS)

trans_excep: $(TESRC)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(TESRC) $(LIBS) $(LDLIBS)

trans_excep_c: trans_excep.c
	$(CC) $(CPPFLAGS) $(CFLAGS) $(LDFLAGS) -o $@ $< $$(pkg-config --cflags --libs gobject-2.0) -lthrift_c_glib $(LDLIBS)

clean:
	$(RM) -r gen-cpp
	$(RM) $(TARGET) trans_excep_c
	$(RM) data

.PHONY: all clean
