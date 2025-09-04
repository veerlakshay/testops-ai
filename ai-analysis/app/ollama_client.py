import os
import httpx


OLLAMA_URL = os.getenv("OLLAMA_URL", "http://host.docker.internal:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")


async def generate_with_ollama(raw_text: str) -> dict | None:
    url = f"{OLLAMA_URL}/api/generate"
    prompt = (
        "You are a test failure expert. Given the following log, return a JSON with keys: "
        "probable_cause, severity (critical|normal), suggested_fix, confidence (0-1), model."
    )
    payload = {"model": OLLAMA_MODEL, "prompt": f"{prompt}\nLOG:\n{raw_text}\n"}
    async with httpx.AsyncClient(timeout=15) as client:
        r = await client.post(url, json=payload)
        r.raise_for_status()
        text = r.json().get("response", "").strip()
        # Best-effort: if response looks like JSON, try parsing; else wrap
        if text.startswith("{") and text.endswith("}"):
            try:
                import json

                data = json.loads(text)
                data.setdefault("model", OLLAMA_MODEL)
                return data
            except Exception:
                pass
        return {
            "probable_cause": text[:300] or "Unknown",
            "severity": "normal",
            "suggested_fix": "Review the full log and retry.",
            "confidence": 0.5,
            "model": OLLAMA_MODEL,
        }

