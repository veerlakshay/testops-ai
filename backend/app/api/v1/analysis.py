from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ...db import get_db
from ...models import TestResult, Analysis as AnalysisModel
from ...schemas import AnalysisCreate, AnalysisOut
from .deps import get_current_user
from ...services.analysis_client import analyze_logs


router = APIRouter()


@router.post("/analysis", response_model=AnalysisOut)
async def analyze(payload: AnalysisCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    result = db.query(TestResult).filter(TestResult.id == payload.result_id).first()
    if not result:
        raise HTTPException(status_code=404, detail="Result not found")
    data = await analyze_logs(result.id, payload.raw_text)
    analysis = AnalysisModel(
        result_id=result.id,
        probable_cause=data["probable_cause"],
        severity=data["severity"],
        suggested_fix=data["suggested_fix"],
        confidence=data.get("confidence", 0.6),
        model=data.get("model", "heuristic"),
    )
    db.add(analysis)
    db.commit()
    db.refresh(analysis)
    return AnalysisOut.model_validate(analysis)


@router.get("/results/{result_id}/analysis", response_model=list[AnalysisOut])
def list_analysis(result_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(AnalysisModel).filter(AnalysisModel.result_id == result_id).all()

