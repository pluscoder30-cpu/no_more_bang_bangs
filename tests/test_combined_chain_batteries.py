"""Unit tests for the combined chain batteries — a fast subset
of src/combined_chain_batteries.py (the spectral batteries and
the ladder battery, on both physics cores), so the suite covers
the chain verification without running the full battery runner.

The full run (including the continuity sweep over both engines
and the daemon subprocess tests) is
src/run_combined_chain_batteries.py; its results are in
results/REPORT-combined-chain-batteries.md.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(
    __file__)), "..", "src"))

import combined_chain_batteries as CB


def _run(func, *args):
    rec = CB.Rec()
    func(rec, *args)
    return rec.records


class TestCombinedChainBatteries(unittest.TestCase):
    def assert_all_pass(self, records):
        fails = [r for r in records if r["result"] != "PASS"]
        names = [(r["test_id"], r["actual"]) for r in fails]
        self.assertEqual(fails, [],
                         f"combined chain battery failures: {names}")

    def test_cb1_carrier_spectrum(self):
        records = _run(CB.battery_cb1)
        self.assertEqual(len(records), 8)
        self.assert_all_pass(records)

    def test_cb2_carrier_magnitude(self):
        records = _run(CB.battery_cb2)
        self.assertEqual(len(records), 8)
        self.assert_all_pass(records)

    def test_cb3_mode_phase_and_walk(self):
        records = _run(CB.battery_cb3)
        self.assertEqual(len(records), 24)
        self.assert_all_pass(records)

    def test_cb4_composite_field(self):
        records = _run(CB.battery_cb4)
        self.assertEqual(len(records), 10)
        self.assert_all_pass(records)

    def test_cb6_ladder(self):
        records = _run(CB.battery_cb6)
        self.assertEqual(len(records), 49)
        self.assert_all_pass(records)


if __name__ == "__main__":
    unittest.main()
