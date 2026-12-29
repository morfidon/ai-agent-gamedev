import unittest

import review
from examples.asset_sizes import summarize


class AssetReviewTests(unittest.TestCase):
    def test_scopes(self):
        names = ["asset-optimization", "texture-optimization", "build-size",
                 "vram-reduction", "asset-prebaking", "asset-quality-check"]
        paths = {p for p in review.agent_index().values() if p.startswith("agents/20-")}
        self.assertEqual(len(paths), 47)
        self.assertEqual(set(review.ROUTES[names[0]]["steps"]), paths)
        for name in names:
            steps = review.ROUTES[name]["steps"]
            self.assertEqual(len(set(steps)), len(steps))
            self.assertTrue(steps[-1].endswith("asset-quality-preservation.md"))
            brief = review.compose(name)
            self.assertEqual(brief.count(review.GATE_TITLE), 1)
            self.assertEqual(brief.count("- Counterevidence to check"), len(steps))
            self.assertIn("Preserve masters", brief)

    def test_weighted_area_and_skips(self):
        data = [dict(runtime="a", source_size=[512,512], runtime_size=[256,256]),
                dict(runtime="b", source_size=[256,256], runtime_size=[256,256]),
                dict(runtime="c", runtime_size=None)]
        result = summarize(data)
        self.assertEqual(result["pixel_reduction_pct"], 60)
        self.assertEqual(result["skipped"], 1)
        self.assertIsNone(summarize([])["pixel_reduction_pct"])

    def test_growth_and_invalid_input(self):
        row = dict(runtime="a", source_size=[10,10], runtime_size=[10,12])
        self.assertEqual(summarize([row])["pixel_reduction_pct"], -20)
        with self.assertRaises(ValueError):
            summarize([row, row])
        for bad in ([0,1], [True,2], [1], "512"):
            with self.assertRaises(ValueError):
                summarize([dict(row, source_size=bad)])
