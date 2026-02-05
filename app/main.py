from __future__ import annotations

from fastapi import FastAPI
from app.core.config import APP_NAME, ENV
from app.core.logging import get_logger
from app.core.db import engine
from app.db.models import Base
from app.api import runs

logger = get_logger()

app = FastAPI(title=APP_NAME)

@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)
    logger.info("action=startup env=%s status=ok", ENV)

@app.get("/health")
def health():
    return {"status": "ok", "env": ENV}

app.include_router(runs.router)
