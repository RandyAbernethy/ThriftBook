package main

import (
	"context"
	"fmt"
	"log"
	"os"
	"strings"
	"time"

	"github.com/RandyAbernethy/ThriftBook/part4/TConfiguration/go/gen-go/limits"
	"github.com/apache/thrift/lib/go/thrift"
)

func countValues(address string, sample *limits.Sample) (int32, error) {
	config := &thrift.TConfiguration{
		ConnectTimeout: 3 * time.Second,
		SocketTimeout:  3 * time.Second,
	}
	transport := thrift.NewTFramedTransportConf(thrift.NewTSocketConf(address, config), config)
	if err := transport.Open(); err != nil {
		return 0, err
	}
	defer transport.Close()
	client := limits.NewDecoderClientFactory(transport, thrift.NewTBinaryProtocolFactoryConf(config))
	return client.CountValues(context.Background(), sample)
}

func main() {
	if len(os.Args) != 2 {
		log.Fatal("usage: client normal|message|container")
	}
	sample := &limits.Sample{Note: "ok", Values: []int32{10, 20}}
	switch os.Args[1] {
	case "normal":
	case "message":
		sample.Note = strings.Repeat("a", 224)
	case "container":
		sample.Values = []int32{10, 20, 30, 40, 50}
	default:
		log.Fatal("usage: client normal|message|container")
	}
	port := os.Getenv("THRIFT_PORT")
	if port == "" {
		port = "9090"
	}
	count, err := countValues("127.0.0.1:"+port, sample)
	if err != nil {
		log.Fatalf("RPC failed: %v", err)
	}
	fmt.Printf("Accepted: %d\n", count)
}
