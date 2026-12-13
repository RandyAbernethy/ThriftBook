package main

import (
	"context"
	"fmt"
	"log"
	"net"
	"os"
	"time"

	"github.com/RandyAbernethy/ThriftBook/part4/THeader/go/gen-go/greeting"
	"github.com/apache/thrift/lib/go/thrift"
)

type handler struct{}

func (handler) Hello(ctx context.Context, name string) (string, error) {
	response, _ := thrift.GetResponseHelper(ctx)
	response.ClearHeaders()
	if requestID, ok := thrift.GetHeader(ctx, "request-id"); ok {
		response.SetHeader("request-id", requestID)
		fmt.Printf("Handled hello with request-id=%q\n", requestID)
	}
	return fmt.Sprintf("Hello, %s!", name), nil
}

func main() {
	port := os.Getenv("THRIFT_PORT")
	if port == "" {
		port = "9090"
	}
	address := net.JoinHostPort("127.0.0.1", port)
	config := &thrift.TConfiguration{
		MaxFrameSize:   64 * 1024,
		MaxMessageSize: 64 * 1024,
		SocketTimeout:  3 * time.Second,
	}
	socket, err := thrift.NewTServerSocketTimeout(address, config.SocketTimeout)
	if err != nil {
		log.Fatal(err)
	}
	server := thrift.NewTSimpleServer4(
		greeting.NewGreeterProcessor(handler{}), socket,
		thrift.NewTTransportFactory(), thrift.NewTHeaderProtocolFactoryConf(config),
	)
	fmt.Printf("Serving THeader on %s\n", address)
	if err := server.Serve(); err != nil {
		log.Fatal(err)
	}
}
