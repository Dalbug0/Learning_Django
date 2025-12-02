import time
import logging
from django.utils.deprecation import MiddlewareMixin

sec_logger = logging.getLogger('security')

class RequestAuditMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.time()
        user_id = request.user.id if request.user.is_authenticated else 'anon'
        response = self.get_response(request)
        dur_ms = int((time.time() - start) * 1000)
        sec_logger.info(
            f'user={user_id} method={request.method} '
            f'path={request.path} status={response.status_code} dur={dur_ms}ms'
        )
        return response


class CurrencyMiddleware(MiddlewareMixin):
    def process_request(self, request):
        request.currency = request.COOKIES.get('currency', 'BYN')
