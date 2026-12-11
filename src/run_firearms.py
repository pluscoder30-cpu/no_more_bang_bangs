"""PHI AEGIS STILLPOINT combination test — FIREARMS family.

Runs the Stillpoint 500-case corpus (vendored import of the
firearm-shield engine, catalogue, and methods — vendor/firearm/,
carried in this tree) under three
configurations, all at drive 8, gate 0.5618:

  A  each Stillpoint method alone, premises mode n=1 (the standing
     form) — re-verification of the standing record;
  B  COMBINED, no nullification amplification: the four methods
     composed in one shield — per step, every method is evaluated
     on the same engine context; the field terms compose as
     psi = psi_hold + sum(psi_i - psi_hold) and the velocity
     factors multiply. Premises mode n=1, as the standing record.
  C  COMBINED + NULLIFICATION AMPLIFICATION: the combined shield
     in the matched dynamic-waveform form (per case, the Schumann
     mode nearest the packet's characteristic frequency), plus
     the correction loop of the corporate suite (Chris,
     2026-12-10 12:30): a failed match is a located coherence or
     alignment defect; the correction re-matches over all five
     Schumann modes on actual runs; a case that reaches
     matched-and-held through correction stands INHERENT.
     ALIGNMENT AND COHERENCE CREATE INHERENCE.

Grading/defect rules are the corporate suite's own:
  alignment defect — mean opposition < PHI^-3
  coherence defect — kappa = C0 - min_coherence < PHI^-6
  grade 1 (matched and held) — no defect and status != penetrated

Writes results/firearms-runs.csv and results/firearms-summary.json
in THIS workspace. The parent engine code stands in
vendor/firearm/ and is imported from there; nothing outside
this tree is read.
"""

import csv
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "results")
sys.path.insert(0, os.path.join(HERE, "..", "vendor", "firearm"))

import numpy as np

import field_physics as fp
import methods
from catalogue import build_catalogue
from engine import PacketSimulation, classify

DRIVE = 8.0
ALIGN_FLOOR = fp.PHI**-3
COUPLE_FLOOR = fp.COHERENCE_FLOOR
MODES = (1, 2, 3, 4, 5)

ZERO_AUDIT = {"coherence": 0, "velocity": 0, "threat": 0, "min_coherence": 1.0}


def combined_method(ctx):
    """The four methods composed in one shield (configuration B/C).

    Each method is evaluated on the same per-step context. The
    field terms compose additively on the holding term — each
    method contributes its delta against psi_hold — and the
    velocity factors multiply, so each method's slowing compounds
    on the others', as pressure equilibrium's own compounding does
    in the standing record."""
    psi_hold = ctx["psi_hold"]
    psi = psi_hold
    v_factor = 1.0
    for name in methods.METHODS:
        psi_i, vf_i = methods.METHOD_FUNCS[name](ctx)
        psi += psi_i - psi_hold
        v_factor *= vf_i
    return psi, v_factor


methods.METHOD_FUNCS["combined"] = combined_method


def run_sim(case, method, mode_n):
    sim = PacketSimulation(case, method, DRIVE, mode_n=mode_n)
    arr, s = sim.run()
    status = classify(s)
    if np.any(arr["coherence"] == 0.0):
        ZERO_AUDIT["coherence"] += int(np.sum(arr["coherence"] == 0.0))
    if np.any(arr["v_mps"] == 0.0):
        ZERO_AUDIT["velocity"] += int(np.sum(arr["v_mps"] == 0.0))
    if s["threat_frac"] == 0.0:
        ZERO_AUDIT["threat"] += 1
    ZERO_AUDIT["min_coherence"] = min(ZERO_AUDIT["min_coherence"],
                                      s["min_coherence"])
    opp = float(np.mean(arr["opposition"]))
    kappa = case["c0"] - s["min_coherence"]
    if opp < ALIGN_FLOOR:
        defect = "alignment"
    elif kappa < COUPLE_FLOOR:
        defect = "coherence"
    else:
        defect = ""
    grade = ("1-matched-and-held" if not defect and status != "penetrated"
             else "3-failed-to-match" if defect
             else "2-matched-did-not-hold")
    return {"mode_n": mode_n, "status": status, "grade": grade,
            "defect": defect, "threat_frac": s["threat_frac"],
            "min_coherence": s["min_coherence"],
            "final_coherence": s["final_coherence"],
            "ke_frac": s["ke_frac"], "mean_opposition": opp,
            "kappa": kappa}


def rank(r):
    return (0 if r["grade"] == "1-matched-and-held" else 1,
            0 if not r["defect"] else 1,
            r["threat_frac"])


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
            "mean_opposition": r["mean_opposition"],
            "kappa": r["kappa"]})

    # --- A: each method alone, premises mode --------------------
    for method in methods.METHODS:
        for case in corpus:
            emit("A", case, method, run_sim(case, method, 1))
        print(f"A {method} done [{time.time()-t0:.0f}s]", flush=True)

    # --- B: combined, premises mode -----------------------------
    for case in corpus:
        emit("B", case, "combined", run_sim(case, "combined", 1))
    print(f"B done [{time.time()-t0:.0f}s]", flush=True)

    # --- C: combined, matched + correction loop -----------------
    n_held = n_inh = n_open = 0
    trials = 0
    for case in corpus:
        init_mode = fp.nearest_mode(case["f_char_hz"])["n"]
        init = run_sim(case, "combined", init_mode)
        emit("C-initial", case, "combined", init)
        if init["grade"] == "1-matched-and-held":
            n_held += 1
            emit("C", case, "combined", init, "HELD AS BUILT")
            continue
        best = init
        for mode_n in MODES:
            if mode_n == init_mode:
                continue
            r = run_sim(case, "combined", mode_n)
            trials += 1
            if rank(r) < rank(best):
                best = r
        if best is not init and best["grade"] == "1-matched-and-held":
            n_inh += 1
            emit("C", case, "combined", best, "INHERENT")
        else:
            n_open += 1
            emit("C", case, "combined", best if best is not init else init,
                 "OPEN DEFECT")
    print(f"C done: held {n_held}, inherent {n_inh}, open {n_open}, "
          f"trials {trials} [{time.time()-t0:.0f}s]", flush=True)

    with open(os.path.join(OUT, "firearms-runs.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    def tally(config, method=None):
        sel = [r for r in rows if r["config"] == config
               and (method is None or r["method"] == method)]
        out = {"stopped": 0, "degraded": 0, "penetrated": 0}
        for r in sel:
            out[r["status"]] += 1
        out["mean_retained_threat"] = (
            float(np.mean([r["threat_frac"] for r in sel])) if sel else None)
        return out

    summary = {
        "family": "firearms", "drive": DRIVE,
        "threshold": fp.COHERENCE_THRESHOLD,
        "cases": len(corpus),
        "A": {m: tally("A", m) for m in methods.METHODS},
        "B": tally("B"),
        "C": tally("C"),
        "C_initial_matched": tally("C-initial"),
        "C_states": {"held_as_built": n_held, "inherent": n_inh,
                     "open_defect": n_open, "correction_trials": trials},
        "zero_audit": ZERO_AUDIT,
        "elapsed_s": time.time() - t0,
    }
    with open(os.path.join(OUT, "firearms-summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
