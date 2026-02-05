from __future__ import annotations

import json
import uuid
from fastapi import APIRouter, Header, HTTPException
from sqlalchemy.exc import IntegrityError

from app.core.logging import get_logger
from app.core.db import SessionLocal
from app.db.models import Run
from app.models.run import RunIn, RunOut, now_utc

router = APIRouter()
logger = get_logger()

@router.post("/runs", response_model=RunOut, status_code=201)
def create_run(payload: RunIn, x_request_id: str | None = Header(default=None)):
    request_id = x_request_id or str(uuid.uuid4())
    run_id = f"RUN-{uuid.uuid4().hex[:10]}"
    now = now_utc()

    db = SessionLocal()
    try:
        run = Run(
            run_id=run_id,
            request_id=request_id,
            workflow=payload.workflow,
            status="queued",
            input_json=json.dumps(payload.input, ensure_ascii=False),
            created_at=now,
            updated_at=now,
        )
        db.add(run)
        db.commit()

        logger.info("request_id=%s action=create_run result=created run_id=%s workflow=%s status=%s",
                    request_id, run_id, payload.workflow, run.status)

        return RunOut(
            run_id=run.run_id,
            request_id=run.request_id,
            workflow=run.workflow,
            status=run.status,
            created_at=run.created_at,
            updated_at=run.updated_at,
        )

    except IntegrityError:
        db.rollback()
        existing = db.query(Run).filter(Run.request_id == request_id).first()
        logger.info("request_id=%s action=create_run result=deduplicated run_id=%s workflow=%s status=%s",
                    request_id, existing.run_id, existing.workflow, existing.status)
        return RunOut(
            run_id=existing.run_id,
            request_id=existing.request_id,
            workflow=existing.workflow,
            status=existing.status,
            created_at=existing.created_at,
            updated_at=existing.updated_at,
        )
    finally:
        db.close()

@router.get("/runs/{run_id}", response_model=RunOut)
def get_run(run_id: str):
    db = SessionLocal()
    try:
        run = db.query(Run).filter(Run.run_id == run_id).first()
        if not run:
            raise HTTPException(status_code=404, detail="Run not found")
        return RunOut(
            run_id=run.run_id,
            request_id=run.request_id,
            workflow=run.workflow,
            status=run.status,
            created_at=run.created_at,
            updated_at=run.updated_at,
        )
    finally:
        db.close()
