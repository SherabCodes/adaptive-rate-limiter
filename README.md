# Adaptive Multi-Tenant Rate Limiter
This is a production style rate limiter service implementing the Token Bucket algorithm with optional Redis-backed distributed limiting, adaptive throttling based on system load, and observability metrics.

This project demonstrates backend system design concepts such as fair usage enforcement, multi-tenant resource protection, distributed rate limiting, and load-aware throttling.

# Features
Token Bucket rate limiting algorithm
Per-tenant limits (user / API key / endpoint)
Adaptive throttling based on system load
Optional Redis-backed distributed rate limiting
Atomic bucket updates using Redis Lua scripting
Observability with request metrics and latency tracking
Simple health checking for Redis connectivity
Unit tests for core components

# Motivation
Modern backend systems must protect themselves from traffic spikes, abuse, or runaway clients. Without proper rate limiting, a single tenant could exhaust system resources and degrade performance for others.

This project implements a multi-tenant rate limiting service that:

prevents overload
ensures fairness across users
maintains low request latency
scales to many tenants

# Architecture

Client Request
      |
API Layer (FastAPI)
      |
  
RateLimiter
      |
      |-- LoadMonitor (CPU + QPS)
      |-- Metrics (latency + counters)
      |--TokenBucket (in-memory)
      |-- RedisTokenBucket (distributed mode)
              |          
           Redis + Lua

Components:

### RateLimiter

Central orchestrator responsible for:
managing tenant buckets
adaptive throttling
tracking metrics

### TokenBucket

Core algorithm that determines whether a request is allowed.

Each bucket contains:

capacity
refill rate
token count
last refill timestamp

### RedisTokenBucket

Distributed rate limiting using Redis.

Uses Lua scripts to ensure atomic token updates under concurrency.

### LoadMonitor

Tracks system load signals such as:

request rate (QPS)
CPU utilization

The rate limiter adapts refill rates based on system load.

### Metrics

Collects observability data:

total requests
allowed requests
rate limited requests
request latency


# Redis Mode

The project supports distributed rate limiting using Redis.

Redis ensures:

shared rate limits across instances
atomic updates via Lua scripting
correct behavior under concurrency

# Future Improvements

Potential extensions:

HTTP API using FastAPI
Prometheus metrics export
Sliding Window rate limiting algorithm
Distributed sharding across Redis clusters
Dynamic limit configuration
Hot reloading of policies

# Design Document
DESIGN.md consists of a detailed explanation of:

system architecture
API design
algorithm choices
tradeoffs and limitations


