from datetime import datetime
from typing import List
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from ...db import get_db
from ...models import TestRun, TestSuite, TestResult
from ...schemas import RunCreate, RunOut, ResultOut
from .deps import get_current_user
from ...services.runner_client import trigger_run


router = APIRouter()


@router.post("/runs", response_model=RunOut)
def create_run(payload: RunCreate, background: BackgroundTasks, db: Session = Depends(get_db), user=Depends(get_current_user)):
    suite = db.query(TestSuite).filter(TestSuite.id == payload.suite_id).first()
    if not suite:
        raise HTTPException(status_code=404, detail="Suite not found")
    run = TestRun(suite_id=suite.id, status="queued")
    db.add(run)
    db.commit()
    db.refresh(run)

    async def _dispatch():
        await trigger_run(run.id, suite.type, payload.case_filters)

    background.add_task(_dispatch)
    return run


@router.get("/runs", response_model=List[RunOut])
def list_runs(db: Session = Depends(get_db)):
    return db.query(TestRun).order_by(TestRun.id.desc()).limit(100).all()


@router.get("/runs/{run_id}")
def get_run(run_id: int, db: Session = Depends(get_db)):
    run = db.query(TestRun).filter(TestRun.id == run_id).first()
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    results = db.query(TestResult).filter(TestResult.run_id == run_id).all()
    return {"run": RunOut.model_validate(run), "results": [ResultOut.model_validate(r) for r in results]}


@router.post("/runs/{run_id}/cancel")
def cancel_run(run_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    run = db.query(TestRun).filter(TestRun.id == run_id).first()
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    if run.status in {"passed", "failed", "error"}:
        return {"ok": False, "detail": "Run finished"}
    run.status = "error"
    run.finished_at = datetime.utcnow()
    db.commit()
    return {"ok": True}


@router.post("/internal/results")
def upload_result(
    run_id: int,
    case_id: int | None,
    status: str,
    duration_ms: int | None,
    raw_log_path: str,
    db: Session = Depends(get_db),
):
    run = db.query(TestRun).filter(TestRun.id == run_id).first()
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    result = TestResult(
        run_id=run_id,
        case_id=case_id,
        status=status,
        duration_ms=duration_ms,
        raw_log_path=raw_log_path,
    )
    db.add(result)
    db.commit()
    db.refresh(result)
    return ResultOut.model_validate(result)
