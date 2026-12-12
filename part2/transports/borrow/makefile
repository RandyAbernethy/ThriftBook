TARGET = borrow
SRC = borrow.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17

all: borrow

borrow: $(SRC)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) $(TARGET)

.PHONY: all clean
