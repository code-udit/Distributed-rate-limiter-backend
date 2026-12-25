local key = KEYS[1]

local capacity = tonumber(ARGV[1])
local refill_rate = tonumber(ARGV[2])

-- Use the Redis clock so every FastAPI instance agrees on the time
local now = redis.call("TIME")
local current_time = tonumber(now[1]) + tonumber(now[2]) / 1000000

local tokens = redis.call(
    "HGET",
    key,
    "tokens"
)

local last_refill = redis.call(
    "HGET",
    key,
    "last_refill"
)

if not tokens then
    tokens = capacity
    last_refill = current_time
else
    tokens = tonumber(tokens)
    last_refill = tonumber(last_refill)
end

local elapsed = current_time - last_refill

local refill_tokens = elapsed * refill_rate

tokens = math.min(
    capacity,
    tokens + refill_tokens
)

if tokens < 1 then
    redis.call(
        "HSET",
        key,
        "tokens",
        tokens,
        "last_refill",
        current_time
    )

    return {0, 0}
end

tokens = tokens - 1

redis.call(
    "HSET",
    key,
    "tokens",
    tokens,
    "last_refill",
    current_time
)

redis.call(
    "EXPIRE",
    key,
    3600
)

return {
    1,
    math.floor(tokens)
}