# Wonde domain tool

Attendance rate: Calculate attendance and flag learner cohorts that need attention.

Endpoint: `POST /api/tools/execute` with `{"tool": "attendance_rate", "input": {"enrolledLearners": 120, "presentToday": 106, "absentToday": 14, "riskThresholdPct": 85}}`. Authenticated workspace token required.
