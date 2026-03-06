# the main logic that decides if the request should be allowed is implemented here

class TokenBucket:
    def __init__(self,capacity: int, refill_rate: float):
        self.capacity= capacity
        self.refill_rate = refill_rate
        self.token = capacity #starting with a full bucket
        self.lastRefill = None #the last time token count was updated
    
    def allow_request(self,time:float) -> bool:

        #First request - setting the timestamp
        if self.lastRefill is None:
            self.lastRefill= time
            return True
        
        timepassed = time - self.lastRefill
        self.token+= timepassed * self.refill_rate

        if self.token>self.capacity:
            self.token = self.capacity
        #update the last refill time
        self.lastRefill = time
        
        if self.token>=1:
            self.token-=1
            return True
        return False
    
    

