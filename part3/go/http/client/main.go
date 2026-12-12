package main

import (
	"context"
	"fmt"
	"log"
	"os"

	"github.com/RandyAbernethy/ThriftBook/part3/go/http/gen-go/hello"
	"github.com/apache/thrift/lib/go/thrift"
)

func run() error {
	port := os.Getenv("THRIFT_PORT")
	if port == "" {
		port = "9090"
	}
	transport, err := thrift.NewTHttpClient("http://127.0.0.1:" + port + "/")
	if err != nil {
		return err
	}
	defer transport.Close()

	protocol := thrift.NewTBinaryProtocolFactoryConf(nil)
	client := hello.NewHelloClientFactory(transport, protocol)
	message, err := client.GetMessage(context.Background(), "world!")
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
