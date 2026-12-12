TARGET = sock_trans
SRC = sock_trans.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17

all: sock_trans

sock_trans: $(SRC)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) $(TARGET)

.PHONY: all clean
