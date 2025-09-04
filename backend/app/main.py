from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .api.v1 import auth, suites, cases, runs, analysis
from fastapi.responses import JSONResponse


app = FastAPI(
    title="TestOps AI Backend",
    version="1.0.0",
    description="REST API for TestOps AI platform",
    openapi_tags=[
        {"name": "auth", "description": "Authentication"},
        {"name": "suites", "description": "Test suites"},
        {"name": "cases", "description": "Test cases"},
        {"name": "runs", "description": "Test runs"},
        {"name": "analysis", "description": "AI analysis"},
    ],
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


app.include_router(auth.router, prefix="/api/v1", tags=["auth"])
app.include_router(suites.router, prefix="/api/v1", tags=["suites"])
app.include_router(cases.router, prefix="/api/v1", tags=["cases"])
app.include_router(runs.router, prefix="/api/v1", tags=["runs"])
app.include_router(analysis.router, prefix="/api/v1", tags=["analysis"])


@app.exception_handler(Exception)
async def all_exception_handler(_, exc: Exception):  # pragma: no cover
    return JSONResponse(status_code=500, content={"detail": str(exc)})

