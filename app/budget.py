import datetime as dt

import redis.asyncio as redis


class BudgetTracker:
    """
    Tracks per-team USD spend for the current UTC day.
    Key: budget:{team_id}:{YYYY-MM-DD} -> float, expires after 2 days.
    """

    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client

    def _key(self, team_id: str) -> str:
        today = dt.datetime.utcnow().strftime("%Y-%m-%d")
        return f"budget:{team_id}:{today}"

    async def spend_so_far(self, team_id: str) -> float:
        val = await self.redis.get(self._key(team_id))
        return float(val) if val else 0.0

    async def has_budget(self, team_id: str, daily_limit_usd: float) -> bool:
        spent = await self.spend_so_far(team_id)
        return spent < daily_limit_usd

    async def record_spend(self, team_id: str, amount_usd: float) -> float:
        key = self._key(team_id)
        pipe = self.redis.pipeline()
        pipe.incrbyfloat(key, amount_usd)
        pipe.expire(key, 172800)  # 2 days
        results = await pipe.execute()
        return float(results[0])
