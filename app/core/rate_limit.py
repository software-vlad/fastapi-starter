"""Dependency-free fixed-window rate limiting (per client IP).

In-memory only: suitable for single-process deployments. For multi-instance
or production use a shared store (Redis) e.g. via ``limits``/``slowapi``.
"""

import time
from collections import defaultdict, deque

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp, Scope, Receive, Send
from starlette.responses import JSONResponse


class RateLimitMiddleware(BaseHTTPMiddleware):
    """Allow up to ``requests`` per ``window_seconds`` per client IP."""

    def __init__(self, app: ASGIApp, requests: int = 100, window_seconds: int = 60) -> None:
        super().__init__(app)
        self.requests = requests
        self.window_seconds = window_seconds
        self._hits: dict[str, deque[float]] = defaultdict(deque)

    def _client_key(self, request: Request) -> str:
        # Respect X-Forwarded-For only behind a trusted proxy; here we use the
        # direct peer address to avoid spoofing.
        return request.client.host if request.client else "unknown"

    async def dispatch(self, request: Request, call_next):
        # Let health checks through unthrottled.
        if request.url.path in {"/health", "/docs", "/openapi.json"}:
            return await call_next(request)

        key = self._client_key(request)
        now = time.monotonic()
        window = self._hits[key]
        while window and now - window[0] > self.window_seconds:
            window.popleft()

        if len(window) >= self.requests:
            return JSONResponse(
                status_code=429,
                content={"detail": "Rate limit exceeded. Try again later."},
                headers={"Retry-After": str(self.window_seconds)},
            )

        window.append(now)
        response = await call_next(request)
        response.headers["X-RateLimit-Limit"] = str(self.requests)
        response.headers["X-RateLimit-Remaining"] = str(max(self.requests - len(window), 0))
        return response