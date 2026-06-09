from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.api_key import router as api_key_router
from app.api.redis_test import router as redis_router
from app.api.rate_limit import router as rate_limit_router
from app.api.analytics import router as analytics_router
from app.core.rate_limit_middleware import (
    RateLimitMiddleware
)

app = FastAPI(
    title="Distributed Rate Limiter"
)

app.add_middleware(
    RateLimitMiddleware
)

app.include_router(auth_router)
app.include_router(api_key_router)
app.include_router(redis_router)
app.include_router(rate_limit_router)
app.include_router(
    analytics_router
)


@app.get("/")
def health_check():
    return {
        "message": "Distributed Rate Limiter Running"
    }