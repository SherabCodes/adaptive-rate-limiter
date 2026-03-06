
import time
from rateLimiter.token_bucket import TokenBucket
from rateLimiter.load_monitor import LoadMonitor
from rateLimiter.metrics import Metrics


class RateLimiter:
    def __init__(self):
        # Day 3: per-tenant buckets
        self.buckets = {}

        # Day 5: system load awareness
        self.load_monitor = LoadMonitor()

        # Day 6: observability
        self.metrics = Metrics()

    def _refill_multiplier(self, load_level: str) -> float:
        if load_level == "normal":
            return 1.0
        if load_level == "soft_overload":
            return 0.5
        if load_level == "hard_overload":
            return 0.1
        return 1.0

    def allow_request(self, user_id: str,
                      capacity: int,
                      base_refill_rate: int,
                      now: float | None = None) -> bool:
        start_time = time.time()
        self.metrics.inc("requests_total")

        if now is None:
            now = start_time

        #  record global traffic 
        self.load_monitor.record_request()
        load_level = self.load_monitor.load_level()

        # adaptive refill 
        multiplier = self._refill_multiplier(load_level)
        effective_refill_rate = base_refill_rate * multiplier

        # bucket lookup 
        if user_id not in self.buckets:
            self.buckets[user_id] = TokenBucket(
                capacity=capacity,
                refill_rate=effective_refill_rate
            )

        bucket = self.buckets[user_id]

        bucket.refill_rate = effective_refill_rate

        # decision 
        allowed = bucket.allow_request(now)

        if allowed:
            self.metrics.inc("requests_allowed")
        else:
            self.metrics.inc("requests_rate_limited")

        # latency tracking 
        latency = time.time() - start_time
        self.metrics.observe_latency(latency)

        return allowed
