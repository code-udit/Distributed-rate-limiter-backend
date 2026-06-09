from app.services.limiters.base import BaseLimiter
from app.services.token_bucket_service import TokenBucketService


class TokenBucketLimiter(BaseLimiter):

    def check(self, api_key: str):
        return TokenBucketService.check(api_key)