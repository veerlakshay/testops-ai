from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, EmailStr, Field


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    email: EmailStr
    role: str

    class Config:
        from_attributes = True


class SuiteBase(BaseModel):
    name: str
    type: str


class SuiteCreate(SuiteBase):
    pass


class SuiteOut(SuiteBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class CaseBase(BaseModel):
    suite_id: int
    name: str
    tags: List[str] = Field(default_factory=list)
    owner: str = ""


class CaseCreate(CaseBase):
    pass


class CaseOut(CaseBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class RunCreate(BaseModel):
    suite_id: int
    case_filters: Optional[List[str]] = None


class RunOut(BaseModel):
    id: int
    suite_id: Optional[int]
    status: str
    started_at: Optional[datetime]
    finished_at: Optional[datetime]
    duration_ms: Optional[int]

    class Config:
        from_attributes = True


class ResultOut(BaseModel):
    id: int
    run_id: int
    case_id: Optional[int]
    status: str
    duration_ms: Optional[int]
    raw_log_path: str
    created_at: datetime

    class Config:
        from_attributes = True


class AnalysisCreate(BaseModel):
    result_id: int
    raw_text: str


class AnalysisOut(BaseModel):
    id: int
    result_id: int
    probable_cause: str
    severity: str
    suggested_fix: str
    confidence: float
    model: str
    created_at: datetime

    class Config:
        from_attributes = True

