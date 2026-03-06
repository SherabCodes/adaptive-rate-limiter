# global signals needed: CPU utilization, incoming QPS
import time

class LoadMonitor:
    def __init__(self,
                 cpu_soft_limit=0.7,
                 cpu_hard_limit=0.9):
        self.cpu_soft_limit = cpu_soft_limit
        self.cpu_hard_limit = cpu_hard_limit

        # simple moving average of QPS
        self.request_count = 0
        self.window_start = time.time()
        self.window_size = 1.0  # seconds

    def record_request(self):
        self.request_count += 1

    def current_qps(self) -> float:
        now = time.time()
        elapsed = now - self.window_start

        if elapsed >= self.window_size:
            qps = self.request_count / elapsed
            self.request_count = 0
            self.window_start = now
            return qps

        return self.request_count / max(elapsed, 0.001)

    def get_cpu_utilization(self) -> float:
        
        return 0.5  # assuming that CPU is 50%

    def load_level(self) -> str:
        cpu = self.get_cpu_utilization()

        if cpu >= self.cpu_hard_limit:
            return "hard_overload"
        elif cpu >= self.cpu_soft_limit:
            return "soft_overload"
        else:
            return "normal"
