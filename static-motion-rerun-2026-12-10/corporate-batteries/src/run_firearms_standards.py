"""CONVERTED CORPORATE BATTERIES — source 1: the Stillpoint
corporate methods, re-run against the COMBINED shield
(PHI AEGIS STILLPOINT).

Re-runs the Stillpoint 500-case corpus under the combination
test's own machinery (aegis-stillpoint/src/run_firearms.py,
imported read-only): config A (each Stillpoint method alone,
premises mode n=1 — the standing form, kept for the hiding
counts), config B (the four methods composed, premises mode),
config C (the combined shield in the matched dynamic-waveform
form + the corporate suite's correction loop). Drive 8, gate
0.5618. Writes per-case rows to
../results/firearms-combined-runs.csv; the envelope aggregation
lives in aggregate.py.

Pre-flight is external and mandatory: this runner's corpus
tallies must reproduce the combination test's firearms-summary
(B 500/0/0, C 337/163/0) and the standing record (A per method)
exactly — aggregate.py checks them and refuses to build the
report tables if they differ.
"""

import csv
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "results")
sys.path.insert(0, "/home/hatch/workspace/aegis-stillpoint/src")

import run_firearms as rf  # registers "combined"; imports the packet engine
import field_physics as fp
import methods
from catalogue import build_catalogue

MODES = (1, 2, 3, 4, 5)

FIELDS = ["config", "case_id", "name", "firearm_class", "method",
          "mode_n", "status", "grade", "defect", "state",
          "threat_frac", "min_coherence", "final_coherence",
          "ke_frac", "mean_opposition", "kappa"]


def main():
    t0 = time.time()
    corpus = build_catalogue()
    rows = []

    def emit(config, case, method_label, r, state=""):
        rows.append({
            "config": config, "case_id": case["case_id"],
            "name": case["name"], "firearm_class": case["firearm_class"],
            "method": method_label, "mode_n": r["mode_n"],
            "status": r["status"], "grade": r["grade"],
            "defect": r["defect"], "state": state,
            "threat_frac": r["threat_frac"],
            "min_coherence": r["min_coherence"],
            "final_coherence": r["final_coherence"],
            "ke_frac": r["ke_frac"],
            "mean_opposition": r["mean_opposition"], "kappa": r["kappa"]})

    for method in methods.METHODS:
        for case in corpus:
            emit("A", case, method, rf.run_sim(case, method, 1))
        print(f"A {method} done [{time.time()-t0:.0f}s]", flush=True)

    for case in corpus:
        emit("B", case, "combined", rf.run_sim(case, "combined", 1))
    print(f"B done [{time.time()-t0:.0f}s]", flush=True)

    n_held = n_inh = n_open = trials = 0
    for case in corpus:
        init_mode = fp.nearest_mode(case["f_char_hz"])["n"]
        init = rf.run_sim(case, "combined", init_mode)
        emit("C-initial", case, "combined", init)
        if init["grade"] == "1-matched-and-held":
            n_held += 1
            emit("C", case, "combined", init, "HELD AS BUILT")
            continue
        best = init
        for mode_n in MODES:
            if mode_n == init_mode:
                continue
            r = rf.run_sim(case, "combined", mode_n)
            trials += 1
            if rf.rank(r) < rf.rank(best):
                best = r
        if best is not init and best["grade"] == "1-matched-and-held":
            n_inh += 1
            emit("C", case, "combined", best, "INHERENT")
        else:
            n_open += 1
            emit("C", case, "combined", best, "OPEN DEFECT")
    print(f"C done: held {n_held}, inherent {n_inh}, open {n_open}, "
          f"trials {trials} [{time.time()-t0:.0f}s]", flush=True)

    with open(os.path.join(OUT, "firearms-combined-runs.csv"), "w",
              newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    audit = dict(rf.ZERO_AUDIT)
    audit["elapsed_s"] = time.time() - t0
    audit["C_states"] = {"held_as_built": n_held, "inherent": n_inh,
                         "open_defect": n_open, "correction_trials": trials}
    with open(os.path.join(OUT, "firearms-combined-audit.json"), "w") as f:
        json.dump(audit, f, indent=2)
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
