import pytest
from app.domain import run_tool, run_analytics


def test_wonde_primary_tool():
    result = run_tool("attendance_rate", {"enrolledLearners":120,"presentToday":106,"absentToday":14,"riskThresholdPct":85})
    assert isinstance(result, dict)
    assert result


def test_unknown_tool_is_rejected():
    with pytest.raises(ValueError):
        run_tool("unknown-tool", {})


def test_unknown_analytics_is_rejected():
    with pytest.raises(ValueError):
        run_analytics("unknown-action", {})


def test_project_analytics():
    result = run_analytics("cohort-attendance", {"thresholdPct":85,"cohorts":[{"name":"A","enrolled":30,"present":28},{"name":"B","enrolled":25,"present":18}]})
    assert result["atRiskCount"] == 1


def test_wonde_csv_import_preview():
    from fastapi.testclient import TestClient
    from app.main import app
    response = TestClient(app).post("/api/v1/import/learners", files={"file": ("learners.csv", b"studentId,name,yearGroup,guardianEmail\nS-001,Sam Lee,Year 6,parent@example.com\n,Missing ID,Year 5,parent2@example.com\n", "text/csv")})
    assert response.status_code == 200
    payload = response.json()
    assert payload["received"] == 2
    assert payload["accepted"] == 1
    assert payload["rejected"] == 1
