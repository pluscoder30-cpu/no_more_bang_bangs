"""Coverage extension — PACKET road (Stillpoint engine).

Runs the reference-parameter packet corpora (artillery whole,
mortars, rockets & missiles, grenades, autocannon) under the
first test's three configurations, drive 8, gate 0.5618:

  A  each Stillpoint method alone, premises mode n=1.
     Aegis alone has NO ROAD to a packet class — its engine is a
     plasma stepper with no projectile to step; it is marked
     NO ROAD in the report, not forced.
  B  COMBINED: the four methods composed in one shield (the
     first test's combined method, imported unchanged — the
     Aegis inherence cancellation stands inside it once, as
     destructive interference, exactly as the first test
     composed it).
  C  COMBINED + NULLIFICATION: matched dynamic-waveform form +
     the correction loop, failure law AS IT STANDS (fires on
     failure to hold only — the stopped/retained grading
     follow-up is Chris's to rule and is NOT implemented here).

The runner machinery (run_sim, the combined method, grading) is
the first test's own, imported from this tree's src/.
Outputs land in coverage-extension/results/.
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

import run_firearms as rf  # noqa: E402  (registers "combined", run_sim)
import field_physics as fp  # noqa: E402  (the firearm engine's, via rf's path)
import methods  # noqa: E402
import cases_packets  # noqa: E402

MODES = (1, 2, 3, 4, 5)

FIELDS = ["config", "threat_class", "case_id", "name", "firearm_class",
          "calibre_mm", "case_kind", "method", "mode_n", "status", "grade",
          "defect", "state", "threat_frac", "min_coherence",
          "final_coherence", "ke_frac", "mean_opposition", "kappa"]


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else None
    t0 = time.time()
    corpora = cases_packets.build_all()
    rows = []
    states = {}

    def emit(config, cls, case, method_label, r, state=""):
        rows.append({
            "config": config, "threat_class": cls,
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

    for cls, corpus in corpora.items():
        cases = corpus[:limit] if limit else corpus
        st = {"held_as_built": 0, "inherent": 0, "open_defect": 0,
              "correction_trials": 0}
        for method in methods.METHODS:
            for case in cases:
                emit("A", cls, case, method, rf.run_sim(case, method, 1))
        for case in cases:
            emit("B", cls, case, "combined", rf.run_sim(case, "combined", 1))
        for case in cases:
            init_mode = fp.nearest_mode(case["f_char_hz"])["n"]
            init = rf.run_sim(case, "combined", init_mode)
            emit("C-initial", cls, case, "combined", init)
            if init["grade"] == "1-matched-and-held":
                st["held_as_built"] += 1
                emit("C", cls, case, "combined", init, "HELD AS BUILT")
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
                emit("C", cls, case, "combined", best, "INHERENT")
            else:
                st["open_defect"] += 1
                emit("C", cls, case, "combined", best, "OPEN DEFECT")
        states[cls] = st
        print(f"{cls} done [{time.time()-t0:.0f}s]", flush=True)

    with open(os.path.join(OUT, "packets-runs.csv"), "w", newline="") as f:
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
               "threshold": fp.COHERENCE_THRESHOLD, "classes": {}}
    for cls, corpus in corpora.items():
        cases = corpus[:limit] if limit else corpus
        sel = [r for r in rows if r["threat_class"] == cls]
        entry = {"cases": len(cases),
                 "A": {m: tally([r for r in sel if r["config"] == "A"
                                 and r["method"] == m])
                       for m in methods.METHODS},
                 "A_aegis_alone": "NO ROAD",
                 "B": tally([r for r in sel if r["config"] == "B"]),
                 "C": tally([r for r in sel if r["config"] == "C"]),
                 "C_initial_matched": tally(
                     [r for r in sel if r["config"] == "C-initial"]),
                 "C_states": states[cls]}
        if cls == "artillery":
            sub = {}
            for r in sel:
                sub.setdefault(r["firearm_class"], []).append(r)
            entry["sub_matrix"] = {
                cal: {"cases": len({x["case_id"] for x in rs}),
                      "A_best": None,
                      "B": tally([x for x in rs if x["config"] == "B"]),
                      "C": tally([x for x in rs if x["config"] == "C"])}
                for cal, rs in sorted(sub.items())}
            for cal, e in entry["sub_matrix"].items():
                per_method = {}
                for m in methods.METHODS:
                    per_method[m] = tally(
                        [x for x in sub[cal] if x["config"] == "A"
                         and x["method"] == m])
                best = min(per_method,
                           key=lambda m: (per_method[m]["penetrated"],
                                          per_method[m]["mean_retained_threat"]))
                e["A_best"] = {"method": best, **per_method[best]}
                e["A_all"] = per_method
        summary["classes"][cls] = entry
    summary["zero_audit"] = rf.ZERO_AUDIT
    summary["elapsed_s"] = time.time() - t0
    with open(os.path.join(OUT, "packets-summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary["zero_audit"], indent=2))
    print(f"total elapsed {summary['elapsed_s']:.0f}s")


if __name__ == "__main__":
    main()
