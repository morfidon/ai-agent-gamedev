import unittest

import review
from examples.hitch_prevention import Preview, compare_frames


class HitchTests(unittest.TestCase):
    def test_sweep(self):
        p = Preview()
        for i in range(50):
            p.focus(str(i), i * 10)
            self.assertIsNone(p.request(i * 10 + 9))
        p.focus("", 500)
        self.assertEqual(p.sends, 0)

    def test_immediate(self):
        p = Preview()
        p.focus("send", 0)
        self.assertEqual(p.confirm(1), "fallback")
        self.assertEqual(p.confirm(2), "ignored")
        self.assertEqual(p.sends, 1)

    def test_stale(self):
        p = Preview()
        p.focus("A", 0)
        old = p.request(50)
        p.focus("B", 60)
        p.focus("A", 70)
        new = p.request(120)
        self.assertIsNone(p.request(121))
        p.ready(old, 125)
        self.assertTrue(p.pending)
        p.ready(new, 130)
        self.assertEqual(p.sends, 0)
        self.assertEqual(p.confirm(140), "hit")

    def test_expiry(self):
        for at, result in [(329, "hit"), (330, "fallback"), (331, "fallback")]:
            p = Preview()
            p.focus("send", 0)
            p.ready(p.request(50), 130)
            self.assertEqual(p.confirm(at), result)

    def test_moved_spike(self):
        for phase in ("hover", "cleanup"):
            old = dict(hover=8, click=48, cleanup=8)
            new = dict(hover=8, click=8, cleanup=8)
            new[phase] = 48
            self.assertEqual(compare_frames(old, new, 16.67), [phase])

    def test_brief(self):
        steps = review.ROUTES["hitch-prevention"]["steps"]
        self.assertEqual(len(set(steps)), 16)
        self.assertTrue(steps[-1].endswith("predictive-loading-reviewer.md"))
        for mode in review.MODES:
            brief = review.compose("hitch-prevention", mode=mode)
            self.assertEqual(brief.count(review.GATE_TITLE), 1)
            self.assertEqual(brief.count("- Counterevidence to check"), 16)
            for required in ("50 rapid hovers", "never adds a new blocking wait",
                             "Never send", "late completion", "zero recommendations"):
                self.assertIn(required, brief)
