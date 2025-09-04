from fastapi import FastAPI
from pydantic import BaseModel
from .ollama_client import generate_with_ollama
from .fallback import heuristic_analyze


class AnalyzeIn(BaseModel):
    result_id: int
    raw_text: str


app = FastAPI(title="AI Analysis Service", version="1.0.0")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/analyze")
async def analyze(payload: AnalyzeIn):
    # Try Ollama; fallback to heuristics deterministically
    try:
        resp = await generate_with_ollama(payload.raw_text)
        if resp:
            return resp
    except Exception:
        pass
    return heuristic_analyze(payload.raw_text)

