local key = KEYS[1]

local limit = tonumber(ARGV[1])
local window = tonumber(ARGV[2])
local request_id = ARGV[3]

-- Use the Redis clock so every FastAPI instance agrees on the time
local now = redis.call("TIME")
local current_time = tonumber(now[1]) + tonumber(now[2]) / 1000000

local window_start = current_time - window

redis.call(
    "ZREMRANGEBYSCORE",
    key,
    0,
    window_start
)

local current_requests = redis.call(
    "ZCARD",
    key
)

if current_requests >= limit then
    return {0, 0}
end

redis.call(
    "ZADD",
    key,
    current_time,
    request_id
)

redis.call(
    "EXPIRE",
    key,
    window
)

return {
    1,
    limit - current_requests - 1
}