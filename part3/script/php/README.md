# PHP examples

These chapter 14 examples use PHP 8.1 or later and Composer. From this directory,
generate the service and install its dependencies.

```sh
thrift --gen php ../hello.thrift
composer install
php -S 127.0.0.1:8090
```

Start the Python chapter 14 Hello server on port 9095, then open
[hello_client.php](http://127.0.0.1:8090/hello_client.php) and submit a name.
[hello_test.php](http://127.0.0.1:8090/hello_test.php) exercises the form on its own.
