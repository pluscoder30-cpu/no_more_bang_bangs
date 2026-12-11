"""Coverage extension — PLASMA WEAPONS (packet road).

Runs the plasma corpus (cases_plasma.py) under the first test's
three configurations, drive 8, gate 0.5618 — same machinery as
run_packets.py, separate outputs so the first extension outputs
stand untouched:

  A  each Stillpoint method alone, premises mode n=1.
     Aegis alone: NO ROAD on this road — its engine steps a
     confined baseline plasma, and a bolt is an arrival, not a
     burn; marked NO ROAD in the report, not forced. (The
     class's plasma parameters themselves are assigned by the
     fusion record's rules — see cases_plasma.py.)
  B  COMBINED (the first test's combined method, imported).
  C  COMBINED + NULLIFICATION: matched form + correction loop,
     failure law AS IT STANDS.
"""

import csv
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "results")
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
sys.path.insert(0, HERE)

import numpy as np  # noqa: E402

import run_firearms as rf  # noqa: E402
import field_physics as fp  # noqa: E402
import methods  # noqa: E402
import cases_plasma  # noqa: E402

MODES = (1, 2, 3, 4, 5)
CLS = "plasma"

FIELDS = ["config", "threat_class", "case_id", "name", "firearm_class",
          "calibre_mm", "case_kind", "method", "mode_n", "status", "grade",
          "defect", "state", "threat_frac", "min_coherence",
          "final_coherence", "ke_frac", "mean_opposition", "kappa"]


def main():
    t0 = time.time()
    corpus = cases_plasma.build_plasma()
    rows = []
    st = {"held_as_built": 0, "inherent": 0, "open_defect": 0,
          "correction_trials": 0}

    def emit(config, case, method_label, r, state=""):
        rows.append({
            "config": config, "threat_class": CLS,
            "case_id": case["case_id"], "name": case["name"],
            "firearm_class": case["firearm_class"],
            "calibre_mm": case["calibre_mm"],
            "case_kind": case["case_kind"], "method": method_label,
            "mode_n": r["mode_n"], "status": r["status"],
            "grade": r["grade"], "defect": r["defect"], "state": state,
            "threat_frac": r["threat_frac"],
            "min_coherence": r["min_coherence"],
            "final_coherence": r["final_coherence"],
            "ke_frac": r["ke_frac"], "mean_opposition": r["mean_opposition"],
            "kappa": r["kappa"]})

    for method in methods.METHODS:
        for case in corpus:
            emit("A", case, method, rf.run_sim(case, method, 1))
    for case in corpus:
        emit("B", case, "combined", rf.run_sim(case, "combined", 1))
    for case in corpus:
        init_mode = fp.nearest_mode(case["f_char_hz"])["n"]
        init = rf.run_sim(case, "combined", init_mode)
        emit("C-initial", case, "combined", init)
        if init["grade"] == "1-matched-and-held":
            st["held_as_built"] += 1
            emit("C", case, "combined", init, "HELD AS BUILT")
            continue
        best = init
        for mode_n in MODES:
            if mode_n == init_mode:
                continue
            r = rf.run_sim(case, "combined", mode_n)
            st["correction_trials"] += 1
            if rf.rank(r) < rf.rank(best):
                best = r
        if best is not init and best["grade"] == "1-matched-and-held":
            st["inherent"] += 1
            emit("C", case, "combined", best, "INHERENT")
        else:
            st["open_defect"] += 1
            emit("C", case, "combined", best, "OPEN DEFECT")

    with open(os.path.join(OUT, "plasma-runs.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    def tally(sel):
        out = {"stopped": 0, "degraded": 0, "penetrated": 0}
        for r in sel:
            out[r["status"]] += 1
        out["mean_retained_threat"] = (
            float(np.mean([r["threat_frac"] for r in sel])) if sel else None)
        out["worst_retained"] = (
            float(np.max([r["threat_frac"] for r in sel])) if sel else None)
        return out

    summary = {"road": "packet (Stillpoint engine)", "drive": rf.DRIVE,
               "threshold": fp.COHERENCE_THRESHOLD,
               "classes": {CLS: {
                   "cases": len(corpus),
                   "A": {m: tally([r for r in rows if r["config"] == "A"
                                   and r["method"] == m])
                         for m in methods.METHODS},
                   "A_aegis_alone": "NO ROAD",
                   "B": tally([r for r in rows if r["config"] == "B"]),
                   "C": tally([r for r in rows if r["config"] == "C"]),
                   "C_initial_matched": tally(
                       [r for r in rows if r["config"] == "C-initial"]),
                   "C_states": st}},
               "zero_audit": rf.ZERO_AUDIT,
               "elapsed_s": time.time() - t0}
    with open(os.path.join(OUT, "plasma-summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
