import contextlib
import io
import json
import os
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from _tools import daily_briefs


EDITION_DATE = "2026-11-20"
SLUG = "payments"


def make_brief(stories):
    headings = "\n".join(f"### {i}. 🤖 **Story {i}**" for i in range(1, stories + 1))
    return f"---\npermalink: /{SLUG}-brief-{EDITION_DATE}/\n---\n\n{headings}\n"


class GenerateOpenCodeTests(unittest.TestCase):
    def test_uses_free_default_model_and_web_only_agent(self):
        def fake_run(command, **kwargs):
            self.assertEqual(command[:5], [
                "opencode", "--standalone", "run", "--model",
                "opencode/deepseek-v4.1-flash-free#high",
            ])
            self.assertEqual(command[5], "research prompt")
            with open(os.path.join(kwargs["cwd"], "opencode.json"),
                      encoding="utf-8") as f:
                config = json.load(f)
            permission = config["permission"]
            self.assertEqual(permission, {
                "*": "deny",
                "websearch": "allow",
                "webfetch": "allow",
            })
            return SimpleNamespace(returncode=0, stdout="brief", stderr="")

        with patch.object(daily_briefs.subprocess, "run", side_effect=fake_run) as run:
            reply = daily_briefs.generate("research prompt", "opencode", None, "high")

        self.assertEqual(reply, "brief")
        run.assert_called_once()


class GenerateCodexTests(unittest.TestCase):
    def test_passes_prompt_as_exec_argument(self):
        def fake_run(command, **kwargs):
            self.assertEqual(command[command.index("exec") + 1], "--json")
            self.assertEqual(command[-1], "research prompt")
            self.assertNotIn("input", kwargs)
            self.assertIs(kwargs["stdin"], daily_briefs.subprocess.DEVNULL)
            output_path = command[command.index("--output-last-message") + 1]
            with open(output_path, "w", encoding="utf-8") as f:
                f.write("brief")
            return SimpleNamespace(returncode=0, stdout="", stderr="")

        with patch.object(daily_briefs.subprocess, "run", side_effect=fake_run) as run:
            reply = daily_briefs.generate("research prompt", "codex", None, "high")

        self.assertEqual(reply, "brief")
        run.assert_called_once()

    def test_reports_codex_json_error_instead_of_stderr_status(self):
        error_message = "You have hit your usage limit."
        output = "\n".join([
            json.dumps({"type": "turn.started"}),
            json.dumps({"type": "turn.failed", "error": {"message": error_message}}),
        ])
        result = SimpleNamespace(
            returncode=1,
            stdout=output,
            stderr="Reading additional input from stdin...",
        )

        with patch.object(daily_briefs.subprocess, "run", return_value=result):
            with self.assertRaisesRegex(RuntimeError, "usage limit") as raised:
                daily_briefs.generate("research prompt", "codex", None, "high")

        self.assertNotIn("stdin", str(raised.exception))


class GenerateClaudeTests(unittest.TestCase):
    def test_runs_isolated_and_does_not_preapprove_bash(self):
        reply = json.dumps({"result": "brief", "num_turns": 2, "total_cost_usd": 0.5,
                            "usage": {"input_tokens": 1, "output_tokens": 4,
                                      "cache_creation_input_tokens": 2,
                                      "cache_read_input_tokens": 3}})
        result = SimpleNamespace(returncode=0, stdout=reply, stderr="")
        output = io.StringIO()
        with patch.object(daily_briefs.subprocess, "run", return_value=result) as run, \
                contextlib.redirect_stdout(output):
            self.assertEqual(
                daily_briefs.generate("research prompt", "claude", None, "high"), "brief")

        command = run.call_args.args[0]
        self.assertEqual(command[command.index("--tools") + 1], "WebSearch,WebFetch,Bash")
        allowed = command.index("--allowedTools")
        self.assertEqual(command[allowed + 1:allowed + 4], ["WebSearch", "WebFetch", "--model"])
        self.assertIn("--safe-mode", command)
        self.assertIn("--strict-mcp-config", command)
        self.assertEqual(run.call_args.kwargs["input"], "research prompt")
        self.assertIn("cache_write=2 cache_read=3 output=4 cost=$0.50", output.getvalue())


class GenerateClaudeErrorTests(unittest.TestCase):
    def test_reports_the_error_message_not_the_raw_json(self):
        message = "Failed to authenticate: this login reached its time limit"
        for returncode in (0, 1):
            with self.subTest(returncode=returncode):
                reply = json.dumps({"is_error": True, "result": message,
                                    "usage": {"input_tokens": 0}})
                result = SimpleNamespace(returncode=returncode, stdout=reply, stderr="")
                with patch.object(daily_briefs.subprocess, "run", return_value=result):
                    with self.assertRaises(RuntimeError) as raised:
                        daily_briefs.generate("research prompt", "claude", None, "high")
                self.assertEqual(str(raised.exception), f"claude: {message}")


class TopicRowTests(unittest.TestCase):
    def test_every_topic_keeps_exactly_its_own_row(self):
        text, prompt = daily_briefs.load_template()
        slugs = daily_briefs.topic_slugs(text)
        for topic in daily_briefs.TOPICS:
            with self.subTest(topic=topic):
                filtered = daily_briefs.only_topic_row(prompt, topic)
                self.assertEqual(daily_briefs.topic_slugs(filtered),
                                 {topic.lower(): slugs[topic.lower()]})
                self.assertIn("| TOPIC | SERIES |", filtered)
                dropped = set(prompt.splitlines()) - set(filtered.splitlines())
                self.assertEqual(len(dropped), len(slugs) - 1)


class RunTopicTargetTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.posts = os.path.join(self.temp_dir.name, "posts")
        self.logs = os.path.join(self.temp_dir.name, "logs")
        os.mkdir(self.posts)
        self.args = SimpleNamespace(
            force=False,
            dry_run=False,
            publish_time="20:00",
            retries=1,
            allow_empty=False,
            target_stories=3,
            provider="claude",
            model=None,
            effort="high",
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def run_with_replies(self, replies):
        output = io.StringIO()
        path = os.path.join(self.posts, f"{EDITION_DATE}-{SLUG}.md")
        with contextlib.ExitStack() as stack:
            stack.enter_context(patch.object(daily_briefs, "POSTS", self.posts))
            stack.enter_context(patch.object(daily_briefs, "LOGS", self.logs))
            stack.enter_context(patch.object(daily_briefs, "already_covered", return_value="none"))
            generate = stack.enter_context(
                patch.object(daily_briefs, "generate", side_effect=replies))
            stack.enter_context(contextlib.redirect_stdout(output))
            result = daily_briefs.run_topic(
                "Payments", "research prompt", {"payments": SLUG},
                EDITION_DATE, "2026-11-19 20:00 SGT", self.args)
        return result, path, generate, output.getvalue()

    def test_short_first_attempt_retries_with_expansion_and_reaches_target(self):
        result, path, generate, output = self.run_with_replies(
            [make_brief(2), make_brief(3)])

        self.assertEqual(result, "done")
        self.assertEqual(generate.call_count, 2)
        retry_prompt = generate.call_args_list[1].args[0]
        self.assertIn("broader search", retry_prompt)
        self.assertIn(make_brief(2).strip(), retry_prompt)
        with open(path, encoding="utf-8") as f:
            saved = f.read()
        self.assertEqual(daily_briefs.story_count(saved), 3)
        self.assertNotIn("below target", output)

    def test_saves_best_verified_brief_if_target_still_not_met(self):
        result, path, generate, output = self.run_with_replies(
            [make_brief(2), make_brief(1)])

        self.assertEqual(result, "short")
        self.assertEqual(generate.call_count, 2)
        with open(path, encoding="utf-8") as f:
            saved = f.read()
        self.assertEqual(daily_briefs.story_count(saved), 2)
        self.assertIn("below target 3", output)

    def test_failed_retry_keeps_the_first_brief(self):
        for second in (RuntimeError("usage limit"), "not a brief"):
            with self.subTest(second=second):
                result, path, _, output = self.run_with_replies([make_brief(2), second])
                self.assertEqual(result, "short")
                with open(path, encoding="utf-8") as f:
                    self.assertEqual(daily_briefs.story_count(f.read()), 2)
                self.assertIn("keeping the earlier", output)
                os.remove(path)

    def test_failed_first_attempt_is_still_a_failure(self):
        result, path, _, _ = self.run_with_replies([RuntimeError("usage limit")])
        self.assertEqual(result, "failed")
        self.assertFalse(os.path.exists(path))


if __name__ == "__main__":
    unittest.main()
