from django.http import HttpResponse
from django.http.response import HttpResponseBadRequest
import time


# def simple_middleware(get_response):
#     # One - time configuration and initlization
#
#
#     def middleware(request):
#
#         response = get_response(request)
#
#         return response
#
#
#     return middleware



# OR

class SimpleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.counter = 0

    def __call__(self, request):
        start = time.perf_counter()
        response: HttpResponse = self.get_response(request)

        response.headers["X-Request-ID"] = str(self.counter)
        end = time.perf_counter()

        print(f"Time taken for request {self.counter} is {end - start}")

        self.counter += 1

        return response


class MiddlewareB:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        if "X-Client" not in request.headers:
            resp = HttpResponseBadRequest()
            resp.content = f"THIS IS UNREAL. CODE: {resp.status_code}"

            return resp

        else:

            response = self.get_response(request)

            return response


