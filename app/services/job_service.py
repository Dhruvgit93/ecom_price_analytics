import redis.asyncio as redis
import uuid
import json
from app.core.config import settings

class JobService:
    def __init__(self):
        self.redis = None

    async def connect(self):
        if not self.redis:
            self.redis = await redis.from_url(settings.REDIS_URL, decode_responses=True)

    async def create_job(self, keyword, platform, limit):
        await self.connect()
        job_id = str(uuid.uuid4())
        job = {
            "job_id": job_id,
            "keyword": keyword,
            "platform": platform,
            "limit": limit,
            "status": "queued",
            "progress": 0.0
        }
        await self.redis.hset(f"job:{job_id}", mapping=job)
        await self.redis.lpush("jobs:queue", job_id)
        return job

    async def get_job(self, job_id):
        await self.connect()
        return await self.redis.hgetall(f"job:{job_id}")

    async def update_job(self, job_id, **kwargs):
        await self.connect()
        await self.redis.hset(f"job:{job_id}", mapping=kwargs)

    async def stream_job(self, job_id):
        await self.connect()
        pubsub = self.redis.pubsub()
        await pubsub.subscribe(f"job:stream:{job_id}")
        async for message in pubsub.listen():
            if message["type"] == "message":
                yield message["data"]
