"""CONVERTED CORPORATE BATTERIES — source 2: two of the Aegis
house set's corporate batteries, re-graded against the COMBINED
shield.

The two chosen (reasons in the report): B01 / SF-1 (503 tests,
the house set's largest and its master condition — no target
sustains at full drive) and B05 / GSR Part 4 (Rev. 1) (500
tests — every initiator's trajectory crosses the threshold, at
drive 4, the drive where the combination's fusion difference is
largest). Both stood 100% pass against Aegis alone.

Method: each battery's own bar, applied per case to the
combination test's fusion registers (results/fusion-runs-d4.csv
and -d8.csv for config A — the native engine, unaffected by the
v1 port defect and standing as that test left it;
fusion-runs-d4-v2.csv / -d8-v2.csv for configs B and C, the
corrected port):

  B05 bar (drive 4):  min coherence < 0.5618, per catalogue case.
  B01 bar (drive 8):  status != sustained, per catalogue case,
     plus the battery's three baseline tests (ITER, SPARC, NIF
     baselines at mode 1, drive 8) — those three are run FRESH
     here, under the native engine (static) and the combined
     simulation (motion B, and motion C with the correction
     loop), graded by run_fusion.grade_run.

Writes ../results/aegis-battery-rows.csv (per-case bar outcomes
per config) and ../results/aegis-baselines.csv (the three fresh
baseline runs), plus ../results/aegis-audit.json.
"""

import csv
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "results")
COMBO = "/home/hatch/workspace/aegis-stillpoint"
sys.path.insert(0, os.path.join(COMBO, "src"))

import run_fusion as rfu  # inserts fusion-shield/src; CombinedSimulation
import field_physics as fp  # fusion-shield's
from baselines import BASELINES
from engine import Simulation

TH = fp.COHERENCE_THRESHOLD
MODES = (1, 2, 3, 4, 5)
BASE_KEYS = ("iter", "sparc", "nif")


def load_rows(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def bar_rows():
    out = []
    regs = {
        4.0: (load_rows(os.path.join(COMBO, "results", "fusion-runs-d4.csv")),
              load_rows(os.path.join(COMBO, "results",
                                     "fusion-runs-d4-v2.csv"))),
        8.0: (load_rows(os.path.join(COMBO, "results", "fusion-runs-d8.csv")),
              load_rows(os.path.join(COMBO, "results",
                                     "fusion-runs-d8-v2.csv"))),
    }
    for drive, battery, bar in ((4.0, "B05-GSR-Part-4", "min_c"),
                                (8.0, "B01-SF-1", "status")):
        v1, v2 = regs[drive]
        by = {}
        for r in v1:
            if r["config"] == "A":
                by[(r["case_id"], "A")] = r
        for r in v2:
            if r["config"] in ("B", "C"):
                by[(r["case_id"], r["config"])] = r
        for (cid, config), r in sorted(by.items()):
            min_c = float(r["min_coherence"])
            if bar == "min_c":
                passed = min_c < TH
                actual = f"min C {min_c:.4f}"
            else:
                passed = r["status_raw"] != "sustained"
                actual = r["status_raw"]
            out.append({
                "battery": battery, "drive": drive, "config": config,
                "case_id": cid, "name": r["name"],
                "device_class": r["device_class"], "passed": passed,
                "actual": actual, "status": r["status"],
                "status_raw": r["status_raw"], "min_coherence": min_c,
                "retained_threat": float(r["retained_threat"]),
                "state": r["state"], "grade": r["grade"],
                "defect": r["defect"]})
    return out


def baseline_rows():
    """B01's three baseline tests, run fresh: native (static),
    combined premises (motion B), combined matched + correction
    loop (motion C). Bar: status != sustained."""
    out = []
    for key in BASE_KEYS:
        b = BASELINES[key]
        arr0, resting = Simulation(b).run()
        rfu.audit(arr0)

        def run(sim_cls, mode_n, drive=8.0):
            sim = sim_cls(b, mode_n=mode_n, drive_amplitude=drive)
            arr, s = sim.run()
            rfu.audit(arr)
            return rfu.grade_run(b, arr, s, resting)

        legs = {}
        arr, s = Simulation(b, mode_n=1, drive_amplitude=8.0).run()
        rfu.audit(arr)
        legs["A"] = (rfu.grade_run(b, arr, s, resting), 1, "")
        legs["B"] = (run(rfu.CombinedSimulation, 1), 1, "")
        init_mode = fp.nearest_mode(b.f_plasma_hz)["n"]
        init = run(rfu.CombinedSimulation, init_mode)
        if init["grade"] == "1-matched-and-held":
            legs["C"] = (init, init_mode, "HELD AS BUILT")
        else:
            best, best_mode = init, init_mode
            for mode_n in MODES:
                if mode_n == init_mode:
                    continue
                r = run(rfu.CombinedSimulation, mode_n)
                if rfu.rank(r) < rfu.rank(best):
                    best, best_mode = r, mode_n
            state = ("INHERENT" if best is not init
                     and best["grade"] == "1-matched-and-held"
                     else "OPEN DEFECT")
            legs["C"] = (best, best_mode, state)
        for config, (r, mode_n, state) in legs.items():
            out.append({
                "battery": "B01-SF-1", "config": config, "case_id": key,
                "name": b.name, "mode_n": mode_n,
                "status": r["status"], "status_raw": r["status_raw"],
                "passed": r["status_raw"] != "sustained",
                "min_coherence": r["min_coherence"],
                "retained_threat": r["retained"], "state": state,
                "grade": r["grade"], "defect": r["defect"]})
    return out


def main():
    t0 = time.time()
    rows = bar_rows()
    with open(os.path.join(OUT, "aegis-battery-rows.csv"), "w",
              newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    base = baseline_rows()
    with open(os.path.join(OUT, "aegis-baselines.csv"), "w",
              newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(base[0].keys()))
        w.writeheader()
        w.writerows(base)
    audit = dict(rfu.ZERO_AUDIT)
    audit["elapsed_s"] = time.time() - t0
    audit["note"] = ("zero audit covers only the fresh baseline "
                     "runs in this script; the catalogue re-grade "
                     "reads the combination test's registers, whose "
                     "own audit stands in its report (0 zeros).")
    with open(os.path.join(OUT, "aegis-audit.json"), "w") as f:
        json.dump(audit, f, indent=2)
    for r in base:
        print(r["case_id"], r["config"], r["status_raw"],
              "PASS" if r["passed"] else "FAIL", r["state"])
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
