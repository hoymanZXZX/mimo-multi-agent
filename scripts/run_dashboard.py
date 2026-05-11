"""Run the MiMo Multi-Agent Dashboard."""

import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app = FastAPI(title="MiMo Multi-Agent Dashboard")

static_dir = os.path.join(os.path.dirname(__file__), "..", "src", "dashboard", "static")
app.mount("/static", StaticFiles(directory=static_dir), name="static")


@app.get("/")
async def dashboard():
    template = os.path.join(os.path.dirname(__file__), "..", "src", "dashboard", "templates", "index.html")
    return FileResponse(template)


@app.get("/api/stats")
async def stats():
    return {
        "agents": 47,
        "workflows": 340,
        "tokens_monthly": 1_600_000_000,
        "teams": 12,
        "uptime_pct": 99.7,
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
