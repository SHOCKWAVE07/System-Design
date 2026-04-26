import time

class TokenBucket():

    def __init__(self, capacity = 5, refill_rate=2):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.last_refill_time = time.time()
        self.tokens = capacity

    def _refill(self):
        now = time.time()
        elapsed = now - self.last_refill_time
        tokens_to_add = elapsed * self.refill_rate
        self.tokens = min(self.capacity, self.tokens + tokens_to_add)
        self.last_refill_time = now


    def request_allowed(self):
        self._refill()
        return self.tokens>=1
        
    def consume_token(self):
        if self.request_allowed():
            self.tokens -= 1
            return True
        return False
        





        
    

