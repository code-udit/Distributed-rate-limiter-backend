from app.services.limiters.base import BaseLimiter
from app.services.fixed_window_service import FixedWindowService


class FixedWindowLimiter(BaseLimiter):

    def check(self, api_key: str):
        return FixedWindowService.check(api_key)