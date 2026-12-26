# POC Technical Spec — macOS Jarvis Workflow Automation

- **Template:** `python_ai_agent`
- **Scope Cap:** 25–35% Vertical Slice (dry-run only; zero system changes)

## Proven In This POC
1. Allowlisted app/URL validation blocking unsafe intents and malformed links.
2. Escaped AppleScript generation for `open_app`, `open_url`, and visible `Mail` draft creation.
3. Human-confirmation gate preventing unapproved outbound emails or destructive file moves.
4. Folder classification rejecting path-traversal filenames (`../`).

## Out of Scope (Reserved for Paid Contract)
- Live macOS Accessibility/Automation/Mail permissions setup on the buyer's machine.
- Connecting buyer's real email/messaging accounts or moving real local folders.

## Acceptance Criteria for This POC
- [x] `python3 -m unittest discover -s tests -v` passes 5/5 tests.
- [x] `python3 demo.py` prints JSON with `side_effects_executed: 0`.
- [x] Zero secrets committed.
