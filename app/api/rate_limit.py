from fastapi import APIRouter

from app.schemas.rate_limit import RateLimitRequest
from app.services.fixed_window_service import FixedWindowService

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