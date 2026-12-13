package main

import (
	"context"
	"fmt"
	"log"
	"os"
	"time"

	"github.com/RandyAbernethy/ThriftBook/part4/TConfiguration/go/gen-go/limits"
	"github.com/apache/thrift/lib/go/thrift"
)

type handler struct{}

func (handler) CountValues(_ context.Context, sample *limits.Sample) (int32, error) {
	count := len(sample.Values)
	fmt.Printf("Handled %d values\n", count)
	return int32(count), nil
}

func main() {
	port := os.Getenv("THRIFT_PORT")
	if port == "" {
		port = "9090"
	}
	address := "127.0.0.1:" + port
	config := &thrift.TConfiguration{
		MaxMessageSize:   256,
		MaxFrameSize:     300,
		MaxContainerSize: 4,
		SocketTimeout:    3 * time.Second,
	}
	socket, err := thrift.NewTServerSocketTimeout(address, config.SocketTimeout)
	if err != nil {
		log.Fatal(err)
	}
	server := thrift.NewTSimpleServer4(
		limits.NewDecoderProcessor(handler{}), socket,
		thrift.NewTFramedTransportFactoryConf(thrift.NewTTransportFactory(), config),
		thrift.NewTBinaryProtocolFactoryConf(config),
	)
	fmt.Printf("Serving on %s\n", address)
	if err := server.Serve(); err != nil {
		log.Fatal(err)
	}
}
