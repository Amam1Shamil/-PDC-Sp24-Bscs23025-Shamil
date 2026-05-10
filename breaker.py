
import time

class BreakerStatus:
    NORMAL = "CLOSED"
    BLOCKED = "OPEN"
    TESTING = "HALF_OPEN"

class ResilientBreaker:
    def __init__(self, max_errors=3, timeout_seconds=10.0):
        self.max_errors = max_errors
        self.timeout_seconds = timeout_seconds
        
        self.current_status = BreakerStatus.NORMAL
        self.error_counter = 0
        self.timestamp_of_last_error = 0.0

    def can_proceed(self) -> bool:
        if self.current_status == BreakerStatus.NORMAL:
            return True
            
        if self.current_status == BreakerStatus.BLOCKED:
            time_passed = time.time() - self.timestamp_of_last_error
            if time_passed > self.timeout_seconds:
                self.current_status = BreakerStatus.TESTING
                return True
            return False
            
        # If HALF_OPEN (Testing phase)
        return True

    def log_success(self):
        if self.current_status == BreakerStatus.TESTING:
            self.current_status = BreakerStatus.NORMAL
            self.error_counter = 0
            print("[Breaker] Service is back online. Status -> CLOSED")
        elif self.current_status == BreakerStatus.NORMAL:
            self.error_counter = 0

    def log_error(self):
        self.timestamp_of_last_error = time.time()
        self.error_counter += 1
        
        if self.current_status == BreakerStatus.TESTING:
            self.current_status = BreakerStatus.BLOCKED
            print("[Breaker] Recovery failed. Status -> OPEN")
            return
            
        if self.error_counter >= self.max_errors:
            self.current_status = BreakerStatus.BLOCKED
            print(f"[Breaker] Threshold reached ({self.error_counter} errors). Status -> OPEN")

    def info(self):
        return {
            "breaker_mode": self.current_status,
            "recorded_errors": self.error_counter
        }