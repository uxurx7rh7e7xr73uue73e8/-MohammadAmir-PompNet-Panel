"""
POMP NET Security Shield
Conservative protection layer: no hidden code, no permanent IP bans,
and no changes to user/subscription state.
"""
import logging
import os
import time
from collections import defaultdict, deque
from threading import Lock

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.responses import JSONResponse

logger = logging.getLogger("pompnet-security")


def get_allowed_hosts():
    raw = os.getenv("POMPNET_ALLOWED_HOSTS", "").strip()
    if not raw:
        return []
    return [item.strip() for item in raw.split(",") if item.strip()]


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response = await call_next(request)
        headers = {
            "X-Content-Type-Options": "nosniff",
            "X-Frame-Options": "DENY",
            "Referrer-Policy": "strict-origin-when-cross-origin",
            "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
            "Cross-Origin-Resource-Policy": "same-site",
            "X-Permitted-Cross-Domain-Policies": "none",
            "X-DNS-Prefetch-Control": "off",
        }
        for name, value in headers.items():
            response.headers.setdefault(name, value)

        if request.url.path in ("/login", "/api/login"):
            response.headers["Cache-Control"] = "no-store, max-age=0"
            response.headers["Pragma"] = "no-cache"

        if os.getenv("POMPNET_HSTS", "0").strip() == "1":
            response.headers.setdefault(
                "Strict-Transport-Security",
                "max-age=31536000; includeSubDomains",
            )
        return response


class SlidingRateLimiter:
    def __init__(self, limit=60, window=60, max_keys=10000):
        self.limit = max(1, int(limit))
        self.window = max(1, int(window))
        self.max_keys = max(100, int(max_keys))
        self.items = defaultdict(deque)
        self.lock = Lock()

    def allow(self, key):
        now = time.monotonic()
        with self.lock:
            bucket = self.items[key]
            cutoff = now - self.window
            while bucket and bucket[0] <= cutoff:
                bucket.popleft()

            if len(bucket) >= self.limit:
                return False

            bucket.append(now)

            # Bound memory even if an attacker rotates source addresses.
            if len(self.items) > self.max_keys:
                stale = [
                    k for k, values in self.items.items()
                    if not values or values[-1] <= cutoff
                ]
                for stale_key in stale[:max(1, len(stale) // 2)]:
                    self.items.pop(stale_key, None)

                while len(self.items) > self.max_keys:
                    oldest_key = next(iter(self.items))
                    self.items.pop(oldest_key, None)
            return True


class LoginRateLimitMiddleware(BaseHTTPMiddleware):
    """
    Soft request throttle for login endpoints only.
    Does not ban IPs and does not throttle subscriptions, APIs or WebSockets.
    The existing password-failure protection in the panel remains in place.
    """
    def __init__(self, app):
        super().__init__(app)
        self.limiter = SlidingRateLimiter(
            limit=int(os.getenv("POMPNET_LOGIN_REQUEST_LIMIT", "30")),
            window=int(os.getenv("POMPNET_LOGIN_REQUEST_WINDOW", "60")),
            max_keys=20000,
        )

    async def dispatch(self, request, call_next):
        if request.method == "POST" and request.url.path in ("/login", "/api/login"):
            # Uvicorn's proxy middleware supplies the client address when
            # running behind the configured Railway reverse proxy.
            client = request.client.host if request.client else "unknown"
            if not self.limiter.allow(client):
                logger.warning("Temporary login request throttle triggered")
                return JSONResponse(
                    {"detail": "تعداد درخواست ورود زیاد است؛ یک دقیقه دیگر دوباره تلاش کنید."},
                    status_code=429,
                    headers={"Retry-After": "60", "Cache-Control": "no-store"},
                )

            raw_length = request.headers.get("content-length", "")
            try:
                if raw_length and int(raw_length) > 32768:
                    return JSONResponse(
                        {"detail": "درخواست ورود بیش از اندازه بزرگ است."},
                        status_code=413,
                        headers={"Cache-Control": "no-store"},
                    )
            except ValueError:
                return JSONResponse(
                    {"detail": "طول درخواست نامعتبر است."},
                    status_code=400,
                    headers={"Cache-Control": "no-store"},
                )

        return await call_next(request)


def install_security(app):
    allowed_hosts = get_allowed_hosts()
    if allowed_hosts:
        app.add_middleware(TrustedHostMiddleware, allowed_hosts=allowed_hosts)

    # Add in reverse order: the last added middleware is outermost.
    app.add_middleware(LoginRateLimitMiddleware)
    app.add_middleware(SecurityHeadersMiddleware)
    logger.info("POMP NET Security Shield installed")
    return app
