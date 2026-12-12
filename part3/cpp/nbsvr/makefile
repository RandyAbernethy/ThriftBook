TARGET = server client
IDL = trade_report.thrift
SVRSRC = nb_server.cpp gen-cpp/TradeHistory.cpp gen-cpp/trade_report_types.cpp
CLISRC = nb_client.cpp gen-cpp/TradeHistory.cpp gen-cpp/trade_report_types.cpp

LIBS = -lthrift -lthriftnb -levent -pthread
CXXFLAGS ?= -Wall -std=c++17
THRIFT ?= thrift

all: server client

GENERATED_HEADERS = gen-cpp/TradeHistory.h gen-cpp/trade_report_types.h

gen-cpp/TradeHistory.cpp gen-cpp/trade_report_types.cpp $(GENERATED_HEADERS) &: $(IDL)
	$(THRIFT) --gen cpp $<

server: $(SVRSRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SVRSRC) $(LIBS) $(LDLIBS)

client: $(CLISRC) $(GENERATED_HEADERS)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(CLISRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) -r gen-cpp
	$(RM) $(TARGET)

.PHONY: all clean
