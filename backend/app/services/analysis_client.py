from typing import Any
import httpx
from ..core.config import settings


async def analyze_logs(result_id: int, raw_text: str) -> dict[str, Any]:
    async with httpx.AsyncClient(timeout=60) as client:
        resp = await client.post(
            f"{settings.ai_service_url}/analyze", json={"result_id": result_id, "raw_text": raw_text}
        )
        resp.raise_for_status()
        return resp.json()

