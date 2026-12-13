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

func greet(address string) error {
	config := &thrift.TConfiguration{
		ConnectTimeout: 3 * time.Second,
		SocketTimeout:  3 * time.Second,
	}
	socket := thrift.NewTSocketConf(address, config)
	if err := socket.Open(); err != nil {
		return err
	}
	defer socket.Close()

	client := greeting.NewGreeterClientFactory(socket, thrift.NewTHeaderProtocolFactoryConf(config))
	const requestID = "go-001"
	ctx := thrift.SetHeader(context.Background(), "request-id", requestID)
	ctx = thrift.SetWriteHeaderList(ctx, []string{"request-id"})
	reply, err := client.Hello(ctx, "Thrift")
	if err != nil {
		return err
	}
	replyID := client.LastResponseMeta_().Headers["request-id"]
	if replyID != requestID {
		return fmt.Errorf("expected response request-id %q, got %q", requestID, replyID)
	}
	fmt.Printf("%s\nrequest-id: %s\n", reply, replyID)
	return nil
}

func main() {
	port := os.Getenv("THRIFT_PORT")
	if port == "" {
		port = "9090"
	}
	if err := greet(net.JoinHostPort("127.0.0.1", port)); err != nil {
		log.Fatal(err)
	}
}
