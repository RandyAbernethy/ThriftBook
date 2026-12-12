using System;
using System.Net;
using System.Net.Sockets;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.Extensions.Logging.Abstractions;
using Thrift;
using Thrift.Protocol;
using Thrift.Server;
using Thrift.Transport.Server;

internal static class HelloServer
{
    private class Handler : helloSvc.IAsync
    {
        public Task<string> getMessage(string name, CancellationToken cancellationToken)
        {
            Console.WriteLine("Received from client: " + name);
            return Task.FromResult("Hello " + name);
        }
    }

    public static async Task RunAsync(CancellationToken cancellationToken)
    {
        int port = int.Parse(Environment.GetEnvironmentVariable("THRIFT_PORT") ?? "8585");
        var transport = new TServerSocketTransport(
            new TcpListener(IPAddress.Loopback, port), new TConfiguration());
        var processor = new helloSvc.AsyncProcessor(new Handler());
        var protocolFactory = new TBinaryProtocol.Factory();
        var server = new TSimpleAsyncServer(
            processor, transport, protocolFactory, protocolFactory, NullLoggerFactory.Instance);
        Console.WriteLine("Server running on port " + port);
        await server.ServeAsync(cancellationToken);
    }
}
