from .local_model import complete
import json
TRIAL={"id":"SIM-TRIAL-001","criteria":[{"id":"I1","kind":"include","field":"age_years","op":"gte","value":18},{"id":"I2","kind":"include","field":"fictional_marker","op":"eq","value":"alpha"},{"id":"E1","kind":"exclude","field":"fictional_conflict","op":"eq","value":True}]}
def check(rule,record):
    actual=record.get(rule["field"])
    if actual is None:return "unknown"
    if rule["op"]=="gte":
        if not isinstance(actual,(int,float)) or isinstance(actual,bool):return "unknown"
        matched=actual>=rule["value"]
    else:
        if type(actual)!=type(rule["value"]):return "unknown"
        matched=actual==rule["value"]
    passed=matched if rule["kind"]=="include" else not matched
    return "pass" if passed else "fail"
def run(payload):
    record=payload.get("candidate",{})
    if not str(record.get("id","")).startswith("SIM-"):raise ValueError("Synthetic candidate id required")
    evaluations=[{"criterion":r["id"],"result":check(r,record),"evidence_field":r["field"],"evidence_value":record.get(r["field"])} for r in TRIAL["criteria"]]
    statuses=[e["result"] for e in evaluations]
    status="simulated_mismatch" if "fail" in statuses else "needs_review_missing_evidence" if "unknown" in statuses else "simulated_match"
    result={"synthetic":True,"trial":TRIAL["id"],"candidate":record["id"],"status":status,"criteria":evaluations,"qualification":"Fictional screening demonstration, not trial eligibility"}
    if payload.get("use_local_model") is True:
        result["unverified_model_draft"]=complete("Summarize these fictional screening results. Preserve every unknown. Do not decide eligibility. "+json.dumps(result))
    return result
