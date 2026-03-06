from rateLimiter.rate_limiter import RateLimiter

def test_each_user():
    limiter = RateLimiter()

    assert limiter.allow_request("jack", 2, 1, now=0.0) is True
    assert limiter.allow_request("jack", 2, 1, now=0.0) is True
    assert limiter.allow_request("jack", 2, 1, now=0.0) is False

    assert limiter.allow_request("harry", 2, 1, now=0.0) is True