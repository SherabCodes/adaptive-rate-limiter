# Design Document for Multi-Tenancy Limiter Service

# 1. Problem Statement
To prevent the system from crashing and guarantee a smooth user experience, the backend needs protection against users sending too many requests in a short period.
This service decides which incoming requests to allow and which ones to reject, ensuring fair usage across all users, IPs, and endpoints. It should handle many tenants efficiently, not just a single user.

# 2. Goals and Requirements

## Functional Requirements
- Low latency per request (must not slow down the API)

- Rate limit by API key, user ID, IP, and/or endpoint

- Allow short bursts of traffic without breaking the system

- Support composite rules (e.g., user + endpoint limits)

- Return simple allow/deny decisions

## Non Functional Requirements
- Easy to test and maintain

- Deterministic behavior (same request pattern produces same result)

- Clean and readable code for future extensions

- Efficient O(1) lookup per tenant

# 3. API Design

## Endpoint
POST /allow_request
## Request
{
  "user_id": "123",
  "api_key": "abc123",
  "endpoint": "/login"
}
## Responses
- ** 400 Bad Request ** - missing API key
- ** 200 Ok ** - request allowed
- ** 429 Limit Exceeded ** - rate limit exceeded

This service only makes allow/deny decisions; it does not forward requests or handle business logic.

# 4. Rate Limiting Algorithm
TokenBucket: Each tenant (user, IP, endpoint, or combination) has its own token bucket

Bucket properties: maximum capacity, refill rate per second

Request flow:
1. RateLimiter receives a request
2. Looks up the tenant’s bucket in an internal dictionary
3. If the bucket does not exist, it creates one
4. Calls TokenBucket.allow_request(now)
5. Returns allow/deny based on token availability

Composite rules (like user + endpoint) can check multiple buckets in one request

This abstraction separates orchestration (RateLimiter) from the primitive (TokenBucket) making the system easy to extend and test.

# 5. High Level Architecture
User -> API Layer (FastAPI) -> RateLimiter Service -> TokenBuckets -> Allow/Deny

- API Layer: receives requests and extracts keys, user_id, endpoint
- RateLimiter: manages all tenant TokenBuckets, O(1) lookup, handles composite limits
- TokenBucket: keeps state for each tenant (tokens, refill logic)
- In-Memory Storage: Python dictionaries for simplicity; can swap to Redis in future

This design ensures that each tenant is isolated and the service can scale to thousands of users without slowing down.

# 6. Tradeoffs and Limitations
- Current design is in-memory -> if the service restarts, all token state is lost
- Single-process -> not yet distributed; multiple instances need external storage like Redis
- Time is based on local clock -> small drift possible; distributed clocks require extra handling
# 7. Future Improvements
Dynamic Limits: adjust limits per user or endpoint based on load

Observability: Prometheus metrics for P99 latency, per-user usage, token refill rates

Hot Reload: change limits without restarting the service
