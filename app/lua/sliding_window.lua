local key = KEYS[1]

local limit = tonumber(ARGV[1])
local window = tonumber(ARGV[2])
local current_time = tonumber(ARGV[3])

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
    current_time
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