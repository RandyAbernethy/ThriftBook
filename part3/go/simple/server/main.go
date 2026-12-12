package main

import (
	"context"
	"log"
	"os"

	"github.com/RandyAbernethy/ThriftBook/part3/go/simple/gen-go/hello"
	"github.com/apache/thrift/lib/go/thrift"
)

type helloHandler struct{}

func (helloHandler) GetMessage(_ context.Context, name string) (string, error) {
	return "Hello " + name, nil
}

func main() {
	port := os.Getenv("THRIFT_PORT")
	if port == "" {
		port = "9090"
	}
	address := "127.0.0.1:" + port
	socket, err := thrift.NewTServerSocket(address)
	if err != nil {
		log.Fatal(err)
	}

	processor := hello.NewHelloProcessor(helloHandler{})
	transport := thrift.NewTBufferedTransportFactory(8192)
	protocol := thrift.NewTBinaryProtocolFactoryConf(nil)
	server := thrift.NewTSimpleServer4(processor, socket, transport, protocol)

	log.Println("Serving Hello on", address)
	if err := server.Serve(); err != nil {
		log.Fatal(err)
	}
}
