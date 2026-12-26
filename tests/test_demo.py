"""Unit tests for the macOS Jarvis Automation & Safety-Gated Dispatcher POC."""

from __future__ import annotations

import unittest

from demo import dispatch_command, plan_folder_organization


class TestMacOSJarvisPOC(unittest.TestCase):
    def test_allowed_app_generates_safe_applescript(self) -> None:
        res = dispatch_command({"intent": "open_app", "app": "Notes"}, dry_run=True)
        self.assertTrue(res.ok)
        self.assertEqual(res.applescript, 'tell application "Notes" to activate')
        self.assertFalse(res.executed)

    def test_disallowed_app_blocked(self) -> None:
        res = dispatch_command({"intent": "open_app", "app": "UnknownDangerApp"}, dry_run=True)
        self.assertFalse(res.ok)
        self.assertEqual(res.applescript, "")

    def test_email_requires_human_confirmation_and_escapes_quotes(self) -> None:
        res = dispatch_command(
            {
                "intent": "send_email",
                "to": "alice@example.com",
                "subject": 'Project "Alpha"',
                "body": "Hello!",
            },
            dry_run=False,
        )
        self.assertTrue(res.ok)
        self.assertTrue(res.requires_confirmation)
        self.assertFalse(res.executed)
        self.assertIn('Project \\"Alpha\\"', res.applescript)

    def test_folder_organizer_ignores_path_traversal(self) -> None:
        buckets = plan_folder_organization(["../secret.pdf", "report.pdf", "photo.png"])
        self.assertEqual(buckets, {"Documents": ["report.pdf"], "Images": ["photo.png"]})

    def test_non_https_url_rejected(self) -> None:
        res = dispatch_command({"intent": "open_url", "url": "javascript:alert(1)"}, dry_run=True)
        self.assertFalse(res.ok)


if __name__ == "__main__":
    unittest.main()
