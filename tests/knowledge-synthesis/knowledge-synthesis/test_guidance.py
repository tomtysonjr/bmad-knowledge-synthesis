import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

SCRIPT = Path(__file__).resolve().parents[3] / "skills/knowledge-synthesis/knowledge-synthesis/scripts/guidance.py"
RECORD = {
    "agent": "builder",
    "workflow": 'deploy: "api"',
    "skill": "http-bridge",
    "trigger_type": "exhausted_retries",
    "error_summary": "HTTP 409 after retries",
    "diagnosis": "The endpoint needs an idempotency key.",
    "preconditions": ["The endpoint supports idempotent requests."],
    "deterministic_instructions": ["Pass the request key on all attempts."],
    "verification_checks": ["The request succeeds without HTTP 409."],
    "discarded_steps_count": 2,
    "reusable": True,
}


class GuidanceTest(unittest.TestCase):
    def run_writer(self, directory, data=RECORD, confirmed=True):
        command = [sys.executable, str(SCRIPT), "save", "--guidance-dir", str(directory)]
        if confirmed:
            command.append("--confirmed")
        return subprocess.run(command, input=json.dumps(data), text=True, capture_output=True, check=False)

    def test_requires_confirmation_before_creating_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp) / "guidance"
            result = self.run_writer(directory, confirmed=False)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(directory.exists())

    def test_saves_approved_data_as_valid_frontmatter_without_overwriting(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp) / "guidance"
            first = self.run_writer(directory)
            second = self.run_writer(directory)
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(second.returncode, 0, second.stderr)
            first_path = Path(json.loads(first.stdout)["path"])
            second_path = Path(json.loads(second.stdout)["path"])
            self.assertNotEqual(first_path, second_path)
            text = first_path.read_text(encoding="utf-8")
            fields = yaml.safe_load(text.split("---", 2)[1])
            self.assertEqual(fields["workflow"], RECORD["workflow"])
            self.assertEqual(fields["discarded_steps_count"], 2)
            self.assertIs(fields["reusable"], True)
            self.assertIn("1. Pass the request key on all attempts.", text)
            self.assertIn("- [ ] The request succeeds without HTTP 409.", text)
            self.assertEqual(fields["id"], first_path.stem)

    def test_invalid_input_does_not_create_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp) / "guidance"
            for change, message in (
                ({"reusable": "false"}, "reusable must be a boolean"),
                ({"discarded_steps_count": True}, "discarded_steps_count must be a nonnegative integer"),
                ({"deterministic_instructions": []}, "deterministic_instructions must be a nonempty array"),
            ):
                with self.subTest(change=change):
                    result = self.run_writer(directory, {**RECORD, **change})
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(message, result.stderr)
                    self.assertFalse(directory.exists())

    def test_unknown_discard_count_is_not_reported_as_zero(self):
        with tempfile.TemporaryDirectory() as temp:
            result = self.run_writer(Path(temp), {**RECORD, "discarded_steps_count": None})
            self.assertEqual(result.returncode, 0, result.stderr)
            path = Path(json.loads(result.stdout)["path"])
            fields = yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])
            self.assertIsNone(fields["discarded_steps_count"])


if __name__ == "__main__":
    unittest.main()
