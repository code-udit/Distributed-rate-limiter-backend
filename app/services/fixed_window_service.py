from app.db.redis_client import redis_client


class FixedWindowService:

    LIMIT = 100
    WINDOW = 60

    @staticmethod
    def check(api_key: str):
        redis_key = f"fixed_window:{api_key}"

        current_count = redis_client.get(redis_key)

        if current_count is None:
            redis_client.setex(
                redis_key,
                FixedWindowService.WINDOW,
                1
            )

            return {
                "allowed": True,
                "remaining": FixedWindowService.LIMIT - 1
            }

        current_count = int(current_count)

        if current_count >= FixedWindowService.LIMIT:
            return {
                "allowed": False,
                "remaining": 0
            }

        current_count = redis_client.incr(redis_key)

        return {
            "allowed": True,
            "remaining": FixedWindowService.LIMIT - current_count
        }