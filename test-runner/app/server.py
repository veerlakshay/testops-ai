import os
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import asyncio
import httpx


BACKEND_URL = os.getenv("VITE_API_BASE", os.getenv("BACKEND_URL", "http://backend:8000"))


class TriggerIn(BaseModel):
    run_id: int
    suite: str
    filters: Optional[list[str]] = None


app = FastAPI(title="Test Runner", version="1.0.0")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/trigger")
async def trigger(payload: TriggerIn):
    # Run pytest async in background to avoid blocking
    asyncio.create_task(execute_run(payload.run_id, payload.suite, payload.filters))
    return {"accepted": True}


async def execute_run(run_id: int, suite: str, filters: Optional[list[str]]):
    import subprocess
    import sys

    cmd = [sys.executable, "run.py", "--suite", suite]
    if filters:
        cmd += ["--filter", ",".join(filters)]
    env = os.environ.copy()
    env["RUN_ID"] = str(run_id)
    subprocess.run(cmd, check=False, env=env)
    # Minimal callback to mark run complete if no results were uploaded
    async with httpx.AsyncClient(timeout=10) as client:
        try:
            await client.post(f"{BACKEND_URL}/api/v1/runs/{run_id}/cancel")
        except Exception:
            pass

