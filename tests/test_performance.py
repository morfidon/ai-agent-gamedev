"""Regression tests for the generated instructions. No game code is executed."""
import unittest

import review


class PerformanceTests(unittest.TestCase):
    def test_scoped_prompts(self):
        for key, path in review.agent_index().items():
            scope = path.split("/")[1]
            applies = scope.startswith(("11-", "14-", "15-", "16-", "17-", "18-", "19-", "20-", "32-"))
            applies |= key in {"save-performance", "mod-performance"}
            applies |= scope == "hardware" or key == "visual-performance-tradeoff"
            with self.subTest(key=key):
                for text in (review.read(path), review.single_agent(key)):
                    self.assertEqual(text.count(review.GATE_TITLE), int(applies))

    def test_tier_is_independent_of_depth(self):
        for route, tier in [("quick-wins", "Quick Wins"), ("measured", "Measured"),
                            ("structural", "Structural")]:
            for mode in review.MODES:
                prompt = review.compose(route, mode=mode)
                self.assertIn(f"Report only this performance tier: {tier}.", prompt)
                self.assertIn(review.mode_header(mode), prompt)
                self.assertEqual(prompt.count(review.GATE_TITLE), 1)
                self.assertIn("Omit rejected ideas", prompt)
                self.assertTrue(review.ROUTES[route]["steps"][-1].endswith(
                    "/performance-optimization-reviewer.md"))

    def test_negative_controls_survive_compaction(self):
        prompt = review.compose("quick-wins")
        for key, trigger in [
            ("static-typing", "A validator accepts a Variant"),
            ("squared-distance", "Squaring changes the units"),
            ("temporary-allocation", "erases dictionary entries"),
            ("unchanged-value", "retrigger"),
            ("invisible-work", "projectile"),
        ]:
            for brief in (prompt, review.single_agent(key)):
                self.assertIn(trigger, brief)
        steps = review.ROUTES["quick-wins"]["steps"]
        self.assertEqual(len(set(steps)), 27)
        self.assertEqual(prompt.count("- Counterevidence to check"), 27)
        self.assertNotIn("Synthetic rejection control", prompt)
        self.assertNotIn("structural.md", prompt)
