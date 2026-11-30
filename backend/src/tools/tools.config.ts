export const tools = [
  { key: "learner_csv_preview", name: "Preview learner CSV import", description: "Validate and normalize a school learner CSV before an administrator approves it.", fields: [ { key: "csvText", label: "CSV text (studentId,name,yearGroup,guardianEmail)", type: "text", default: "studentId,name,yearGroup,guardianEmail\nS-001,Sam Lee,Year 6,parent@example.com" } ] },
  {
    "key": "attendance_rate",
    "name": "Attendance rate",
    "description": "Calculate attendance and flag learner cohorts that need attention.",
    "fields": [
      {
        "key": "enrolledLearners",
        "label": "Enrolled learners",
        "type": "number",
        "default": 120
      },
      {
        "key": "presentToday",
        "label": "Present today",
        "type": "number",
        "default": 106
      },
      {
        "key": "absentToday",
        "label": "Absent today",
        "type": "number",
        "default": 14
      },
      {
        "key": "riskThresholdPct",
        "label": "Risk threshold (%)",
        "type": "number",
        "default": 85
      }
    ]
  }
] as const;
