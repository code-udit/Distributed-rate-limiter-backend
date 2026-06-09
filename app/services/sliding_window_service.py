import time

from app.db.redis_client import redis_client


class SlidingWindowService:

    LIMIT = 100
    WINDOW = 60

    @staticmethod
    def check(api_key: str):
        redis_key = f"sliding_window:{api_key}"

        current_time = time.time()

        window_start = current_time - SlidingWindowService.WINDOW

        redis_client.zremrangebyscore(
            redis_key,
            0,
            window_start
        )

        current_requests = redis_client.zcard(
            redis_key
        )

        if current_requests >= SlidingWindowService.LIMIT:
            return {
                "allowed": False,
                "remaining": 0
            }

        redis_client.zadd(
            redis_key,
            {
                str(current_time): current_time
            }
        )

        redis_client.expire(
            redis_key,
            SlidingWindowService.WINDOW
        )

        return {
            "allowed": True,
            "remaining": (
                SlidingWindowService.LIMIT
                - current_requests
                - 1
            )
        }