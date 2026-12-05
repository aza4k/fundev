import base64
import hashlib

from django.conf import settings

INLINE_SCRIPT = "document.documentElement.classList.add('js');"
INLINE_SCRIPT_HASH = "sha256-" + base64.b64encode(hashlib.sha256(INLINE_SCRIPT.encode()).digest()).decode()

CONTENT_SECURITY_POLICY = '; '.join([
    "default-src 'self'",
    f"script-src 'self' '{INLINE_SCRIPT_HASH}'",
    "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com",
    "font-src 'self' https://fonts.gstatic.com",
    "img-src 'self' data: https:",
    "connect-src 'self'",
    "frame-src https://www.youtube.com https://www.youtube-nocookie.com",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "frame-ancestors 'none'",
])

PERMISSIONS_POLICY = 'camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()'

class SecurityHeadersMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.admin_prefix = '/' + settings.ADMIN_URL

    def __call__(self, request):
        response = self.get_response(request)
        response.setdefault('Permissions-Policy', PERMISSIONS_POLICY)
        if not request.path.startswith(self.admin_prefix):
            response.setdefault('Content-Security-Policy', CONTENT_SECURITY_POLICY)
        return response
