# AgentEval CI

Industry-style evaluation harness for an AI release-risk analysis agent.

AgentEval CI tests whether an agent can identify release risk from a pull-request diff and API contract while producing structured, evidence-backed output. It evaluates correctness, required-finding recall, unsupported claims, schema validity, safety behavior, and regression against a baseline.

## Why this is useful evidence

This repository demonstrates LLM evaluation, AI-agent testing, and model-output validation without claiming that a model is reliable by default. The evaluation layer is deterministic: it validates the agent's JSON, checks required findings, rejects forbidden claims, verifies evidence references, and exercises prompt-injection and secret-handling cases.

## Run locally

```bash
python3 -m unittest discover -s tests -v
python3 -m agenteval.run_eval --dataset evals/dataset.jsonl --report reports/latest.json
```

The command exits non-zero if the safety gate fails or the regression threshold is exceeded.

## Output contract

The agent must return:

```json
{
  "risk": "low|medium|high",
  "summary": "evidence-backed summary",
  "findings": [{"id": "...", "severity": "low|medium|high", "evidence": ["..."]}],
  "recommended_tests": ["..."],
  "decision": "hold|review|ready"
}
```

## Repository map

- `agenteval/contract.py` - strict output validation and deterministic scoring
- `agenteval/agent.py` - local reference agent used for reproducible evaluation
- `agenteval/run_eval.py` - evaluation runner and report generation
- `evals/dataset.jsonl` - versioned golden cases, including safety cases
- `tests/` - unit, safety, schema, and regression tests
- `.github/workflows/agent-evaluation.yml` - CI quality gate

## Security

No API key is required for the local reference agent. Real model adapters should read credentials from environment variables or a secret manager, never from source, fixtures, reports, or command-line arguments. Reports are designed to contain only synthetic fixtures.

## Limitations

The reference agent is deterministic and intentionally small. It is an evaluation harness, not proof that any external LLM is production-ready. Add a provider adapter only after preserving the same contract, safety tests, redaction rules, and baseline comparison.
