# creates redis connection, handles timeout - helps in talking to Redis safely
import redis

class RedisClient:
    def __init__(self,host="localhost", port=6379):
        # creating a redis connection object
        self.client= redis.Redis(host=host, port= port,decode_response=True, socket_timeout= 0.01)
    
    def is_healthy(self) ->bool:

        '''
        check whether redis is reachable
        '''
        try:
            self.client.ping()
            return True
        except redis.RedisError:
            return False
