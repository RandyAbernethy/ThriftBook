TARGET = server client
SVRSRC = server_frame.cpp
CLISRC = client_frame.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17

all: server client

server: $(SVRSRC)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SVRSRC) $(LIBS) $(LDLIBS)

client: $(CLISRC)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(CLISRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) $(TARGET)

.PHONY: all clean
