local current = redis.call("GET", KEYS[1])

local limit = tonumber(ARGV[1])
local window = tonumber(ARGV[2])

if not current then
    redis.call(
        "SET",
        KEYS[1],
        1,
        "EX",
        window
    )

    return {1, limit - 1}
end

current = tonumber(current)

if current >= limit then
    return {0, 0}
end

current = redis.call(
    "INCR",
    KEYS[1]
)

return {1, limit - current}