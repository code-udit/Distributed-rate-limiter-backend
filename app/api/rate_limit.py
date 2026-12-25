import time
from enum import Enum

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.api_key import ApiKey
from app.schemas.rate_limit import RateLimitRequest
from app.services.analytics_service import AnalyticsService
from app.services.rate_limiter_service import RateLimiterService


router = APIRouter(
    prefix="/limit",
    tags=["Rate Limiting"]
)


class Algorithm(str, Enum):
    fixed_window = "fixed_window"
    sliding_window = "sliding_window"
    token_bucket = "token_bucket"


@router.post("/{algorithm}")
def check_rate_limit(
    algorithm: Algorithm,
    payload: RateLimitRequest,
    db: Session = Depends(get_db)
):
    api_key = (
        db.query(ApiKey)
        .filter(
            ApiKey.key == payload.api_key,
            ApiKey.status == "active"
        )
        .first()
    )

    if not api_key:
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    start_time = time.time()

    result = RateLimiterService.check(
        algorithm.value,
        api_key.key
    )

    AnalyticsService.log_request(
        db=db,
        api_key_id=api_key.id,
        algorithm=algorithm.value,
        allowed=result["allowed"],
        latency=time.time() - start_time
    )

    return result
