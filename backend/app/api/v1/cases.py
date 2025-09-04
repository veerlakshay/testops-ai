from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ...db import get_db
from ...models import TestCase, TestSuite
from ...schemas import CaseCreate, CaseOut
from .deps import get_current_user


router = APIRouter()


@router.get("/suites/{suite_id}/cases", response_model=List[CaseOut])
def list_cases(suite_id: int, db: Session = Depends(get_db)):
    return db.query(TestCase).filter(TestCase.suite_id == suite_id).all()


@router.post("/suites/{suite_id}/cases", response_model=CaseOut)
def create_case(suite_id: int, payload: CaseCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    suite = db.query(TestSuite).filter(TestSuite.id == suite_id).first()
    if not suite:
        raise HTTPException(status_code=404, detail="Suite not found")
    tags = ",".join(payload.tags)
    case = TestCase(suite_id=suite_id, name=payload.name, tags=tags, owner=payload.owner)
    db.add(case)
    db.commit()
    db.refresh(case)
    return case


@router.get("/cases/{case_id}", response_model=CaseOut)
def get_case(case_id: int, db: Session = Depends(get_db)):
    case = db.query(TestCase).filter(TestCase.id == case_id).first()
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    return case


@router.put("/cases/{case_id}", response_model=CaseOut)
def update_case(case_id: int, payload: CaseCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    case = db.query(TestCase).filter(TestCase.id == case_id).first()
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    case.name = payload.name
    case.suite_id = payload.suite_id
    case.tags = ",".join(payload.tags)
    case.owner = payload.owner
    db.commit()
    db.refresh(case)
    return case


@router.delete("/cases/{case_id}")
def delete_case(case_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    case = db.query(TestCase).filter(TestCase.id == case_id).first()
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    db.delete(case)
    db.commit()
    return {"ok": True}
