# POC Technical Spec — macOS Jarvis Workflow Automation & Safety-Gated Dispatcher (POC)

- **Opportunity:** `#19`
- **Template:** `python_ai_agent`
- **Date:** `2026-12-26`

## Goal (Vertical Slice — 25–35%)
Demonstrate the hardest technical risk cleanly using mock/synthetic data:
1. Strict input/output schema validation (reject malformed tool payloads).
2. Deterministic budget-cap guard (prevent runaway LLM API spend).
3. Structured JSON response trace ready for downstream automation/UI.

## Out of Scope (Reserved for Paid Fixed-Price Contract)
- Real client API keys, live database/vector store ingestion, or PII data.
- Production authentication, multi-tenant rate limiting, cloud hosting, or ongoing monitoring.

## Acceptance Criteria for This POC
- [x] `python3 -m unittest discover -s tests -v` passes 100%.
- [x] `python3 demo.py` emits valid structured JSON.
- [x] Zero secrets committed; `.env.example` contains placeholders only.
