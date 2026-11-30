from __future__ import annotations
from typing import Any
from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel, ConfigDict, Field
from app.domain import run_tool, run_analytics

APP_NAME = "Wonde Python Service"
app = FastAPI(title=APP_NAME, version="1.0.0", description='School attendance analytics, cohort reporting, and validated CSV learner imports.')

class ExecuteRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    tool: str = Field(min_length=1, max_length=80)
    input: dict[str, Any] = Field(default_factory=dict)

class AnalyticsRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    data: dict[str, Any] = Field(default_factory=dict)

@app.get("/health")
def health():
    return {"status": "ok", "service": APP_NAME}

@app.get("/api/v1/capabilities")
def capabilities():
    return {"service": APP_NAME, "tool": "attendance_rate", "analytics": "project-specific"}

@app.post("/api/v1/tools/execute")
def execute_tool(request: ExecuteRequest):
    try:
        return {"tool": request.tool, "result": run_tool(request.tool, request.input)}
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

@app.post("/api/v1/analytics/{action}")
def analytics(action: str, request: AnalyticsRequest):
    try:
        return {"action": action, "result": run_analytics(action, request.data)}
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.post("/api/v1/import/learners")
async def import_learners(file: UploadFile = File(...)):
    import csv, io
    filename = (file.filename or "").lower()
    if not filename.endswith(".csv"):
        raise HTTPException(status_code=415, detail="Upload a CSV file.")
    content = await file.read(5 * 1024 * 1024 + 1)
    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="CSV file exceeds 5 MB.")
    try:
        rows = list(csv.DictReader(io.StringIO(content.decode("utf-8-sig"))))
    except (UnicodeDecodeError, csv.Error) as exc:
        raise HTTPException(status_code=422, detail="Could not parse the CSV file.") from exc
    if not rows:
        raise HTTPException(status_code=422, detail="CSV contains no learner rows.")
    normalized = []
    errors = []
    for index, row in enumerate(rows, start=2):
        student_id = (row.get("studentId") or row.get("student_id") or "").strip()
        full_name = (row.get("name") or row.get("full_name") or "").strip()
        if not student_id or not full_name:
            errors.append({"row": index, "error": "studentId and name are required"})
            continue
        normalized.append({"studentId": student_id, "name": full_name, "yearGroup": (row.get("yearGroup") or row.get("year_group") or "").strip(), "guardianEmail": (row.get("guardianEmail") or row.get("guardian_email") or "").strip()})
    return {"received": len(rows), "accepted": len(normalized), "rejected": len(errors), "learners": normalized, "errors": errors, "note": "Preview only. Review the import before saving into a live school information system."}


class LearnerCsvPreviewRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    csvText: str = Field(min_length=1, max_length=5_000_000)

@app.post("/api/v1/import/learners/preview")
def preview_learners_csv(request: LearnerCsvPreviewRequest):
    import csv, io
    try:
        rows = list(csv.DictReader(io.StringIO(request.csvText)))
    except csv.Error as exc:
        raise HTTPException(status_code=422, detail="Could not parse the CSV file.") from exc
    if not rows:
        raise HTTPException(status_code=422, detail="CSV contains no learner rows.")
    normalized, errors = [], []
    for index, row in enumerate(rows, start=2):
        student_id = (row.get("studentId") or row.get("student_id") or "").strip()
        full_name = (row.get("name") or row.get("full_name") or "").strip()
        if not student_id or not full_name:
            errors.append({"row": index, "error": "studentId and name are required"})
            continue
        normalized.append({"studentId": student_id, "name": full_name, "yearGroup": (row.get("yearGroup") or row.get("year_group") or "").strip(), "guardianEmail": (row.get("guardianEmail") or row.get("guardian_email") or "").strip()})
    return {"result": {"received": len(rows), "accepted": len(normalized), "rejected": len(errors), "learners": normalized, "errors": errors, "note": "Preview only. Review and approve records before saving into a live school information system."}}
