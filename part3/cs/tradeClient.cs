using System;
using System.Threading;
using System.Threading.Tasks;
using PNWF;
using Thrift;
using Thrift.Protocol;
using Thrift.Transport.Client;

internal static class TradeClient
{
    public static async Task RunAsync(int calls, CancellationToken cancellationToken)
    {
        using var transport = new TNamedPipeTransport(
            Environment.GetEnvironmentVariable("THRIFT_PIPE") ?? "TradeStream", new TConfiguration());
        await transport.OpenAsync(cancellationToken);
        using var protocol = new TCompactProtocol(transport);
        var client = new TradeStream.Client(protocol);

        for (int i = 0; i < calls; i++)
        {
            foreach (var trade in await client.GetNextTrade("", cancellationToken))
            {
                var time = trade.Date_time;
                Console.WriteLine(
                    $"{time.Hour:D2}:{time.Minute:D2}:{time.Second:D2} {trade.Fish}-{trade.Market} {trade.Price}");
            }
        }
    }
}
