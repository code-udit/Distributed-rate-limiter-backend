from fastapi import APIRouter

from app.schemas.rate_limit import RateLimitRequest
from app.services.fixed_window_service import FixedWindowService
from app.services.sliding_window_service import SlidingWindowService
from app.services.token_bucket_service import TokenBucketService
from app.services.rate_limiter_factory import RateLimiterFactory

router = APIRouter(
    prefix="/limit",
    tags=["Rate Limiting"]
)


@router.post("/check")
def check_rate_limit(
    payload: RateLimitRequest
):
    return FixedWindowService.check(
        payload.api_key
    )

@router.post("/sliding-window")
def check_sliding_window(
    payload: RateLimitRequest
):
    return SlidingWindowService.check(
        payload.api_key
    )

@router.post("/token-bucket")
def check_token_bucket(
    payload: RateLimitRequest
):
    return TokenBucketService.check(
        payload.api_key
    )

@router.post("/factory/{algorithm}")
def check_with_factory(
    algorithm: str,
    payload: RateLimitRequest
):
    limiter = RateLimiterFactory.get_limiter(
        algorithm
    )

    return limiter.check(
        payload.api_key
    )