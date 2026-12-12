// Promise-based client for the Hello service.
const thrift = require('thrift');
const helloSvc = require('./gen-nodejs/helloSvc.js');

const connection = thrift.createConnection('localhost', Number(process.env.THRIFT_PORT ?? 8585), {
  transport: thrift.TBufferedTransport,
  protocol: thrift.TBinaryProtocol
});

connection.on('error', error => {
  console.error(error);
  process.exitCode = 1;
});

connection.once('connect', async () => {
  const client = thrift.createClient(helloSvc, connection);
  try {
    const result = await client.getMessage('Thurston Howell');
    console.log('Msg from server: ' + result);

    const requests = Array.from({ length: 5 }, (_, i) => client.getMessage(String(i)));
    console.log('Result after all promises complete: ' + await Promise.all(requests));
  } catch (error) {
    console.error('Error from server:', error);
    process.exitCode = 1;
  } finally {
    connection.end();
  }
});
