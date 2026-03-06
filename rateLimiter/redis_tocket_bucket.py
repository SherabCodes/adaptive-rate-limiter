import time
from rateLimiter.redis_client import RedisClient

class RedisTokenBucket:
    def __init__(self, redis_client: RedisClient, key: str,capacity: int, refill_rate: float, lua_sha: str):
        self.redis = redis_client.client
        self.key = key
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.lua_sha = lua_sha

    def allow_request(self, now: float = None) -> bool:
        now = now or time.time()

        result = self.redis.evalsha(
            self.lua_sha,
            1,
            self.key,
            now,
            self.capacity,
            self.refill_rate
        )

        return result == 1
