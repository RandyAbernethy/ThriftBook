TARGET = file_trans
SRC = file_trans.cpp

LIBS = -lthrift
CXXFLAGS ?= -Wall -std=c++17

all: file_trans

file_trans: $(SRC)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o $@ $(SRC) $(LIBS) $(LDLIBS)

clean:
	$(RM) $(TARGET)
	$(RM) data

.PHONY: all clean
