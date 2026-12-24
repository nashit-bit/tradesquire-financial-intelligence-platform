import json
import subprocess
import sys
import unittest
from pathlib import Path
from legacy_geometry import (compute_rr, entry_reference, first_path_obstacle,
                             pick_spaced_targets, evaluate_setup)


def level(price, label="reference"):
    return {"price": price, "label": label}


class GeometryTests(unittest.TestCase):
    def setup(self, **updates):
        data = dict(side="bullish", zone=[100, 102], quote=105, stop=98,
                    targets=[level(106), level(110)], obstacles=[level(104)], spacing_r=0.75)
        data.update(updates)
        return evaluate_setup(**data)

    def test_long_rr(self): self.assertEqual(compute_rr("bullish", 100, 98, 106), 3.0)
    def test_short_rr(self): self.assertEqual(compute_rr("bearish", 100, 102, 94), 3.0)
    def test_wrong_side_stop(self): self.assertIsNone(compute_rr("bullish", 100, 101, 106))
    def test_wrong_side_short_stop(self): self.assertIsNone(compute_rr("bearish", 100, 98, 94))
    def test_wrong_side_target(self): self.assertIsNone(compute_rr("bullish", 100, 98, 95))
    def test_zero_risk(self): self.assertIsNone(compute_rr("bullish", 100, 100, 106))
    def test_bad_side(self): self.assertIsNone(compute_rr("unknown", 100, 98, 106))
    def test_bad_number(self): self.assertIsNone(compute_rr("bullish", "bad", 98, 106))
    def test_nan(self): self.assertIsNone(compute_rr("bullish", float("nan"), 98, 106))
    def test_infinite(self): self.assertIsNone(compute_rr("bullish", 100, 98, float("inf")))
    def test_boolean(self): self.assertIsNone(compute_rr("bullish", True, 0, 2))
    def test_inside(self): self.assertEqual(entry_reference("bullish", [100,102], 101), (101.0, "quote_inside_zone"))
    def test_upward_approach(self): self.assertEqual(entry_reference("bullish", [100,102], 105)[0], 102)
    def test_downward_approach(self): self.assertEqual(entry_reference("bearish", [100,102], 98)[0], 100)
    def test_beyond_zone(self): self.assertEqual(entry_reference("bullish", [100,102], 99)[1], "quote_beyond_zone")
    def test_beyond_short_zone(self): self.assertEqual(entry_reference("bearish", [100,102], 103)[1], "quote_beyond_zone")
    def test_inverted_zone(self): self.assertEqual(entry_reference("bullish", [102,100], 105)[1], "invalid_zone")
    def test_flat_zone(self): self.assertEqual(entry_reference("bullish", [100,100], 105)[1], "invalid_zone")
    def test_missing_quote(self): self.assertEqual(entry_reference("bullish", [100,102], None)[1], "missing_quote")
    def test_nearest_obstacle(self): self.assertEqual(first_path_obstacle("bullish", 102, [level(101),level(108),level(104)])["price"], 104)
    def test_short_obstacle(self): self.assertEqual(first_path_obstacle("bearish", 102, [level(105),level(98),level(100)])["price"], 100)
    def test_missing_obstacle(self): self.assertIsNone(first_path_obstacle("bearish", 102, [level(103)]))
    def test_dedupe_and_spacing(self):
        result = pick_spaced_targets([level(110),level(106,"first"),level(106,"dup"),level(107)], "bullish", 102, 98, .75)
        self.assertEqual([(x["price"],x["label"]) for x in result], [(106,"first"),(110,"reference")])
    def test_short_spacing(self):
        result = pick_spaced_targets([level(90),level(97),level(96)], "bearish", 100, 104, .75)
        self.assertEqual([x["price"] for x in result], [97,90])
    def test_no_invented_second_target(self):
        self.assertEqual(len(pick_spaced_targets([level(106),level(107)], "bullish", 102, 98, .75)),1)
    def test_structural_obstacle_flag(self): self.assertTrue(self.setup()["obstacle_before_first_target"])
    def test_obstacle_after_target(self): self.assertFalse(self.setup(obstacles=[level(109)])["obstacle_before_first_target"])
    def test_no_obstacle_unknown(self): self.assertIsNone(self.setup(obstacles=[])["obstacle_before_first_target"])
    def test_invalid_invalidation_zone(self): self.assertEqual(self.setup(stop=101)["reason"],"stop_inside_or_at_zone")
    def test_missing_directional_target(self): self.assertEqual(self.setup(targets=[level(101)])["status"],"no_directional_target")
    def test_negative_spacing(self): self.assertEqual(self.setup(spacing_r=-1)["reason"],"invalid_spacing")
    def test_valid_geometry_not_trade(self):
        report=self.setup()
        self.assertEqual(report["status"],"geometry_valid")
        self.assertEqual(report["reason"],"hypothetical_geometry_only")
        self.assertNotIn("order", report)
    def test_fixture_output_reproducible(self):
        root=Path(__file__).resolve().parents[1]
        out=subprocess.check_output([sys.executable,str(root/"demo.py")],cwd=root,text=True)
        expected=(root/"examples"/"expected_output.json").read_text(encoding="utf-8")
        self.assertEqual(json.loads(out),json.loads(expected))


if __name__ == "__main__":
    unittest.main()
