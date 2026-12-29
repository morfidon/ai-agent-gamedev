"""Run from the repository root with python3 -m unittest discover -s tests."""
import subprocess
import sys
import unittest

import review


class ReviewTests(unittest.TestCase):
    def test_every_agent_works_on_its_own(self):
        cases = set()
        for key, path in review.agent_index().items():
            with self.subTest(key=key):
                standalone = review.read(path)
                body = review.specialist(path)
                case = body.split("```text")[1].split("```")[0]
                self.assertNotIn(case, cases)
                cases.add(case)
                self.assertIn("Confidence", case)
                self.assertIn("## Expected output format", standalone)
                self.assertNotIn("Return the strongest supported finding", standalone)
                for mode in review.MODES:
                    brief = review.single_agent(key, mode)
                    self.assertIn(body, brief)
                    self.assertIn(review.mode_header(mode), brief)
                    self.assertEqual(brief.count("## Confidence scoring"), 1)
                    self.assertEqual(brief.count("## Expected output format"), 1)

    def test_workflows(self):
        for route, spec in review.ROUTES.items():
            for mode in review.MODES:
                with self.subTest(route=route, mode=mode):
                    brief = review.compose(route, mode=mode)
                    self.assertEqual(brief.count("## Expected output format"), 1)
                    self.assertIn(review.mode_header(mode), brief)
                    for path in spec["steps"]:
                        if route == "comparison" and "blind-comparison" in path:
                            self.assertNotIn("Source file: " + path, brief)
                        else:
                            self.assertIn("Source file: " + path, brief)

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, str(review.ROOT / "review.py"), *args],
                                  capture_output=True, encoding="utf-8")
        self.assertIn("Review mode: Standard", run("--agent", "ram-reuse").stdout)
        self.assertIn("Review mode: Deep", run("memory", "--mode", "deep").stdout)
        self.assertIn("Review mode: Quick", run("--agent", "system-interaction",
                                               "--mode", "quick").stdout)
        self.assertEqual(run("--mode", "deep").returncode, 2)
        self.assertEqual(run("memory", "--mode", "unknown").returncode, 2)
        self.assertEqual(run("comparison", "--persona", "builder").returncode, 2)
