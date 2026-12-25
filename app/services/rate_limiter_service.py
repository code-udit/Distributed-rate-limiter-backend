import uuid

from app.db.redis_client import redis_client
from app.utils.lua_loader import load_lua_script


LIMIT = 100
WINDOW = 60
REFILL_RATE = 10

# register_script loads each file once and calls it by its SHA afterwards
SCRIPTS = {
    name: redis_client.register_script(load_lua_script(f"{name}.lua"))
    for name in ("fixed_window", "sliding_window", "token_bucket")
}


class RateLimiterService:

    @staticmethod
    def check(algorithm: str, identifier: str):
        if algorithm == "fixed_window":
            args = [LIMIT, WINDOW]
        elif algorithm == "sliding_window":
            args = [LIMIT, WINDOW, str(uuid.uuid4())]
        elif algorithm == "token_bucket":
            args = [LIMIT, REFILL_RATE]
        else:
            raise ValueError("Invalid algorithm")

        allowed, remaining = SCRIPTS[algorithm](
            keys=[f"{algorithm}:{identifier}"],
            args=args
        )

        return {
            "allowed": bool(allowed),
            "remaining": remaining
        }
