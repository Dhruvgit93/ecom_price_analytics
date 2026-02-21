import sys
import asyncio

if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

import aioredis
from playwright.async_api import async_playwright
from app.core.proxy_manager import ProxyManager
from app.core.config import settings
from app.services.job_service import JobService
from app.db.database import AsyncSessionLocal
from app.db.models import Product
import json

proxy_manager = ProxyManager()
job_service = JobService()

async def scrape_amazon(job, session, proxy):
    # Implement Playwright scraping logic here using proxy
    # For each product, store in DB and update progress in Redis
    pass

async def worker_loop():
    await job_service.connect()
    redis = job_service.redis
    while True:
        job_id = await redis.brpoplpush("jobs:queue", "jobs:processing", timeout=5)
        if not job_id:
            await asyncio.sleep(1)
            continue
        job = await job_service.get_job(job_id)
        proxy = proxy_manager.get_proxy()
        await job_service.update_job(job_id, status="in_progress", progress=0.0)
        try:
            async with AsyncSessionLocal() as session:
                await scrape_amazon(job, session, proxy)
            await job_service.update_job(job_id, status="completed", progress=100.0)
        except Exception as e:
            await job_service.update_job(job_id, status="failed")
            # Optionally: retry logic with new proxy
