package main

import (
	"context"
	"log"
	"net/http"
	"os"

	"github.com/RandyAbernethy/ThriftBook/part3/go/http/gen-go/hello"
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
	processor := hello.NewHelloProcessor(helloHandler{})
	protocol := thrift.NewTBinaryProtocolFactoryConf(nil)
	mux := http.NewServeMux()
	mux.HandleFunc("POST /{$}", thrift.NewThriftHandlerFunc(processor, protocol, protocol))

	log.Println("Serving Hello over HTTP on", address)
	log.Fatal(http.ListenAndServe(address, mux))
}
