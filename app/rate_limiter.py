import time

import redis.asyncio as redis


class TokenBucketRateLimiter:
    """
    Simple Redis-backed token bucket, one bucket per team_id.

    Bucket state stored as a Redis hash: {tokens: float, last_refill: float}
    Refill rate = capacity / 60 seconds (i.e. capacity == requests per minute).
    """

    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client

    def _key(self, team_id: str) -> str:
        return f"ratelimit:{team_id}"

    async def allow(self, team_id: str, capacity: int) -> tuple[bool, float]:
        """
        Returns (allowed, tokens_remaining).
        Uses a Lua script for atomicity so concurrent requests don't race.
        """
        key = self._key(team_id)
        now = time.time()
        refill_rate = capacity / 60.0  # tokens per second

        script = """
        local key = KEYS[1]
        local capacity = tonumber(ARGV[1])
        local refill_rate = tonumber(ARGV[2])
        local now = tonumber(ARGV[3])

        local bucket = redis.call('HMGET', key, 'tokens', 'last_refill')
        local tokens = tonumber(bucket[1])
        local last_refill = tonumber(bucket[2])

        if tokens == nil then
            tokens = capacity
            last_refill = now
        end

        local elapsed = math.max(0, now - last_refill)
        tokens = math.min(capacity, tokens + elapsed * refill_rate)

        local allowed = 0
        if tokens >= 1 then
            tokens = tokens - 1
            allowed = 1
        end

        redis.call('HMSET', key, 'tokens', tokens, 'last_refill', now)
        redis.call('EXPIRE', key, 120)

        return {allowed, tostring(tokens)}
        """
        allowed, tokens_remaining = await self.redis.eval(
            script, 1, key, capacity, refill_rate, now
        )
        return bool(int(allowed)), float(tokens_remaining)
