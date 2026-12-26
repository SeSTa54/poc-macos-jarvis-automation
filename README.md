# macOS Jarvis Workflow Automation & Safety-Gated Dispatcher (POC)

A focused **25–35% vertical-slice proof of concept** showing how to configure a **safe, reliable macOS Jarvis automation layer** — with allowlisted commands, AppleScript generation, dry-run previews, and confirmation gates before sending emails/messages or moving files.

```mermaid
flowchart LR
    C["Jarvis Intent JSON"] --> V["Allowlist & URL/Path Validator"]
    V -->|open_app / open_url| A["Escaped AppleScript Generator"]
    V -->|send_email / organize_folder| G["Human Confirmation Gate (dry_run=true)"]
    A --> O["Structured Execution Trace"]
    G --> O
```

## What This POC Proves
- **Zero shell injection & allowlist control:** Only approved macOS apps and `https://` URLs pass validation.
- **Outbound safety gate:** Email requests open a **visible Mail draft** requiring user confirmation (`executed: false`).
- **Safe folder organizer:** Classifies documents/spreadsheets/images/archives while blocking path traversal (`../`).
- **Deterministic tests:** Zero external dependencies (Python 3.9+ stdlib).

## Quickstart
```bash
python3 -m unittest discover -s tests -v
python3 demo.py
```

## Paid Production Roadmap (Fixed-Price)
- **Milestone 1:** Configure live Jarvis commands, macOS Accessibility / Automation / Full Disk Access permissions checklist, and approved app/folder rules.
- **Milestone 2:** Wire Mail/Messages/Finder AppleScripts + Shortcuts integration, error logging, and a concise user & maintenance guide.
