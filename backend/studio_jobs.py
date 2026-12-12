"""NOVO Studio only. Deterministic canvas validation, no media or provider keys."""

import json
import os
import secrets
import time
from graphlib import CycleError, TopologicalSorter
from uuid import uuid4

from fastapi import Depends, Header, HTTPException
from pydantic import BaseModel, ConfigDict, Field, StrictInt
from sqlalchemy import Column, ForeignKey, Integer, String, Text, update
from sqlalchemy.exc import IntegrityError


class Canvas(BaseModel):
    model_config = ConfigDict(extra="forbid")
    saveReceipt: bool = Field(default=False, strict=True)
    count: StrictInt = Field(ge=1, le=500)
    edges: list[tuple[StrictInt, StrictInt]] = Field(max_length=2000)

    def valid(self):
        graph = TopologicalSorter({i: set() for i in range(self.count)})
        for a, b in self.edges:
            if not (0 <= a < self.count and 0 <= b < self.count):
                raise HTTPException(422, "Invalid edge")
            graph.add(b, a)
        try:
            graph.prepare()
            return True
        except CycleError:
            return False


class Report(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    lease: str = Field(min_length=32, max_length=32)
    acyclic: bool
    receipt: str | None = Field(default=None, pattern=r"^[a-zA-Z0-9_-]{10,128}$")


def register(app, base, engine, get_db, current_user, jwt_secret):
    class Job(base):
        __tablename__ = "studio_canvas_jobs"
        id = Column(String, primary_key=True, default=lambda: uuid4().hex)
        owner = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
        active_owner = Column(Integer, unique=True)
        canvas = Column(Text, nullable=False)
        state = Column(String, default="queued")
        created = Column(Integer, default=time.time_ns)
        expires = Column(Integer, default=0)
        lease = Column(String)

    class Receipt(base):
        __tablename__ = "studio_job_receipts"
        job_id = Column(String, ForeignKey("studio_canvas_jobs.id"), primary_key=True)
        file_id = Column(String, unique=True, nullable=False)

    Job.__table__.create(engine, checkfirst=True)
    Receipt.__table__.create(engine, checkfirst=True)

    def worker(authorization: str = Header("")):
        key = os.getenv("STUDIO_QUEUE_TOKEN", "")
        if (
            len(key) < 32
            or key == jwt_secret
            or not secrets.compare_digest(
                authorization.encode(), ("Bearer " + key).encode()
            )
        ):
            raise HTTPException(403, "Worker unavailable")

    def view(job):
        return {"id": job.id, "state": job.state}

    @app.post("/studio/jobs", status_code=202)
    def submit(canvas: Canvas, user=Depends(current_user), db=Depends(get_db)):
        canvas.valid()  # Reject dangling edges before queuing. Cycles are valid test inputs.
        job = Job(
            owner=user.id,
            active_owner=user.id,
            canvas=canvas.model_dump_json(exclude_defaults=True),
        )
        db.add(job)
        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise HTTPException(409, "Validation already queued")
        return view(job)

    @app.get("/studio/jobs/latest")
    def latest(user=Depends(current_user), db=Depends(get_db)):
        job = (
            db.query(Job).filter_by(owner=user.id).order_by(Job.created.desc()).first()
        )
        if not job:
            return None
        receipt = db.get(Receipt, job.id)
        return {**view(job), **({"receipt": receipt.file_id} if receipt else {})}

    @app.post("/studio/claim", dependencies=[Depends(worker)])
    def claim(db=Depends(get_db)):
        now = int(time.time())
        ready = (Job.active_owner.isnot(None)) & (Job.expires <= now)
        first = (
            db.query(Job.id)
            .filter(ready)
            .order_by(Job.created)
            .limit(1)
            .scalar_subquery()
        )
        row = db.execute(
            update(Job)
            .where(Job.id == first, ready)
            .values(state="running", expires=now + 60, lease=uuid4().hex)
            .returning(Job.id, Job.canvas, Job.lease)
            .execution_options(synchronize_session=False)
        ).first()
        db.commit()
        if row:
            return {
                "id": row.id,
                "task": "validate_canvas_v1",
                "canvas": json.loads(row.canvas),
                "lease": row.lease,
            }

    @app.post("/studio/jobs/{job_id}/result", dependencies=[Depends(worker)])
    def finish(job_id: str, report: Report, db=Depends(get_db)):
        match = db.query(Job).filter_by(id=job_id, state="running", lease=report.lease)
        job = match.first()
        if not job:
            raise HTTPException(409, "Stale lease")
        canvas = Canvas.model_validate_json(job.canvas)
        if canvas.saveReceipt != bool(report.receipt):
            raise HTTPException(422, "Receipt preference mismatch")
        if canvas.valid() != report.acyclic:
            raise HTTPException(422, "Incorrect result")
        state = "valid" if report.acyclic else "cycle"
        if not match.filter(Job.expires > int(time.time())).update(
            {"state": state, "lease": None, "active_owner": None},
            synchronize_session=False,
        ):
            raise HTTPException(409, "Stale lease")
        if report.receipt:
            db.add(Receipt(job_id=job_id, file_id=report.receipt))
        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise HTTPException(409, "Receipt already associated")
        return {"id": job_id, "state": state}
