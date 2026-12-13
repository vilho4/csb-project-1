import logging

from django.contrib.auth.views import LoginView
from django.core.cache import cache
from django.http import HttpResponse

logger = logging.getLogger(__name__)

# FLAW 4: Identification and Authentication Failures
# Django's default LoginView does not limit failed login attempts.
# FIX: Limit login attempts using a temporary cache-based counter.

# FLAW 5: Security Logging and Monitoring Failures
# Failed authentication attempts are not explicitly logged.
# FIX: Log failed authentication attempts using Python's logging module.


class NotebookLoginView(LoginView):

    def get_cache_key(self):
        return f"login_attempts:{self.request.META.get('REMOTE_ADDR')}"

    def post(self, request, *args, **kwargs):
        # FIX 4: Limit failed login attempts.
        # if cache.get(self.get_cache_key(), 0) >= 5:
        #     return HttpResponse(
        #         "Too many login attempts. Try again later.",
        #         status=429
        #     )

        return super().post(request, *args, **kwargs)

    def form_invalid(self, form):
        # FIX 4: Record failed login attempts.
        key = self.get_cache_key()
        cache.add(key, 0, timeout=60)
        cache.incr(key)

        # FIX 5: Log failed login attempts.
        # logger.warning("Failed login attempt")

        return super().form_invalid(form)

    def form_valid(self, form):
        cache.delete(self.get_cache_key())
        return super().form_valid(form)
