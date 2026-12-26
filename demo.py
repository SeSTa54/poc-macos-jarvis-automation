"""Runnable vertical-slice AI Agent / MCP tool-router POC (Python 3.9+ stdlib)."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class BudgetGuard:
    """Hard call cap preventing runaway LLM/tool API costs."""

    max_calls: int = 5
    used_calls: int = 0

    def consume(self) -> None:
        if self.used_calls >= self.max_calls:
            raise RuntimeError("Daily budget cap reached (%d calls)." % self.max_calls)
        self.used_calls += 1


@dataclass
class AgentResult:
    ok: bool
    tool_used: str
    output: Dict[str, Any]
    budget_used: int
    errors: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "ok": self.ok,
            "tool_used": self.tool_used,
            "output": self.output,
            "budget_used": self.budget_used,
            "errors": self.errors,
        }


def validate_request(payload: Dict[str, Any]) -> List[str]:
    """Validate inbound agent request schema strictly before invoking any tool."""
    errors: List[str] = []
    if not isinstance(payload, dict):
        return ["Payload must be a JSON object."]
    task = str(payload.get("task") or "").strip()
    if not task:
        errors.append("Missing required non-empty field: 'task'.")
    action = str(payload.get("action") or "").strip()
    if action not in ("summarize", "extract_fields", "route_ticket"):
        errors.append("Unsupported 'action'. Allowed: summarize, extract_fields, route_ticket.")
    return errors


def run_agent_slice(payload: Dict[str, Any], guard: BudgetGuard) -> AgentResult:
    """Execute one deterministic synthetic tool call with schema + budget guards."""
    errors = validate_request(payload)
    if errors:
        return AgentResult(
            ok=False,
            tool_used="schema_validator",
            output={},
            budget_used=guard.used_calls,
            errors=errors,
        )

    guard.consume()
    action = payload["action"]
    task = payload["task"].strip()

    if action == "extract_fields":
        out = {
            "summary": task[:120],
            "entities": [w.strip(".,!?") for w in task.split() if len(w) > 5][:5],
            "confidence": 0.92,
        }
    elif action == "route_ticket":
        priority = "high" if any(k in task.lower() for k in ("urgent", "outage", "broken")) else "normal"
        out = {"queue": "engineering", "priority": priority, "reason": task[:100]}
    else:
        out = {"summary": task[:140], "mode": "synthetic_demo"}

    return AgentResult(
        ok=True,
        tool_used=action,
        output=out,
        budget_used=guard.used_calls,
    )


def main() -> int:
    guard = BudgetGuard(max_calls=5)
    samples = [
        {"action": "extract_fields", "task": "Automate incoming customer onboarding webhook payloads reliably."},
        {"action": "route_ticket", "task": "Urgent API outage affecting checkout confirmation callbacks."},
    ]
    results = [run_agent_slice(item, guard).to_dict() for item in samples]
    print(json.dumps({"poc": "macos-jarvis-automation", "results": results}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
