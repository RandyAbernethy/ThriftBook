using System;
using System.Threading;
using System.Threading.Tasks;

internal static class Program
{
    private static async Task<int> Main(string[] args)
    {
        using var stop = new CancellationTokenSource();
        Console.CancelKeyPress += (_, e) =>
        {
            e.Cancel = true;
            stop.Cancel();
        };

        switch (args)
        {
            case ["hello-server"]:
                await HelloServer.RunAsync(stop.Token);
                break;
            case ["hello-client"]:
                await HelloClient.RunAsync(stop.Token);
                break;
            case ["trade-server"]:
                await TradeServer.RunAsync(stop.Token);
                break;
            case ["trade-client"]:
                await TradeClient.RunAsync(100, stop.Token);
                break;
            case ["trade-client", var count] when int.TryParse(count, out var calls) && calls > 0:
                await TradeClient.RunAsync(calls, stop.Token);
                break;
            default:
                Console.Error.WriteLine("Usage: hello-server | hello-client | trade-server | trade-client [count]");
                return 2;
        }

        return 0;
    }
}
