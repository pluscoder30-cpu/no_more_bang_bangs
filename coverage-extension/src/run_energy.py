"""Coverage extension — ENERGY-RELEASE road (Aegis engine).

Runs the reference-parameter energy corpora (fission weapons /
primaries, a bomb as one case, chemical / conventional bombs)
under the first test's three configurations, at BOTH standing
drives (4 and 8), gate 0.5618:

  A  the Aegis shield alone: the native engine, mode 1.
     Stillpoint alone has NO ROAD to an energy-release class —
     its engine steps a projectile packet across a zone and a
     point release has no traversal to act on; it is marked
     NO ROAD in the report, not forced. Stillpoint enters these
     classes only through the combined ports, as in the first
     test's fusion family.
  B  COMBINED: the first test's CombinedSimulation, imported
     unchanged — including the CORRECTED pressure-equilibrium
     port (retained-energy share capped at 1).
  C  COMBINED + NULLIFICATION: matched form + correction loop,
     failure law AS IT STANDS (fires on failure to hold only).

Verdicts are the Aegis engine's own: collapsed (husk band) =
stopped, quenched = degraded, sustained = penetrated; retained
threat is the driven run's total energy over its own resting
run's. Outputs land in coverage-extension/results/; the first
test's runners are this tree's own src/, imported from there.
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

import run_fusion as rfu  # noqa: E402  (CombinedSimulation, grade_run, audit)
import field_physics as fp  # noqa: E402  (the fusion engine's, via rfu's path)
from engine import Simulation  # noqa: E402
import cases_energy  # noqa: E402

MODES = (1, 2, 3, 4, 5)
DRIVES = (4.0, 8.0)

FIELDS = ["config", "drive", "threat_class", "case_id", "name", "case_kind",
          "mode_n", "status", "status_raw", "grade", "defect", "state",
          "retained_threat", "energy_mj", "min_coherence", "final_coherence",
          "mean_opposition", "kappa"]


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else None
    t0 = time.time()
    corpora = cases_energy.build_all()
    rows = []
    states = {}
    audits = {}

    def emit(config, drive, cls, row, r, mode_n, state=""):
        rows.append({
            "config": config, "drive": drive, "threat_class": cls,
            "case_id": row["case_id"], "name": row["name"],
            "case_kind": row["case_kind"], "mode_n": mode_n,
            "status": r["status"], "status_raw": r["status_raw"],
            "grade": r["grade"], "defect": r["defect"], "state": state,
            "retained_threat": r["retained"], "energy_mj": r["energy_mj"],
            "min_coherence": r["min_coherence"],
            "final_coherence": r["final_coherence"],
            "mean_opposition": r["mean_opposition"], "kappa": r["kappa"]})

    def run(sim_cls, b, mode_n, drive):
        sim = sim_cls(b, mode_n=mode_n, drive_amplitude=drive)
        arr, s = sim.run()
        rfu.audit(arr)
        return arr, s

    for drive in DRIVES:
        for cls, corpus in corpora.items():
            cases = corpus[:limit] if limit else corpus
            st = {"held_as_built": 0, "inherent": 0, "open_defect": 0,
                  "correction_trials": 0}
            for row in cases:
                b = row["baseline"]
                arr0, resting = Simulation(b).run()
                rfu.audit(arr0)

                arr, s = run(Simulation, b, 1, drive)
                emit("A", drive, cls, row,
                     rfu.grade_run(b, arr, s, resting), 1)

                arr, s = run(rfu.CombinedSimulation, b, 1, drive)
                emit("B", drive, cls, row,
                     rfu.grade_run(b, arr, s, resting), 1)

                init_mode = fp.nearest_mode(b.f_plasma_hz)["n"]
                arr, s = run(rfu.CombinedSimulation, b, init_mode, drive)
                init = rfu.grade_run(b, arr, s, resting)
                emit("C-initial", drive, cls, row, init, init_mode)
                if init["grade"] == "1-matched-and-held":
                    st["held_as_built"] += 1
                    emit("C", drive, cls, row, init, init_mode,
                         "HELD AS BUILT")
                else:
                    best, best_mode = init, init_mode
                    for mode_n in MODES:
                        if mode_n == init_mode:
                            continue
                        arr, s = run(rfu.CombinedSimulation, b, mode_n,
                                     drive)
                        r = rfu.grade_run(b, arr, s, resting)
                        st["correction_trials"] += 1
                        if rfu.rank(r) < rfu.rank(best):
                            best, best_mode = r, mode_n
                    if best is not init and \
                            best["grade"] == "1-matched-and-held":
                        st["inherent"] += 1
                        emit("C", drive, cls, row, best, best_mode,
                             "INHERENT")
                    else:
                        st["open_defect"] += 1
                        emit("C", drive, cls, row, best, best_mode,
                             "OPEN DEFECT")
            states[f"{cls}@d{int(drive)}"] = st
            print(f"drive {drive} {cls} done [{time.time()-t0:.0f}s]",
                  flush=True)
        audits[f"d{int(drive)}"] = dict(rfu.ZERO_AUDIT)

    with open(os.path.join(OUT, "energy-runs.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    def tally(sel):
        out = {"stopped": 0, "degraded": 0, "penetrated": 0}
        for r in sel:
            out[r["status"]] += 1
        out["mean_retained_threat"] = (
            float(np.mean([r["retained_threat"] for r in sel])) if sel
            else None)
        out["worst_retained"] = (
            float(np.max([r["retained_threat"] for r in sel])) if sel
            else None)
        return out

    summary = {"road": "energy-release (Aegis engine)",
               "threshold": fp.COHERENCE_THRESHOLD, "classes": {}}
    for cls, corpus in corpora.items():
        cases = corpus[:limit] if limit else corpus
        entry = {"cases": len(cases), "A_stillpoint_alone": "NO ROAD",
                 "drives": {}}
        for drive in DRIVES:
            sel = [r for r in rows if r["threat_class"] == cls
                   and r["drive"] == drive]
            entry["drives"][f"d{int(drive)}"] = {
                "A": tally([r for r in sel if r["config"] == "A"]),
                "B": tally([r for r in sel if r["config"] == "B"]),
                "C": tally([r for r in sel if r["config"] == "C"]),
                "C_initial_matched": tally(
                    [r for r in sel if r["config"] == "C-initial"]),
                "C_states": states[f"{cls}@d{int(drive)}"]}
        summary["classes"][cls] = entry
    summary["zero_audit_cumulative"] = dict(rfu.ZERO_AUDIT)
    summary["zero_audit_by_drive"] = audits
    summary["elapsed_s"] = time.time() - t0
    with open(os.path.join(OUT, "energy-summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary["zero_audit_cumulative"], indent=2))
    print(f"total elapsed {summary['elapsed_s']:.0f}s")


if __name__ == "__main__":
    main()
