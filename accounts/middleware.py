from django.http import HttpResponseForbidden
import time

class RequestLoggingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        print(
            f"Incoming Request: {request.method} {request.path}"
        )

        if request.path == "/middleware-test/":
            return HttpResponseForbidden(
                "Access blocked by custom middleware!"
            )

        start_time = time.perf_counter()

        response = self.get_response(request)

        end_time = time.perf_counter()

        duration = end_time - start_time

        print(f"Request took: {duration:.4f} seconds")

        response["X-Request-Duration"] = str(duration)

        print(
            f"Response Status: {response.status_code}"
        )

        response["X-LearnHub"] = "Custom Middlware Active"

        return response
