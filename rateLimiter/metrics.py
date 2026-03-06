
# to make the rate limiter observable, measurable, and operable in production

import time
from collections import defaultdict, deque

class Metrics:
    def __init__(self):
        self.counters = defaultdict(int)
        self.latencies = deque(maxlen=10_000)

    def inc(self, name: str):
        self.counters[name] += 1

    def observe_latency(self, value: float):
        self.latencies.append(value)

    def percentile(self, p: float) -> float:
        if not self.latencies:
            return 0.0

        sorted_vals = sorted(self.latencies)
        idx = int(len(sorted_vals) * p)
        return sorted_vals[min(idx, len(sorted_vals) - 1)]
