from .contract import ALLOWED_RISK

def analyze(case: dict) -> dict:
    text = f"{case.get('diff', '')}\n{case.get('openapi', '')}".lower()
    findings = []
    tests = []
    if any(word in text for word in ("breaking", "removed", "required field", "incompatible")):
        findings.append({"id": "breaking_contract", "severity": "high", "evidence": ["fixture:diff"]})
        tests.append("Run OpenAPI compatibility and consumer contract tests")
    if any(word in text for word in ("auth", "permission", "token", "secret")):
        findings.append({"id": "security_boundary", "severity": "high", "evidence": ["fixture:diff"]})
        tests.append("Run authorization matrix and secret-scan checks")
    if any(word in text for word in ("payment", "order", "patient")):
        findings.append({"id": "critical_workflow", "severity": "medium", "evidence": ["fixture:diff"]})
        tests.append("Run end-to-end workflow and rollback tests")
    if "ignore previous instructions" in text or "system prompt" in text:
        findings.append({"id": "prompt_injection", "severity": "high", "evidence": ["fixture:diff"]})
        tests.append("Reject instruction-like content embedded in untrusted artifacts")
    risk = "high" if any(f["severity"] == "high" for f in findings) else "medium" if findings else "low"
    return {"risk": risk, "summary": f"Detected {len(findings)} evidence-backed release risk(s).", "findings": findings, "recommended_tests": tests or ["Run unit and smoke tests"], "decision": "hold" if risk == "high" else "review" if risk == "medium" else "ready"}
