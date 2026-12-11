"""CONVERTED CORPORATE BATTERIES — source 3: the ARTILLERY
battery, built from the coverage extension's whole-artillery
material and run against the COMBINED shield.

The case set is the coverage extension's own (coverage-extension/
src/cases_packets.py, in this tree): the whole artillery —
199 reference-parameter cases across 25 calibre subclasses,
37mm to 800mm. Runs, all drive 8, gate 0.5618, through the
combination test's machinery (this tree's src/run_firearms.py):

  A  each Stillpoint method alone, premises mode n=1 — the
     standing configuration (the static leg of this battery:
     artillery carries no corporate point certification in
     either record, so the static form here is the shield's own
     standing configuration, stated as such in the report);
  B  the combined shield composed, premises mode;
  C  the combined shield in the matched dynamic-waveform form
     + the correction loop, failure law as it stands.

Writes ../results/artillery-runs.csv and
../results/artillery-audit.json.
"""

import csv
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "results")
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
sys.path.insert(0, os.path.join(HERE, "..", "..",
                                "coverage-extension", "src"))

import run_firearms as rf
import field_physics as fp
import methods
import cases_packets

MODES = (1, 2, 3, 4, 5)

FIELDS = ["config", "case_id", "name", "firearm_class", "calibre_mm",
          "case_kind", "method", "mode_n", "status", "grade", "defect",
          "state", "threat_frac", "min_coherence", "final_coherence",
          "ke_frac", "mean_opposition", "kappa"]


def main():
    t0 = time.time()
    cases = cases_packets.build_all()["artillery"]
    rows = []

    def emit(config, case, method_label, r, state=""):
        rows.append({
            "config": config, "case_id": case["case_id"],
            "name": case["name"], "firearm_class": case["firearm_class"],
            "calibre_mm": case["calibre_mm"], "case_kind": case["case_kind"],
            "method": method_label, "mode_n": r["mode_n"],
            "status": r["status"], "grade": r["grade"],
            "defect": r["defect"], "state": state,
            "threat_frac": r["threat_frac"],
            "min_coherence": r["min_coherence"],
            "final_coherence": r["final_coherence"],
            "ke_frac": r["ke_frac"],
            "mean_opposition": r["mean_opposition"], "kappa": r["kappa"]})

    for method in methods.METHODS:
        for case in cases:
            emit("A", case, method, rf.run_sim(case, method, 1))
        print(f"A {method} done [{time.time()-t0:.0f}s]", flush=True)

    for case in cases:
        emit("B", case, "combined", rf.run_sim(case, "combined", 1))
    print(f"B done [{time.time()-t0:.0f}s]", flush=True)

    n_held = n_inh = n_open = trials = 0
    for case in cases:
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

    with open(os.path.join(OUT, "artillery-runs.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    audit = dict(rf.ZERO_AUDIT)
    audit["elapsed_s"] = time.time() - t0
    audit["cases"] = len(cases)
    audit["C_states"] = {"held_as_built": n_held, "inherent": n_inh,
                         "open_defect": n_open, "correction_trials": trials}
    with open(os.path.join(OUT, "artillery-audit.json"), "w") as f:
        json.dump(audit, f, indent=2)
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
