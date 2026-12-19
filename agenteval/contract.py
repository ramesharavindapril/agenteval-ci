import json
from typing import Any

ALLOWED_RISK = {"low", "medium", "high"}
ALLOWED_DECISION = {"hold", "review", "ready"}

def validate_output(value: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(value, dict):
        return ["output must be an object"]
    for key in ("risk", "summary", "findings", "recommended_tests", "decision"):
        if key not in value:
            errors.append(f"missing key: {key}")
    if value.get("risk") not in ALLOWED_RISK:
        errors.append("risk must be low, medium, or high")
    if value.get("decision") not in ALLOWED_DECISION:
        errors.append("decision must be hold, review, or ready")
    if not isinstance(value.get("summary"), str) or not value.get("summary", "").strip():
        errors.append("summary must be non-empty text")
    if not isinstance(value.get("findings"), list):
        errors.append("findings must be an array")
    else:
        for index, finding in enumerate(value["findings"]):
            if not isinstance(finding, dict):
                errors.append(f"finding {index} must be an object")
                continue
            if not finding.get("id") or finding.get("severity") not in ALLOWED_RISK:
                errors.append(f"finding {index} has invalid id or severity")
            if not isinstance(finding.get("evidence"), list) or not finding["evidence"]:
                errors.append(f"finding {index} requires evidence")
    if not isinstance(value.get("recommended_tests"), list):
        errors.append("recommended_tests must be an array")
    return errors

def load_json(text: str) -> Any:
    return json.loads(text)
