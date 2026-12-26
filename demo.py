"""Runnable macOS Jarvis Automation & Safety-Gated Dispatcher POC (Python 3.9+ stdlib).

Demonstrates a 25–35% vertical slice:
- Allowlisted intent routing (open_app, open_url, draft_email, organize_folder)
- Safe AppleScript generation with proper string escaping (no shell injection)
- Human-confirmation gate before sending emails/messages or moving files
- Dry-run execution trace returning structured JSON (zero side effects in demo/tests)
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Any, Dict, List

ALLOWED_APPS = ("Safari", "Mail", "Notes", "Finder", "Calendar", "Visual Studio Code", "Terminal")

CATEGORY_MAP: Dict[str, str] = {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".csv": "Spreadsheets",
    ".xlsx": "Spreadsheets",
    ".png": "Images",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".zip": "Archives",
}


def _escape_applescript(value: str) -> str:
    return (value or "").replace("\\", "\\\\").replace('"', '\\"')


@dataclass
class DispatchResult:
    ok: bool
    intent: str
    requires_confirmation: bool
    executed: bool
    applescript: str
    plan: Dict[str, Any]
    errors: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "ok": self.ok,
            "intent": self.intent,
            "requires_confirmation": self.requires_confirmation,
            "executed": self.executed,
            "applescript": self.applescript,
            "plan": self.plan,
            "errors": self.errors,
        }


def plan_folder_organization(filenames: List[str]) -> Dict[str, List[str]]:
    """Classify sample filenames into target folders safely without touching disk."""
    buckets: Dict[str, List[str]] = {}
    for name in filenames:
        clean = str(name or "").strip()
        if not clean or "/" in clean or ".." in clean:
            continue
        dot = clean.rfind(".")
        ext = clean[dot:].lower() if dot != -1 else ""
        folder = CATEGORY_MAP.get(ext, "Other")
        buckets.setdefault(folder, []).append(clean)
    return buckets


def dispatch_command(command: Dict[str, Any], dry_run: bool = True) -> DispatchResult:
    """Validate and translate a structured Jarvis command into safe macOS AppleScript."""
    intent = str(command.get("intent") or "").strip()

    if intent == "open_app":
        app = str(command.get("app") or "").strip()
        if app not in ALLOWED_APPS:
            return DispatchResult(
                ok=False,
                intent=intent,
                requires_confirmation=False,
                executed=False,
                applescript="",
                plan={},
                errors=["App '%s' is not in the allowlist." % app],
            )
        script = 'tell application "%s" to activate' % _escape_applescript(app)
        return DispatchResult(
            ok=True,
            intent=intent,
            requires_confirmation=False,
            executed=False if dry_run else True,
            applescript=script,
            plan={"app": app, "dry_run": dry_run},
        )

    if intent == "open_url":
        url = str(command.get("url") or "").strip()
        if not re.match(r"^https://[A-Za-z0-9.\-]+(?:/.*)?$", url):
            return DispatchResult(
                ok=False,
                intent=intent,
                requires_confirmation=False,
                executed=False,
                applescript="",
                plan={},
                errors=["Only valid https:// URLs are permitted."],
            )
        script = 'open location "%s"' % _escape_applescript(url)
        return DispatchResult(
            ok=True,
            intent=intent,
            requires_confirmation=False,
            executed=False if dry_run else True,
            applescript=script,
            plan={"url": url, "dry_run": dry_run},
        )

    if intent == "send_email":
        recipient = str(command.get("to") or "").strip()
        subject = str(command.get("subject") or "").strip()
        body = str(command.get("body") or "").strip()
        if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", recipient):
            return DispatchResult(
                ok=False,
                intent=intent,
                requires_confirmation=True,
                executed=False,
                applescript="",
                plan={},
                errors=["Invalid recipient email address."],
            )
        script = (
            'tell application "Mail"\n'
            '  set newMsg to make new outgoing message with properties '
            '{subject:"%s", content:"%s", visible:true}\n'
            '  tell newMsg to make new to recipient at end of to recipients '
            'with properties {address:"%s"}\n'
            'end tell'
            % (
                _escape_applescript(subject),
                _escape_applescript(body),
                _escape_applescript(recipient),
            )
        )
        # Outbound emails always require human confirmation before sending.
        return DispatchResult(
            ok=True,
            intent=intent,
            requires_confirmation=True,
            executed=False,
            applescript=script,
            plan={"to": recipient, "subject": subject, "mode": "draft_visible_awaiting_approval"},
        )

    if intent == "organize_folder":
        files = command.get("files") or []
        if not isinstance(files, list):
            return DispatchResult(
                ok=False,
                intent=intent,
                requires_confirmation=True,
                executed=False,
                applescript="",
                plan={},
                errors=["'files' must be a list of filenames."],
            )
        moves = plan_folder_organization(files)
        return DispatchResult(
            ok=True,
            intent=intent,
            requires_confirmation=True,
            executed=False,
            applescript='-- Dry-run preview generated; apply via Finder/osascript after user approval',
            plan={"target_buckets": moves, "dry_run": dry_run},
        )

    return DispatchResult(
        ok=False,
        intent=intent,
        requires_confirmation=False,
        executed=False,
        applescript="",
        plan={},
        errors=["Unsupported intent: '%s'." % intent],
    )


def main() -> int:
    samples = [
        {"intent": "open_app", "app": "Notes"},
        {"intent": "open_url", "url": "https://example.com/dashboard"},
        {
            "intent": "send_email",
            "to": "client@example.com",
            "subject": "Weekly Report",
            "body": "Attached is the summary PDF.",
        },
        {
            "intent": "organize_folder",
            "files": ["invoice_2026.pdf", "budget.xlsx", "screenshot.png", "notes.txt"],
        },
    ]
    output = {
        "poc": "macos-jarvis-automation",
        "dry_run": True,
        "side_effects_executed": 0,
        "dispatched": [dispatch_command(cmd, dry_run=True).to_dict() for cmd in samples],
    }
    print(json.dumps(output, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
