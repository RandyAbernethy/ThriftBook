# PHP examples

These examples use the shared [Hello IDL](../hello.thrift) and Binary
protocol over buffered TCP. A PHP web page sends the RPC to the Python
Hello server.

## Ubuntu 24.04 setup

Follow the [Python setup](../python/README.md) for the RPC server. For the
web process, install PHP and Composer.

```sh
sudo apt update
sudo apt install php-cli php-mbstring composer unzip
php --version
composer --version
```

Composer installs the PHP Thrift runtime after the PHP bindings are generated.

## Run it yourself

### Terminal 1 — Generate the bindings and start the Python RPC server

```sh
cd part3/script/python/simple
thrift --gen py hello.thrift
uv run hello_server.py 9095
```

### Terminal 2 — Generate the PHP client and serve the web form

```sh
cd part3/script/php
thrift --gen php ../hello.thrift
composer install
php -S 127.0.0.1:8090
```

Open [hello_client.php](http://127.0.0.1:8090/hello_client.php) and submit
`Ginger`. The response is `Hello Ginger`.
[hello_test.php](http://127.0.0.1:8090/hello_test.php) exercises the form
on its own. Use Ctrl+C in both terminals when you finish.

## Automated verification

From the repository root, run

```sh
make check-example EXAMPLE=php
```
