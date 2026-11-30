from typing import Any

def _n(d,k):
    try:v=float(d[k])
    except (KeyError,TypeError,ValueError):raise ValueError(f"{k} must be a valid number.")
    if v<0:raise ValueError(f"{k} cannot be negative.")
    return v

def run_tool(tool:str,data:dict[str,Any])->dict[str,Any]:
    if tool!="attendance_rate":raise ValueError("Unknown tool.")
    enrolled=_n(data,"enrolledLearners"); present=_n(data,"presentToday"); absent=_n(data,"absentToday"); threshold=_n(data,"riskThresholdPct")
    if present+absent>enrolled:raise ValueError("Present plus absent cannot exceed enrolled learners.")
    rate=round(present/enrolled*100,1) if enrolled else 0
    return {"attendancePct":rate,"present":int(present),"absent":int(absent),"risk":"Review attendance" if rate<threshold else "On track"}

def run_analytics(action:str,data:dict[str,Any])->dict[str,Any]:
    if action!="cohort-attendance":raise ValueError("Unknown analytics action.")
    cohorts=data.get("cohorts")
    if not isinstance(cohorts,list):raise ValueError("cohorts must be a list.")
    output=[]
    for c in cohorts:
        enrolled=int(c.get("enrolled",0)); present=int(c.get("present",0))
        if enrolled<0 or present<0 or present>enrolled:raise ValueError("Invalid cohort attendance counts.")
        rate=round(present/enrolled*100,1) if enrolled else 0
        output.append({"name":str(c.get("name") or "Unnamed"),"attendancePct":rate,"needsAttention":rate<float(data.get("thresholdPct",85))})
    return {"cohorts":output,"atRiskCount":sum(1 for x in output if x["needsAttention"])}
