"""
Production entrypoint for FastAPI + Playwright on Windows (Python 3.12+).
- Sets WindowsSelectorEventLoopPolicy for proper subprocess support.
- Starts uvicorn programmatically (no reload mode).
- Avoids NotImplementedError with Playwright subprocesses.
- Do NOT use --reload with Playwright on Windows.
"""
import sys
import asyncio
import logging
import uvicorn

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

# Configure logging
logging.basicConfig(level=logging.INFO)

# Suppress noisy asyncio ProactorEventLoop errors on Windows
# These are spurious connection errors that don't affect functionality
if sys.platform == "win32":
    logging.getLogger("asyncio").setLevel(logging.CRITICAL)  # Suppress all asyncio logs except critical
    logging.getLogger("uvicorn.access").setLevel(logging.INFO)
    logging.getLogger("uvicorn.error").setLevel(logging.INFO)

logging.info("Starting FastAPI app with Playwright support (Windows-safe mode)...")

try:
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=False,  # Do NOT use reload with Playwright on Windows
        log_level="info"
    )
except Exception as e:
    logging.error(f"Failed to start server: {e}")
    raise
