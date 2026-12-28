import os
import tempfile
import unittest

from vibeforge.cli import scaffold, check, main, DOC_NAMES
from vibeforge.phases import PHASES

ANSWERS = {
    "name": "TestApp",
    "idea": "A test product for unit tests.",
    "audience": "testers",
    "stack": "python",
    "constraints": "$0",
}


class TestPhases(unittest.TestCase):
    def test_fifteen_phases_in_order(self):
        self.assertEqual([p["n"] for p in PHASES], list(range(1, 16)))

    def test_every_phase_complete(self):
        for p in PHASES:
            for key in ("slug", "title", "purpose", "inputs", "outputs",
                        "prompt", "checklist", "pitfalls", "sections"):
                self.assertTrue(p[key], f"{p['slug']} missing {key}")
            self.assertGreater(len(p["prompt"]), 300, p["slug"])


class TestScaffold(unittest.TestCase):
    def test_scaffold_writes_all_docs(self):
        with tempfile.TemporaryDirectory() as tmp:
            written, skipped = scaffold(tmp, ANSWERS)
            self.assertEqual(skipped, [])
            self.assertEqual(len(written), 18)  # 15 docs + AGENTS + README + .env.example
            for n in range(1, 16):
                path = os.path.join(tmp, "docs", DOC_NAMES[n])
                self.assertTrue(os.path.exists(path), path)
                text = open(path).read()
                self.assertIn("TestApp", text)
                self.assertIn("Ready-to-paste prompt", text)

    def test_scaffold_keeps_existing_without_force(self):
        with tempfile.TemporaryDirectory() as tmp:
            scaffold(tmp, ANSWERS)
            written, skipped = scaffold(tmp, ANSWERS)
            self.assertEqual(written, [])
            self.assertEqual(len(skipped), 18)
            written, _ = scaffold(tmp, ANSWERS, force=True)
            self.assertEqual(len(written), 18)

    def test_check_scores_scaffold_then_complete(self):
        with tempfile.TemporaryDirectory() as tmp:
            score, rows = check(tmp)
            self.assertEqual(score, 0)
            scaffold(tmp, ANSWERS)
            score, rows = check(tmp)
            self.assertEqual(score, 50)  # scaffolded, TODOs remain
            for n in range(1, 16):
                path = os.path.join(tmp, "docs", DOC_NAMES[n])
                text = open(path).read().replace("_TODO: fill this in (see the prompt below)._", "Done.")
                open(path, "w").write(text)
            score, rows = check(tmp)
            self.assertEqual(score, 100)


class TestCli(unittest.TestCase):
    def test_prompts_and_prompt(self):
        self.assertEqual(main(["prompts"]), 0)
        self.assertEqual(main(["prompt", "1", "--idea", "x"]), 0)
        self.assertEqual(main(["prompt", "debugging"]), 0)
        self.assertEqual(main(["prompt", "nope"]), 2)

    def test_init_and_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(main(["init", "--name", "A", "--idea", "B", "--out", tmp]), 0)
            self.assertEqual(main(["check", "--out", tmp]), 0)


if __name__ == "__main__":
    unittest.main()
