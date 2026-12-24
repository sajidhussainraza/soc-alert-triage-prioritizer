"""SOC alert triage prioritisation."""
SEVERITY = {"critical": 40, "high": 30, "medium": 18, "low": 8}
ACTIONS = {"P1": "page_on_call_and_contain", "P2": "investigate_now",
           "P3": "investigate_this_shift", "P4": "queue_for_review"}

def priority_for(score):
    if score >= 75: return "P1"
    if score >= 55: return "P2"
    if score >= 35: return "P3"
    return "P4"

def score_alert(a):
    sev = SEVERITY.get(str(a.get("severity", "low")).lower(), 8)
    confidence = max(0, min(100, a.get("confidence", 50))) / 100 * 25
    criticality = max(1, min(5, a.get("asset_criticality", 1))) / 5 * 25
    age_bonus = min(10, a.get("age_minutes", 0) / 60)
    score = round(sev + confidence + criticality + age_bonus, 1)
    priority = priority_for(score)
    return {"id": a.get("id", ""), "title": a.get("title", ""),
            "severity": a.get("severity", ""), "score": score,
            "priority": priority, "recommended_action": ACTIONS[priority]}

def analyze(data):
    alerts = data.get("alerts", []) if isinstance(data, dict) else data
    queue = sorted((score_alert(a) for a in alerts), key=lambda x: -x["score"])
    counts = {p: sum(1 for a in queue if a["priority"] == p) for p in ("P1", "P2", "P3", "P4")}
    return {"total_alerts": len(queue), "counts_by_priority": counts,
            "work_first": queue[0]["id"] if queue else None, "queue": queue}
