import sys
import asyncio

if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

import json
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from app.scraper.amazon import amazon_scraper
from app.scraper.meesho import meesho_scraper
from app.api.routes import router


app = FastAPI()

# Mount static folder
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Setup templates
templates = Jinja2Templates(directory="app/templates")

app.include_router(router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request}
    )


@app.get("/scrape/stream")
async def scrape_stream(request: Request, keyword: str, limit: int, platform: str):
    async def event_generator():
        yield "retry: 0\n\n"  # Disable auto-reconnect
        try:
            if platform == "amazon":
                async for chunk in amazon_scraper(keyword, limit):
                    if await request.is_disconnected():
                        break
                    yield f"data: {chunk}\n\n"
            elif platform == "meesho":
                async for chunk in meesho_scraper(keyword, limit):
                    if await request.is_disconnected():
                        break
                    yield f"data: {chunk}\n\n"
            else:
                yield f"data: {json.dumps({'type': 'error', 'message': 'Platform not supported'})}\n\n"
        except asyncio.CancelledError:
            # Client disconnected, clean exit
            pass
        except Exception as e:
            if not await request.is_disconnected():
                yield f"data: {json.dumps({'type': 'error', 'message': str(e)})}\n\n"
    
    return StreamingResponse(event_generator(), media_type="text/event-stream")
