# DAY 2: Middleware
---
- Any Middleware Factory[^1] must take a get_response callable. This callable takes a request and gives a response

- Middleware is called in layers. WHen get_response is invoked you go DOWN The layer. When return is invoked you go up the layers.

- If before calling get_response an exception is returned, it **short circuits** and causes to go back up the layers

- So to work with request do everything BEFORE get_response, and to work with response, do everything after calling get_response.
---


## Task 
> Build: Two middlewares. A adds an X-Request-ID header to every response 
>
> and prints how long the request took. B returns HTTP 400 if an X-Client 
>
> header is missing. 
>
> Add both to MIDDLEWARE, test with curl, then swap their order.


## Results
1. Calling A then B:
```sh
django-labs/middleware on  main [?] via 🐍 v3.14.4 (.venv)
❯ curl -i -H "X-Client: Exists" "http://127.0.0.1:8000/check/"
HTTP/1.1 200 OK
Date: Tue, 08 Dec 2026 13:00:52 GMT
Server: WSGIServer/0.2 CPython/3.14.4
Content-Type: application/json
X-Frame-Options: DENY
Content-Length: 33
X-Content-Type-Options: nosniff
Referrer-Policy: same-origin
Cross-Origin-Opener-Policy: same-origin
X-Request-ID: 0

{"status": "ok", "method": "GET"}

...
Time taken for request 0 is 0.002378486999987217
[08/Dec/2026 13:00:52] "GET /check/ HTTP/1.1" 200 33
```


```sh
django-labs/middleware on  main [?] via 🐍 v3.14.4 (.venv)
❯ curl -i "http://127.0.0.1:8000/check/"
HTTP/1.1 400 Bad Request
Date: Tue, 08 Dec 2026 13:01:38 GMT
Server: WSGIServer/0.2 CPython/3.14.4
Content-Type: text/html; charset=utf-8
X-Request-ID: 1
Connection: close

THIS IS UNREAL. CODE: 400


Time taken for request 1 is 0.00018471699968358735
Bad Request: /check/
[08/Dec/2026 13:01:38] "GET /check/ HTTP/1.1" 400 25
```

2. Calling B then A:
```sh
django-labs/middleware on  main [?] via 🐍 v3.14.4 (.venv)
❯ curl -i -H "X-Client: Exists" "http://127.0.0.1:8000/check/"
HTTP/1.1 200 OK
Date: Tue, 08 Dec 2026 12:56:49 GMT
Server: WSGIServer/0.2 CPython/3.14.4
Content-Type: application/json
X-Frame-Options: DENY
Content-Length: 33
X-Content-Type-Options: nosniff
Referrer-Policy: same-origin
Cross-Origin-Opener-Policy: same-origin
X-Request-ID: 2

{"status": "ok", "method": "GET"}

...
Time taken for request 3 is 0.0003761179996217834
[08/Dec/2026 12:58:20] "GET /check/ HTTP/1.1" 200 33

``` 


```sh
django-labs/middleware on  main [?] via 🐍 v3.14.4 (.venv)
❯ curl -i "http://127.0.0.1:8000/check/"
HTTP/1.1 400 Bad Request
Date: Tue, 08 Dec 2026 12:58:50 GMT
Server: WSGIServer/0.2 CPython/3.14.4
Content-Type: text/html; charset=utf-8
Connection: close

THIS IS UNREAL. CODE: 400

Bad Request: /check/
[08/Dec/2026 12:58:50] "GET /check/ HTTP/1.1" 400 25

```



[^1]: Factory is any callable whose main job is to create and return objects
