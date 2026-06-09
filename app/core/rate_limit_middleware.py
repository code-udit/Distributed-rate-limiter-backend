from starlette.middleware.base import BaseHTTPMiddleware
from fastapi.responses import JSONResponse

from app.services.fixed_window_service import FixedWindowService


class RateLimitMiddleware(
    BaseHTTPMiddleware
):

    async def dispatch(
        self,
        request,
        call_next
    ):

        client_ip = (
            request.client.host
        )

        result = (
            FixedWindowService.check(
                client_ip
            )
        )

        if not result["allowed"]:

            return JSONResponse(
                status_code=429,
                content={
                    "detail":
                    "Rate limit exceeded"
                }
            )

        return await call_next(
            request
        )