from rateLimiter.token_bucket import TokenBucket

def test_allow_request():
    bucket = TokenBucket(capacity = 2, refillRate= 1)

    assert bucket.allow_request(0.0) is True
    assert bucket.allow_request(0.0) is True
    assert bucket.allow_request(0.0) is False