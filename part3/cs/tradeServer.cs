using System;
using System.Collections.Concurrent;
using System.Collections.Generic;
using System.Threading;
using System.Threading.Channels;
using System.Threading.Tasks;
using PNWF;
using Thrift;
using Thrift.Processor;
using Thrift.Protocol;
using Thrift.Server;
using Thrift.Transport;
using Thrift.Transport.Server;

internal static class TradeServer
{
    private sealed class TradeFeed : ITProcessorFactory, ITServerEventHandler
    {
        private readonly ConcurrentDictionary<TTransport, Channel<List<Trade>>> subscribers = new();
        private long nextTradeId;

        // Each connection gets its own processor and queue. It can wait for a
        // trade asynchronously even if a later request resumes on another thread.
        public ITAsyncProcessor GetAsyncProcessor(TTransport transport, TServer server)
        {
            var channel = Channel.CreateBounded<List<Trade>>(new BoundedChannelOptions(8)
            {
                SingleReader = true,
                SingleWriter = true,
                FullMode = BoundedChannelFullMode.DropOldest
            });
            subscribers[transport] = channel;
            return new TradeStream.AsyncProcessor(new TradeStreamHandler(channel.Reader));
        }

        public Task PreServeAsync(CancellationToken cancellationToken)
        {
            Console.WriteLine("Server ready to receive connections");
            return Task.CompletedTask;
        }

        public Task<object> CreateContextAsync(
            TProtocol input, TProtocol output, CancellationToken cancellationToken)
        {
            Console.WriteLine("Client connected");
            return Task.FromResult<object>(input.Transport);
        }

        public Task DeleteContextAsync(
            object context, TProtocol input, TProtocol output, CancellationToken cancellationToken)
        {
            if ((context as TTransport ?? input?.Transport) is { } transport &&
                subscribers.TryRemove(transport, out var channel))
            {
                channel.Writer.TryComplete();
                Console.WriteLine("Client disconnected");
            }

            return Task.CompletedTask;
        }

        public Task ProcessContextAsync(
            object context, TTransport transport, CancellationToken cancellationToken)
        {
            Console.WriteLine("Waiting for next client trade request");
            return Task.CompletedTask;
        }

        public async Task PublishAsync(CancellationToken cancellationToken)
        {
            int[] delays = { 3000, 4000, 5000, 7000 };
            int index = 0;
            while (true)
            {
                await Task.Delay(delays[index++ % delays.Length], cancellationToken);
                var now = DateTime.Now;
                var timestamp = new TimeStamp
                {
                    Year = (short)now.Year, Month = (short)now.Month, Day = (short)now.Day,
                    Hour = (short)now.Hour, Minute = (short)now.Minute, Second = (short)now.Second,
                    Micros = now.Millisecond * 1000
                };
                var trades = new List<Trade>
                {
                    new Trade
                    {
                        Id = ++nextTradeId, Fish = "Halibut", Price = 45.75,
                        Amount = new FishSizeUnit { Kilograms = 50 },
                        Market = Market.SanFrancisco, Date_time = timestamp
                    }
                };
                if (nextTradeId % 3 == 0)
                {
                    trades.Add(new Trade
                    {
                        Id = ++nextTradeId, Fish = "Salmon", Price = 65.42,
                        Amount = new FishSizeUnit { Pounds = 31 },
                        Market = Market.Anchorage, Date_time = timestamp
                    });
                }

                foreach (var channel in subscribers.Values)
                    channel.Writer.TryWrite(trades);
            }
        }
    }

    private sealed class TradeStreamHandler(ChannelReader<List<Trade>> trades) : TradeStream.IAsync
    {
        public async Task<List<Trade>> GetNextTrade(string fishFilter, CancellationToken cancellationToken)
        {
            var batch = await trades.ReadAsync(cancellationToken);
            return string.IsNullOrEmpty(fishFilter) ? batch : batch.FindAll(trade => trade.Fish == fishFilter);
        }
    }

    public static async Task RunAsync(CancellationToken cancellationToken)
    {
        using var stop = CancellationTokenSource.CreateLinkedTokenSource(cancellationToken);
        var feed = new TradeFeed();
        var transport = new TNamedPipeServerTransport(
            Environment.GetEnvironmentVariable("THRIFT_PIPE") ?? "TradeStream",
            new TConfiguration(), NamedPipeServerFlags.OnlyLocalClients, 4);
        var server = new TThreadPoolAsyncServer(
            feed, transport, new TTransportFactory(), new TCompactProtocol.Factory());
        server.SetEventHandler(feed);

        var publishing = feed.PublishAsync(stop.Token);
        try
        {
            await server.ServeAsync(stop.Token);
        }
        finally
        {
            stop.Cancel();
            try { await publishing; }
            catch (OperationCanceledException) when (stop.IsCancellationRequested) { }
        }
    }
}
