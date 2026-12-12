TARGET = server_trans
SRC = server_trans.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17

all: server_trans

server_trans: $(SRC)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) $(TARGET)

.PHONY: all clean
