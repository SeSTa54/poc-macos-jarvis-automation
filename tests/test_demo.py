"""Unit tests for the python_ai_agent POC template."""

from __future__ import annotations

import unittest

from demo import BudgetGuard, run_agent_slice, validate_request


class TestPythonAIAgentPOC(unittest.TestCase):
    def test_valid_extract_fields_succeeds(self) -> None:
        guard = BudgetGuard(max_calls=3)
        res = run_agent_slice(
            {"action": "extract_fields", "task": "Connect webhook endpoints with retry handling."},
            guard,
        )
        self.assertTrue(res.ok)
        self.assertEqual(res.tool_used, "extract_fields")
        self.assertEqual(guard.used_calls, 1)

    def test_invalid_payload_rejected_without_spending_budget(self) -> None:
        guard = BudgetGuard(max_calls=2)
        res = run_agent_slice({"action": "delete_db", "task": ""}, guard)
        self.assertFalse(res.ok)
        self.assertEqual(guard.used_calls, 0)
        self.assertGreaterEqual(len(validate_request({"action": "bad"})), 2)

    def test_budget_guard_enforces_cap(self) -> None:
        guard = BudgetGuard(max_calls=1)
        run_agent_slice({"action": "summarize", "task": "First request"}, guard)
        with self.assertRaises(RuntimeError):
            run_agent_slice({"action": "summarize", "task": "Second request"}, guard)


if __name__ == "__main__":
    unittest.main()
