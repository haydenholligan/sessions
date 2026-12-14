import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class SessionFilterTest(unittest.TestCase):
    def test_only_interactive_threads_in_browse_and_search(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            codex = home / ".codex/sessions/2026/12/14"
            claude = home / ".claude/projects/project"
            codex.mkdir(parents=True)
            claude.mkdir(parents=True)

            def write(path, *records):
                path.write_text("".join(json.dumps(r, separators=(",", ":")) + "\n" for r in records))

            for name, source, thread in [
                ("terminal", "cli", "user"),
                ("desktop", "vscode", None),
                ("worker", "exec", "user"),
                ("child", {"subagent": {"thread_spawn": {}}}, "subagent"),
                ("nested", "cli", "subagent"),
            ]:
                write(codex / f"{name}.jsonl",
                      {"type": "session_meta", "payload": {"id": name, "cwd": tmp,
                                                          "source": source, "thread_source": thread}},
                      {"type": "response_item", "payload": {"type": "message", "role": "user",
                                                           "content": "waking up"}})
            for name, fields in [("manual", {"entrypoint": "cli"}), ("script", {"entrypoint": "sdk-cli"}),
                                 ("side", {"isSidechain": True}), ("agent", {"agentId": "worker"})]:
                write(claude / f"{name}.jsonl", {"type": "user", "message": {"content": "waking up"}, **fields})

            for args in [("--all", "waking", "up"), (), ("--all",), ("waking", "up")]:
                with self.subTest(args=args):
                    out = subprocess.check_output(
                        [sys.executable, Path(__file__).with_name("sessions"), "--list-local", *args],
                        env={**os.environ, "HOME": tmp}, text=True)
                    self.assertCountEqual([json.loads(line)["id"] for line in out.splitlines()],
                                          ["terminal", "desktop", "manual"])
