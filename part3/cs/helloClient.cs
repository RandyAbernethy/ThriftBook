using System;
using System.Net;
using System.Threading;
using System.Threading.Tasks;
using Thrift;
using Thrift.Protocol;
using Thrift.Transport.Client;
using Thrift.Transport;

internal static class HelloClient
{
    public static async Task RunAsync(CancellationToken cancellationToken)
    {
        using var transport = new TBufferedTransport(
            new TSocketTransport(IPAddress.Loopback, 8585, new TConfiguration()));
        await transport.OpenAsync(cancellationToken);
        using var protocol = new TBinaryProtocol(transport);
        var client = new helloSvc.Client(protocol);
        string message = await client.getMessage("Ginger", cancellationToken);
        Console.WriteLine("Received from server: " + message);
    }
}
