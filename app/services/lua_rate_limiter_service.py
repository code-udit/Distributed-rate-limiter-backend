from app.db.redis_client import redis_client

from app.utils.lua_loader import load_lua_script

import time


class LuaRateLimiterService:

    @staticmethod
    def fixed_window(
        api_key: str
    ):
        script = load_lua_script(
            "fixed_window.lua"
        )

        redis_key = (
            f"lua_fixed_window:{api_key}"
        )

        result = redis_client.eval(
            script,
            1,
            redis_key,
            100,
            60
        )

        return {
            "allowed": bool(result[0]),
            "remaining": result[1]
        }
    
    @staticmethod
    def sliding_window(
        api_key: str
    ):
        script = load_lua_script(
            "sliding_window.lua"
        )

        redis_key = (
            f"lua_sliding_window:{api_key}"
        )

        result = redis_client.eval(
            script,
            1,
            redis_key,
            100,
            60,
            time.time()
        )

        return {
            "allowed": bool(result[0]),
            "remaining": result[1]
        }
    
    @staticmethod
    def token_bucket(
        api_key: str
    ):
        script = load_lua_script(
            "token_bucket.lua"
        )

        redis_key = (
            f"lua_token_bucket:{api_key}"
        )

        result = redis_client.eval(
            script,
            1,
            redis_key,
            100,
            10,
            time.time()
        )

        return {
            "allowed": bool(result[0]),
            "remaining": result[1]
        }
    


