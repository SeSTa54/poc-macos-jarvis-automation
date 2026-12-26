# macOS Jarvis Workflow Automation & Safety-Gated Dispatcher (POC) — Runnable AI Agent / MCP POC

> **Opportunity ID:** `#19` | **Slug:** `macos-jarvis-automation` | **Created:** `2026-12-26`  
> **Scope:** 25–35% vertical-slice proof of concept using synthetic sample inputs (zero client secrets).

## Overview
Vertical-slice macOS automation POC showing allowlisted command routing (open apps/URLs/files, Mail draft generation, safe folder organization), dry-run confirmation before sending emails/messages, AppleScript snippet generation, and unit tests.

```mermaid
flowchart LR
    A["Input Request"] --> B["Schema Validator"]
    B --> C["Budget-Capped Tool Router"]
    C --> D["Structured JSON Output"]
    C --> E["Fallback / Error Guard"]
```

## Quickstart (Zero External Dependencies)
```bash
python3 -m unittest discover -s tests -v
python3 demo.py
```

## Buyer Assets
- Visual scope & proof card: `DEMO_PREVIEW.html`
- 45-second walkthrough script: `LOOM_SCRIPT.md`
- Detailed boundary spec: `SPEC.md`

## Paid Production Roadmap
- **Milestone 1:** Wire live LLM provider (OpenAI / Gemini / Claude / local) + real API/RAG data source.
- **Milestone 2:** Add auth, rate limits, Docker Compose deploy, full acceptance tests, and handoff video.
