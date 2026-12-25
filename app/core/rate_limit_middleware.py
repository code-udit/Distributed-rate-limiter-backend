from fastapi.responses import JSONResponse
from starlette.concurrency import run_in_threadpool
from starlette.middleware.base import BaseHTTPMiddleware

from app.services.rate_limiter_service import RateLimiterService


class RateLimitMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request, call_next):

        # /limit routes apply their own per-API-key limit
        if request.url.path.startswith("/limit/"):
            return await call_next(request)

        result = await run_in_threadpool(
            RateLimiterService.check,
            "fixed_window",
            f"ip:{request.client.host}"
        )

        if not result["allowed"]:
            return JSONResponse(
                status_code=429,
                content={"detail": "Rate limit exceeded"}
            )

        return await call_next(request)
