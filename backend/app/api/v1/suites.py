from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ...db import get_db
from ...models import TestSuite
from ...schemas import SuiteCreate, SuiteOut
from .deps import get_current_user


router = APIRouter()


@router.get("/suites", response_model=List[SuiteOut])
def list_suites(db: Session = Depends(get_db)):
    return db.query(TestSuite).order_by(TestSuite.created_at.desc()).all()


@router.post("/suites", response_model=SuiteOut)
def create_suite(payload: SuiteCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    suite = TestSuite(name=payload.name, type=payload.type)
    db.add(suite)
    db.commit()
    db.refresh(suite)
    return suite


@router.get("/suites/{suite_id}", response_model=SuiteOut)
def get_suite(suite_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    suite = db.query(TestSuite).filter(TestSuite.id == suite_id).first()
    if not suite:
        raise HTTPException(status_code=404, detail="Suite not found")
    return suite


@router.put("/suites/{suite_id}", response_model=SuiteOut)
def update_suite(suite_id: int, payload: SuiteCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    suite = db.query(TestSuite).filter(TestSuite.id == suite_id).first()
    if not suite:
        raise HTTPException(status_code=404, detail="Suite not found")
    suite.name = payload.name
    suite.type = payload.type
    db.commit()
    db.refresh(suite)
    return suite


@router.delete("/suites/{suite_id}")
def delete_suite(suite_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    suite = db.query(TestSuite).filter(TestSuite.id == suite_id).first()
    if not suite:
        raise HTTPException(status_code=404, detail="Suite not found")
    db.delete(suite)
    db.commit()
    return {"ok": True}
