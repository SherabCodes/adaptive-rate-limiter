local bucket_key = KEYS[1]

local now = tonumber(ARGV[1])
local capacity = tonumber(ARGV[2])
local refill_rate = tonumber(ARGV[3])

local data = redis.call("HMGET", bucket_key, "tokens", "last_refill_ts")

local tokens = tonumber(data[1])
local last_refill = tonumber(data[2])

if tokens == nil then
    tokens = capacity
    last_refill = now
end
local elapsed = math.max(0, now - last_refill)
local new_tokens = math.min(capacity, tokens + elapsed * refill_rate)
if new_tokens < 1 then
    redis.call("HMSET", bucket_key,
        "tokens", new_tokens,
        "last_refill_ts", now)
    return 0
end
redis.call("HMSET", bucket_key,
    "tokens", new_tokens - 1,
    "last_refill_ts", now)

return 1
