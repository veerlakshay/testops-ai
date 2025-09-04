from typing import Any
import httpx
from ..core.config import settings


async def trigger_run(run_id: int, suite_type: str, filters: list[str] | None) -> dict[str, Any]:
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(
            f"{settings.test_runner_url}/trigger",
            json={"run_id": run_id, "suite": suite_type, "filters": filters},
        )
        resp.raise_for_status()
        return resp.json()

