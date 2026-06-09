from app.services.limiters.fixed_window_limiter import FixedWindowLimiter
from app.services.limiters.sliding_window_limiter import SlidingWindowLimiter
from app.services.limiters.token_bucket_limiter import TokenBucketLimiter


class RateLimiterFactory:

    @staticmethod
    def get_limiter(algorithm: str):

        limiters = {
            "fixed_window": FixedWindowLimiter(),
            "sliding_window": SlidingWindowLimiter(),
            "token_bucket": TokenBucketLimiter()
        }

        limiter = limiters.get(algorithm)

        if not limiter:
            raise ValueError("Invalid algorithm")

        return limiter