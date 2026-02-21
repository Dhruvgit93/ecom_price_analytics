import sys
import asyncio

if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

from app.workers.worker import worker_loop

if __name__ == "__main__":
    asyncio.run(worker_loop())
