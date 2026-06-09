from app.services.limiters.base import BaseLimiter
from app.services.sliding_window_service import SlidingWindowService


class SlidingWindowLimiter(BaseLimiter):

    def check(self, api_key: str):
        return SlidingWindowService.check(api_key)