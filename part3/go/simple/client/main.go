package main

import (
	"context"
	"fmt"
	"log"
	"os"

	"github.com/RandyAbernethy/ThriftBook/part3/go/simple/gen-go/hello"
	"github.com/apache/thrift/lib/go/thrift"
)

func run() error {
	port := os.Getenv("THRIFT_PORT")
	if port == "" {
		port = "9090"
	}
	socket := thrift.NewTSocketConf("127.0.0.1:"+port, nil)
	transport := thrift.NewTBufferedTransport(socket, 8192)
	if err := transport.Open(); err != nil {
		return err
	}
	defer transport.Close()

	protocol := thrift.NewTBinaryProtocolFactoryConf(nil)
	client := hello.NewHelloClientFactory(transport, protocol)
	message, err := client.GetMessage(context.Background(), "world")
	if err != nil {
		return err
	}
	fmt.Println(message)
	return nil
}

func main() {
	if err := run(); err != nil {
		log.Fatal(err)
	}
}
