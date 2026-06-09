import time

from app.db.redis_client import redis_client


class TokenBucketService:

    CAPACITY = 100
    REFILL_RATE = 10

    @staticmethod
    def check(api_key: str):
        redis_key = f"token_bucket:{api_key}"

        current_time = time.time()

        bucket = redis_client.hgetall(redis_key)

        if not bucket:
            redis_client.hset(
                redis_key,
                mapping={
                    "tokens": TokenBucketService.CAPACITY - 1,
                    "last_refill": current_time
                }
            )

            redis_client.expire(
                redis_key,
                3600
            )

            return {
                "allowed": True,
                "remaining": TokenBucketService.CAPACITY - 1
            }

        tokens = float(bucket["tokens"])
        last_refill = float(bucket["last_refill"])

        elapsed = current_time - last_refill

        refill_tokens = (
            elapsed
            * TokenBucketService.REFILL_RATE
        )

        tokens = min(
            TokenBucketService.CAPACITY,
            tokens + refill_tokens
        )

        if tokens < 1:
            redis_client.hset(
                redis_key,
                mapping={
                    "tokens": tokens,
                    "last_refill": current_time
                }
            )

            return {
                "allowed": False,
                "remaining": 0
            }

        tokens -= 1

        redis_client.hset(
            redis_key,
            mapping={
                "tokens": tokens,
                "last_refill": current_time
            }
        )

        return {
            "allowed": True,
            "remaining": int(tokens)
        }