// ZLib serialization compression

#include "gen-cpp/radio_observation_types.h"
#include <thrift/transport/TSimpleFileTransport.h>
#include <thrift/transport/TZlibTransport.h>
#include <thrift/protocol/TBinaryProtocol.h>
#include <memory>
#include <fstream>
#include <iostream>

using namespace apache::thrift::transport;
using namespace apache::thrift::protocol;
using namespace radio_observation;
using std::make_shared;
using std::shared_ptr;

void DumpRadioObservation(const RadioObservation & ro) {
    auto it0 = _RadioObservationSystem_VALUES_TO_NAMES.find(ro.system);
    auto psystem = (std::end(_RadioObservationSystem_VALUES_TO_NAMES) == it0) ? "" : it0->second;
    std::cout << "\nRadio Observation"
              << "\n-------------------------"
              << "\nTelescope Count: " << ro.telescope_count 
              << "\nSystem         : " << psystem
              << "\nTime           : " << ro.time 
              << "\nPosition       : ";
    if (ro.pos.__isset.icrfpos) {
        std::cout << ro.pos.icrfpos.declination << " dec - " 
                  << ro.pos.icrfpos.right_ascension << " ra [";
        if (ro.pos.icrfpos.__isset.ecliptic_year)
            std::cout << ro.pos.icrfpos.ecliptic_year;
        std::cout << "]";
    }
    std::cout << "\nFrequency   Magnitude\n";
    for (auto it : ro.freq_amp) 
        std::cout << "  " << it.first << "  " << it.second << "\n";
    std::cout << "Size of bmp: " << ((ro.__isset.sky_bmp) ? ro.sky_bmp.length() : 0) << std::endl;
}

int main(int argc, char *argv[]) {
    if (argc != 2) {
        std::cout << "usage: " << argv[0] << " <filename>" << std::endl;
        return -1;
    }
    try {
        std::cout << "Reading from uncompressed file: " << argv[1] << std::endl;
        shared_ptr<TTransport> trans =
            make_shared<TSimpleFileTransport>(argv[1], true, false);
        auto proto = make_shared<TBinaryProtocol>(trans);
        trans->open();
        RadioObservation ro;
        ro.read(proto.get());
        trans->close();
        DumpRadioObservation(ro);

        std::string out_file(argv[1]); out_file += ".z";
        std::cout << "\nWriting to compressed file: " << out_file << std::endl;
        if (!std::ofstream(out_file, std::ios::binary)) {
            std::cerr << "Could not create " << out_file << std::endl;
            return 1;
        }
        trans = make_shared<TSimpleFileTransport>(out_file, false, true);
        trans = make_shared<TZlibTransport>(trans, 1024, 1024, 1024, 1024, 9);
        proto = make_shared<TBinaryProtocol>(trans);
        trans->open();
        ro.write(proto.get());
        trans->flush();
        trans->close();

        std::cout << "\nVerifying compressed file: " << out_file << std::endl;
        trans = make_shared<TSimpleFileTransport>(out_file, true, false);
        trans = make_shared<TZlibTransport>(trans);
        proto = make_shared<TBinaryProtocol>(trans);
        trans->open();
        RadioObservation ro_check;
        ro_check.read(proto.get());
        trans->close();
        DumpRadioObservation(ro_check);
    } catch (const std::exception& ex) {
        std::cerr << "Error: " << ex.what() << std::endl;
        return 1;
    }
}

