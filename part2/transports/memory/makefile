TARGET = mem_trans
SRC = mem_trans.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17

all: mem_trans

mem_trans: $(SRC)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) $(TARGET)

.PHONY: all clean
