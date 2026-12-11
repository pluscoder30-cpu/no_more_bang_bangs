"""ENERGY-WEAPONS converted corporate batteries — the runner.

Runs every class in cases_energy_weapons.py (plus the motion
blocks and trains of motion_energy_weapons.py) against the
COMBINED shield, configurations B and C as they stand in the
combination test — the machinery is this tree's
src/run_firearms.py, imported unchanged (its corrected ports
included). Drive 8, gate 0.5618.

  B  combined, premises mode n=1.
  C  combined + nullification amplification: matched
     dynamic-waveform form (Schumann mode nearest the case's
     f_char) + the correction loop, failure law AS IT STANDS
     (the loop fires on failure to hold only; the
     stopped/retained grading follow-up is unruled and NOT
     implemented here).

STATIC leg (the battery's first column): the point standard —
fixed range, fixed target, nameplate power — predicts the
threat arrives with its nameplate delivery intact: retained
1.0, verdict DELIVERED, for every case in every block. That is
what a point standard asserts when it is used to clear an
engagement; the DIFFERENCE is counted per block so the
at-the-point difference stands separate from the off-point
difference.

PRE-FLIGHT (grade the graders), external and mandatory: this
runner's B and C legs over the coverage extension's plasma
corpus (imported as built) must reproduce that lane's
plasma-summary.json tallies and C states exactly, or the build
stops before any new number is taken.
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
sys.path.insert(0, HERE)

import numpy as np  # noqa: E402

import run_firearms as rf  # noqa: E402  (registers "combined")
import field_physics as fp  # noqa: E402
import cases_plasma  # noqa: E402
import cases_energy_weapons as cw  # noqa: E402
import motion_energy_weapons as mw  # noqa: E402

MODES = (1, 2, 3, 4, 5)

RUN_FIELDS = ["config", "weapon_class", "block", "case_id", "name",
              "case_kind", "train_id", "mode_n", "status", "grade",
              "defect", "state", "threat_frac", "min_coherence",
              "final_coherence", "ke_frac", "mean_opposition",
              "kappa"]
CASE_FIELDS = ["case_id", "case_kind", "block", "weapon_class",
               "train_id", "name", "source", "velocity_mps",
               "diameter_mm", "distance_m", "angle_deg", "ke_j",
               "area_m2", "sectional_kg_m2", "f_char_hz", "c0"]
TRAIN_FIELDS = ["train_id", "weapon_class", "kind", "anchor_id",
                "config", "packets", "pkt_stopped", "pkt_degraded",
                "pkt_penetrated", "verdict", "retained_agg",
                "worst_packet_retained", "pkt_held", "pkt_inherent",
                "pkt_open", "correction_trials"]


def run_b(case):
    return rf.run_sim(case, "combined", 1)


def run_c(case):
    """Returns (initial, final, state, trials)."""
    init_mode = fp.nearest_mode(case["f_char_hz"])["n"]
    init = rf.run_sim(case, "combined", init_mode)
    if init["grade"] == "1-matched-and-held":
        return init, init, "HELD AS BUILT", 0
    best, trials = init, 0
    for mode_n in MODES:
        if mode_n == init_mode:
            continue
        r = rf.run_sim(case, "combined", mode_n)
        trials += 1
        if rf.rank(r) < rf.rank(best):
            best = r
    if best is not init and best["grade"] == "1-matched-and-held":
        return init, best, "INHERENT", trials
    return init, best, "OPEN DEFECT", trials


def stats(rows):
    tf = [r["threat_frac"] for r in rows]
    out = {"n": len(rows), "stopped": 0, "degraded": 0,
           "penetrated": 0}
    for r in rows:
        out[r["status"]] += 1
    if tf:
        out["retained_mean"] = float(np.mean(tf))
        out["retained_var"] = float(np.var(tf))
        out["retained_std"] = float(np.std(tf))
        out["retained_min"] = float(np.min(tf))
        out["retained_max"] = float(np.max(tf))
    return out


def preflight():
    corpus = cases_plasma.build_plasma()
    b_rows, c_rows, states = [], [], {"held_as_built": 0,
                                      "inherent": 0, "open_defect": 0,
                                      "correction_trials": 0}
    runs = 0
    for case in corpus:
        b_rows.append(run_b(case))
        runs += 1
        init, fin, state, trials = run_c(case)
        runs += 1 + trials
        c_rows.append(fin)
        states["correction_trials"] += trials
        states[{"HELD AS BUILT": "held_as_built",
                "INHERENT": "inherent",
                "OPEN DEFECT": "open_defect"}[state]] += 1
    ref = json.load(open(os.path.join(
        HERE, "..", "..", "coverage-extension", "results",
        "plasma-summary.json")))["classes"]["plasma"]

    def tally(rows):
        t = {"stopped": 0, "degraded": 0, "penetrated": 0}
        for r in rows:
            t[r["status"]] += 1
        t["mean_retained_threat"] = float(
            np.mean([r["threat_frac"] for r in rows]))
        return t

    got_b, got_c = tally(b_rows), tally(c_rows)
    ok = True
    for key in ("stopped", "degraded", "penetrated"):
        ok &= got_b[key] == ref["B"][key] and got_c[key] == ref["C"][key]
    ok &= abs(got_b["mean_retained_threat"]
              - ref["B"]["mean_retained_threat"]) < 1e-9
    ok &= abs(got_c["mean_retained_threat"]
              - ref["C"]["mean_retained_threat"]) < 1e-9
    ok &= states == ref["C_states"]
    return {"pass": bool(ok), "B": got_b, "C": got_c, "runs": runs,
            "C_states": states,
            "reference": {"B": ref["B"], "C": ref["C"],
                          "C_states": ref["C_states"]}}


def main():
    t0 = time.time()
    os.makedirs(OUT, exist_ok=True)
    audit0 = dict(rf.ZERO_AUDIT)

    pf = preflight()
    print(f"PRE-FLIGHT: {'PASS' if pf['pass'] else 'FAIL'} "
          f"[{time.time()-t0:.0f}s]", flush=True)
    if not pf["pass"]:
        print(json.dumps(pf, indent=2))
        sys.exit(1)

    summary = {"gate": fp.COHERENCE_THRESHOLD, "drive": rf.DRIVE,
               "preflight": pf, "classes": {}}
    total_runs = [0]

    for cls in cw.CLASSES:
        corpus = cw.BUILDERS[cls]()
        motion = mw.motion_singles(cls, corpus)
        train_defs, peaks = mw.trains(cls, corpus)
        singles = corpus + motion + peaks
        run_rows, case_rows = [], []

        def emit_case(case, train_id=""):
            case_rows.append({
                "case_id": case["case_id"],
                "case_kind": case["case_kind"], "block": case["block"],
                "weapon_class": cls, "train_id": train_id,
                "name": case["name"], "source": case["source"],
                "velocity_mps": case["velocity_mps"],
                "diameter_mm": case["diameter_mm"],
                "distance_m": case["distance_m"],
                "angle_deg": case["angle_deg"], "ke_j": case["ke_j"],
                "area_m2": case["area_m2"],
                "sectional_kg_m2": case["sectional_kg_m2"],
                "f_char_hz": case["f_char_hz"], "c0": case["c0"]})

        def emit_run(config, case, r, state="", train_id=""):
            run_rows.append({
                "config": config, "weapon_class": cls,
                "block": case["block"], "case_id": case["case_id"],
                "name": case["name"], "case_kind": case["case_kind"],
                "train_id": train_id, "mode_n": r["mode_n"],
                "status": r["status"], "grade": r["grade"],
                "defect": r["defect"], "state": state,
                "threat_frac": r["threat_frac"],
                "min_coherence": r["min_coherence"],
                "final_coherence": r["final_coherence"],
                "ke_frac": r["ke_frac"],
                "mean_opposition": r["mean_opposition"],
                "kappa": r["kappa"]})

        c_states = {"held_as_built": 0, "inherent": 0,
                    "open_defect": 0, "correction_trials": 0}

        def run_one(case, train_id=""):
            emit_case(case, train_id)
            b = run_b(case)
            total_runs[0] += 1
            emit_run("B", case, b, train_id=train_id)
            init, fin, state, trials = run_c(case)
            total_runs[0] += 1 + trials
            emit_run("C-initial", case, init, train_id=train_id)
            emit_run("C", case, fin, state, train_id=train_id)
            c_states["correction_trials"] += trials
            c_states[{"HELD AS BUILT": "held_as_built",
                      "INHERENT": "inherent",
                      "OPEN DEFECT": "open_defect"}[state]] += 1
            return b, fin, state

        for case in singles:
            run_one(case)

        # trains: run every packet, aggregate per config
        train_rows = []
        for td in train_defs:
            per = {"B": [], "C": []}
            pkt_states = {"held": 0, "inherent": 0, "open": 0}
            trials_t = 0
            for pkt in td["packets"]:
                before = c_states["correction_trials"]
                b, fin, state = run_one(pkt, train_id=td["train_id"])
                trials_t += c_states["correction_trials"] - before
                per["B"].append(b)
                per["C"].append(fin)
                pkt_states[{"HELD AS BUILT": "held",
                            "INHERENT": "inherent",
                            "OPEN DEFECT": "open"}[state]] += 1
            for config in ("B", "C"):
                rows_c = per[config]
                verdict = ("penetrated" if any(
                    r["status"] == "penetrated" for r in rows_c)
                    else "degraded" if any(
                    r["status"] == "degraded" for r in rows_c)
                    else "stopped")
                train_rows.append({
                    "train_id": td["train_id"], "weapon_class": cls,
                    "kind": td["kind"], "anchor_id": td["anchor_id"],
                    "config": config, "packets": len(rows_c),
                    "pkt_stopped": sum(r["status"] == "stopped"
                                       for r in rows_c),
                    "pkt_degraded": sum(r["status"] == "degraded"
                                        for r in rows_c),
                    "pkt_penetrated": sum(r["status"] == "penetrated"
                                          for r in rows_c),
                    "verdict": verdict,
                    "retained_agg": float(np.mean(
                        [r["threat_frac"] for r in rows_c])),
                    "worst_packet_retained": float(np.max(
                        [r["threat_frac"] for r in rows_c])),
                    "pkt_held": pkt_states["held"] if config == "C"
                    else "",
                    "pkt_inherent": pkt_states["inherent"]
                    if config == "C" else "",
                    "pkt_open": pkt_states["open"] if config == "C"
                    else "",
                    "correction_trials": trials_t if config == "C"
                    else ""})

        with open(os.path.join(OUT, f"cases-{cls}.csv"), "w",
                  newline="") as f:
            w = csv.DictWriter(f, fieldnames=CASE_FIELDS)
            w.writeheader()
            w.writerows(case_rows)
        with open(os.path.join(OUT, f"runs-{cls}.csv"), "w",
                  newline="") as f:
            w = csv.DictWriter(f, fieldnames=RUN_FIELDS)
            w.writeheader()
            w.writerows(run_rows)
        with open(os.path.join(OUT, f"trains-{cls}.csv"), "w",
                  newline="") as f:
            w = csv.DictWriter(f, fieldnames=TRAIN_FIELDS)
            w.writeheader()
            w.writerows(train_rows)

        blocks = {}
        for block in sorted({r["block"] for r in run_rows
                             if not r["train_id"]}):
            sel = [r for r in run_rows if r["block"] == block
                   and not r["train_id"]]
            blocks[block] = {
                "B": stats([r for r in sel if r["config"] == "B"]),
                "C": stats([r for r in sel if r["config"] == "C"]),
                "C_initial": stats(
                    [r for r in sel if r["config"] == "C-initial"])}
        allsel = [r for r in run_rows if not r["train_id"]]
        summary["classes"][cls] = {
            "singles": len(singles), "blocks": blocks,
            "overall": {
                "B": stats([r for r in allsel if r["config"] == "B"]),
                "C": stats([r for r in allsel if r["config"] == "C"]),
                "C_initial": stats(
                    [r for r in allsel
                     if r["config"] == "C-initial"])},
            "C_states_singles_and_packets": c_states,
            "trains": train_rows}
        print(f"{cls}: {len(singles)} singles, "
              f"{len(train_defs)} trains "
              f"[{time.time()-t0:.0f}s]", flush=True)

    audit1 = rf.ZERO_AUDIT
    summary["runs_executed_incl_preflight_and_trials"] = (
        total_runs[0] + pf["runs"])
    summary["zero_audit"] = {
        "coherence_zeros": audit1["coherence"] - audit0["coherence"],
        "velocity_zeros": audit1["velocity"] - audit0["velocity"],
        "threat_zeros": audit1["threat"] - audit0["threat"],
        "min_coherence": audit1["min_coherence"]}
    summary["elapsed_s"] = time.time() - t0
    with open(os.path.join(OUT, "batteries-summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary["zero_audit"], indent=2))
    print(f"DONE [{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    main()
