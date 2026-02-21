import asyncio
from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse, JSONResponse
from app.services.job_service import JobService

router = APIRouter()
job_service = JobService()

@router.post("/jobs")
async def create_job(request: Request):
    data = await request.json()
    job = await job_service.create_job(
        keyword=data["keyword"],
        platform=data["platform"],
        limit=data.get("limit", 10)
    )
    return job

@router.get("/jobs/{job_id}")
async def get_job(job_id: str):
    job = await job_service.get_job(job_id)
    if not job:
        return JSONResponse({"error": "Job not found"}, status_code=404)
    return job

@router.get("/jobs/{job_id}/stream")
async def stream_job(job_id: str, request: Request):
    """
    Stream job updates as Server-Sent Events (SSE).
    Handles client disconnection gracefully to prevent WinError 10054 on Windows.
    """
    async def event_generator():
        try:
            async for message in job_service.stream_job(job_id):
                # Check if client has disconnected before yielding
                if await request.is_disconnected():
                    break
                yield f"data: {message}\n\n"
        except asyncio.CancelledError:
            # Handle graceful cancellation when client disconnects
            pass
        except Exception as e:
            # Log other exceptions but don't propagate to prevent server noise
            import logging
            logger = logging.getLogger(__name__)
            logger.warning(f"Stream error for job {job_id}: {e}")
    
    return StreamingResponse(event_generator(), media_type="text/event-stream")
