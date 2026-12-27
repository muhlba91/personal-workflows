"""Tests of scripts/cross-review.sh with stand-in reviewer commands."""

import json
import os
import signal
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts/cross-review.sh"
STAND_IN = """#!/usr/bin/env bash
printf '%s\\n' "$@" >"${STUB_DIR}/args"
cat >"${STUB_DIR}/stdin"
printf '%s' "${STUB_REPLY}"
printf '%s' "${STUB_LOG:-}" >&2
if [[ -n ${STUB_SLEEP:-} ]]; then exec sleep "${STUB_SLEEP}"; fi
exit "${STUB_STATUS:-0}"
"""
AGY = {"status": "SUCCESS", "conversation_id": "c-1", "response": "fine"}
CLAUDE = {"is_error": False, "session_id": "s-1", "result": "fine"}


class TestCrossReview(unittest.TestCase):
    """Tests of the transport script."""

    def setUp(self):
        """Create the stand-in commands and a message."""
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name in ("agy", "claude"):
            (self.root / name).write_text(STAND_IN)
            (self.root / name).chmod(0o755)
        self.message = self.root / "message.md"
        self.message.write_text("- review this\n")
        self.exchange = self.root / "exchange"

    def environment(self, reviewer, reply, **extra):
        """Return the environment of one call of the script.

        reviewer: the value of REVIEWER
        reply: what the stand-in prints, as text or as a JSON value
        extra: more variables"""
        return {
            **os.environ,
            "PATH": f"{self.root}{os.pathsep}{os.environ['PATH']}",
            "STUB_DIR": str(self.root),
            "STUB_REPLY": reply if isinstance(reply, str) else json.dumps(reply),
            "REVIEWER": reviewer,
            "REVIEWER_MODEL": "m-1",
            **extra,
        }

    def call(self, reviewer, reply, **extra):
        """Run the script and return the completed process.

        reviewer: the value of REVIEWER
        reply: what the stand-in prints, as text or as a JSON value
        extra: more variables"""
        return subprocess.run(
            [SCRIPT, self.message, self.exchange],
            env=self.environment(reviewer, reply, **extra),
            capture_output=True,
            text=True,
            check=False,
        )

    def args(self):
        """Return the arguments the stand-in got."""
        return (self.root / "args").read_text().splitlines()

    def test_sends_message_on_stdin_and_prints_reply(self):
        for reviewer, reply in (("agy", AGY), ("claude", CLAUDE)):
            with self.subTest(reviewer):
                self.exchange = self.root / f"exchange-{reviewer}"
                result = self.call(reviewer, reply)
                self.assertEqual((result.returncode, result.stdout), (0, "fine\n"))
                self.assertEqual((self.root / "stdin").read_text(), "- review this\n")
                self.assertEqual(
                    (self.exchange / "message-1.md").read_text(), "- review this\n"
                )

    def test_resumes_the_conversation(self):
        cases = (("agy", AGY, "--conversation", "c-1"),)
        cases += (("claude", CLAUDE, "--resume", "s-1"),)
        for reviewer, reply, flag, conversation in cases:
            with self.subTest(reviewer):
                self.exchange = self.root / f"exchange-{reviewer}"
                self.call(reviewer, reply)
                self.assertNotIn(flag, self.args())
                self.call(reviewer, reply)
                args = self.args()
                self.assertEqual(args[args.index(flag) + 1], conversation)
                self.assertTrue((self.exchange / "reply-2.json").exists())

    def test_claude_denies_by_default(self):
        self.call("claude", CLAUDE)
        args = self.args()
        self.assertEqual(args[args.index("--permission-mode") + 1], "manual")

    def test_passes_the_model(self):
        for reviewer, reply in (("agy", AGY), ("claude", CLAUDE)):
            with self.subTest(reviewer):
                self.exchange = self.root / f"exchange-{reviewer}"
                self.call(reviewer, reply)
                args = self.args()
                self.assertEqual(args[args.index("--model") + 1], "m-1")

    def test_requires_a_model(self):
        result = self.call("claude", CLAUDE, REVIEWER_MODEL="")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.root / "args").exists())

    def test_prints_earlier_results_first(self):
        reply = {**CLAUDE, "earlier_results": ["first"]}
        self.assertEqual(self.call("claude", reply).stdout, "first\n\nfine\n")

    def test_prints_denied_tools(self):
        denial = {"tool_name": "Write", "tool_input": {"file_path": "a"}}
        result = self.call("claude", {**CLAUDE, "permission_denials": [denial]})
        self.assertIn('denied: Write {"file_path":"a"}', result.stderr)

    def test_fails_without_a_usable_reply(self):
        cases = {
            "exit status": ("claude", CLAUDE, {"STUB_STATUS": "1"}),
            "claude error": ("claude", {**CLAUDE, "is_error": True}, {}),
            "agy error": ("agy", {**AGY, "status": "ERROR"}, {}),
            "empty claude reply": ("claude", {**CLAUDE, "result": ""}, {}),
            "empty agy reply": ("agy", {**AGY, "response": ""}, {}),
            "no output": ("agy", "", {}),
            "no id": ("claude", {"is_error": False, "result": "fine"}, {}),
            "stopped subagents": (
                "claude",
                CLAUDE,
                {"STUB_LOG": "Background tasks still running: x\n"},
            ),
        }
        for name, (reviewer, reply, extra) in cases.items():
            with self.subTest(name):
                self.exchange = self.root / name
                result = self.call(reviewer, reply, **extra)
                self.assertEqual((result.returncode, result.stdout), (1, ""))
                self.assertFalse((self.exchange / "lock").exists())

    def test_keeps_the_conversation_of_a_failed_call(self):
        self.call("claude", {**CLAUDE, "is_error": True})
        self.call("claude", CLAUDE)
        args = self.args()
        self.assertEqual(args[args.index("--resume") + 1], "s-1")

    def test_stops_the_reviewer_before_unlocking(self):
        env = self.environment("claude", CLAUDE, STUB_SLEEP="30")
        process = subprocess.Popen(
            [SCRIPT, self.message, self.exchange], env=env, stderr=subprocess.DEVNULL
        )
        self.addCleanup(process.kill)
        deadline = time.monotonic() + 10
        while not (self.root / "stdin").exists() and time.monotonic() < deadline:
            time.sleep(0.05)
        process.send_signal(signal.SIGTERM)
        self.assertEqual(process.wait(timeout=10), 143)
        self.assertFalse((self.exchange / "lock").exists())

    def test_rejects_an_unknown_reviewer(self):
        result = self.call("other", CLAUDE)
        self.assertEqual(result.returncode, 2)
        self.assertIn("unknown reviewer: other", result.stderr)

    def test_rejects_a_reviewer_switch(self):
        self.call("agy", AGY)
        result = self.call("claude", CLAUDE)
        self.assertEqual(result.returncode, 2)
        self.assertFalse((self.exchange / "message-2.md").exists())

    def test_rejects_a_leading_slash(self):
        for text in ("/clear\n", "\n  /clear\n"):
            with self.subTest(text=text):
                self.message.write_text(text)
                self.assertEqual(self.call("claude", CLAUDE).returncode, 2)
                self.assertFalse((self.root / "args").exists())

    def test_refuses_a_parallel_call(self):
        (self.exchange / "lock").mkdir(parents=True)
        self.assertEqual(self.call("claude", CLAUDE).returncode, 1)
        self.assertTrue((self.exchange / "lock").exists())

    def test_accepts_a_message_already_in_the_exchange(self):
        self.exchange.mkdir()
        self.message = self.exchange / "message-1.md"
        self.message.write_text("review\n")
        self.assertEqual(self.call("claude", CLAUDE).returncode, 0)


if __name__ == "__main__":
    unittest.main()
