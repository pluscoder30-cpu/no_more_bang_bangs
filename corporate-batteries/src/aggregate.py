"""Aggregation for the converted corporate batteries.

Reads this build's own registers (firearms-combined-runs.csv,
artillery-runs.csv, aegis-battery-rows.csv, aegis-baselines.csv)
and the reference records carried in this tree (the Stillpoint
suite's axis1-standards.csv and the Aegis house set's
battery-summary.json, vendored under inputs/; the combination
test's summaries and the coverage extension's
packets-summary.json, in this tree's own results/) and builds:

  results/batteries-summary.json        — every battery's table
  results/firearms-standards-converted.csv
  results/artillery-submatrix.csv

PRE-FLIGHT (grade the graders) runs first and is printed into
the summary: this build's corpus tallies must reproduce the
combination test's firearms summary and the standing record
exactly; the artillery tallies must reproduce the coverage
extension's packets summary; the Aegis A-config bar outcomes
must reproduce the house set's pass counts. Any mismatch is
recorded in the summary's preflight block, in the open.
"""

import csv
import json
import os
import statistics as st
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
COMBO = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(HERE, "..", "..", "vendor", "firearm"))
from catalogue import build_catalogue

METHODS = ("destructive_interference", "dynamic_equilibrium",
           "pressure_equilibrium", "wave_field_nodes")
STATUSES = ("stopped", "degraded", "penetrated")


def load_csv(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def load_json(path):
    with open(path) as f:
        return json.load(f)


def counts(rows):
    c = {s: 0 for s in STATUSES}
    for r in rows:
        c[r["status"]] += 1
    return c


def spread(vals):
    if not vals:
        return None
    return {"n": len(vals), "mean": float(st.fmean(vals)),
            "variance": float(st.pvariance(vals)),
            "std": float(st.pstdev(vals)),
            "min": float(min(vals)), "max": float(max(vals))}


def tally(rows):
    c = counts(rows)
    c["retained"] = spread([float(r["threat_frac"]) for r in rows])
    return c


# ---------------- envelopes (the Stillpoint suite's own definitions,
# aggregate.py of that build: LEVEL_ENV / BAND_ENV / PROP_ENV) ----
LEVEL_ENV = {
    "NIJ-0101.06": ("IIA", "II", "IIIA", "III", "IV"),
    "NIJ-0101.07": ("II", "IIIA"),
}
BAND_ENV = {
    "NIJ-0108.01": (400, 4000), "UL-752": (150, 1500),
    "EN-1063": (800, 8000), "EN-1522": (500, 5000),
    "VPAM-PM": (150, 3500), "GOST-R-50744": (300, 3000),
    "HOSDB-2017": (250, 900), "ASNZS-2343": (400, 2500),
    "STANAG-4569": (8000, 20000),
}
PROP_ENV = {
    "MIL-STD-662F": lambda c: c["firearm_class"] == "rifle"
    and 600 <= c["velocity_mps"] < 1150,
    "STANAG-2920": lambda c: c["firearm_class"] == "rifle"
    and 600 <= c["velocity_mps"] < 1150,
    "NIJ-COND": lambda c: c["angle_deg"] >= 30,
    "NIJ-MULTIHIT": lambda c: c["case_kind"] == "named",
    "NOZERO": lambda c: c["case_kind"] == "named",
    "STATIC-FLAW": lambda c: c["case_kind"] == "named",
}
DOC_ONLY = {
    "DIN-52290": "superseded by EN 1063; its classes are the EN "
                 "classes' ancestors and add no condition (census)",
    "NIJ-0115.00": "stab resistance — not a ballistic standard; no "
                   "projectile packet exists to convert (census)",
    "MIL-DTL-12560/46100": "armor plate material specifications, "
                           "not system conditions (census)",
    "ATPD-2352": "transparent armor purchase description; its "
                 "testable content is EN 1063 / UL 752's (census)",
}
STANDARDS = (list(LEVEL_ENV) + list(BAND_ENV) + list(PROP_ENV)
             + list(DOC_ONLY))

CASES = {c["case_id"]: c for c in build_catalogue()}


def envelope(std):
    if std in LEVEL_ENV:
        return [c for c in CASES.values()
                if c["nij_level"] in LEVEL_ENV[std]]
    if std in BAND_ENV:
        lo, hi = BAND_ENV[std]
        return [c for c in CASES.values() if lo <= c["ke_j"] < hi]
    if std in PROP_ENV:
        return [c for c in CASES.values() if PROP_ENV[std](c)]
    return []


def main():
    fruns = load_csv(os.path.join(RES, "firearms-combined-runs.csv"))
    aruns = load_csv(os.path.join(RES, "artillery-runs.csv"))
    arows = load_csv(os.path.join(RES, "aegis-battery-rows.csv"))
    abase = load_csv(os.path.join(RES, "aegis-baselines.csv"))
    axis1 = {r["standard"]: r for r in load_csv(
        os.path.join(HERE, "..", "inputs", "axis1-standards.csv"))}
    combo_fire = load_json(os.path.join(COMBO, "results",
                                        "firearms-summary.json"))
    ext_packets = load_json(os.path.join(
        COMBO, "coverage-extension", "results", "packets-summary.json"))
    aegis_house = load_json(os.path.join(
        HERE, "..", "inputs", "aegis-house-battery-summary.json"))

    # ---------------- pre-flight ----------------
    pf = {}
    b_all = [r for r in fruns if r["config"] == "B"]
    c_all = [r for r in fruns if r["config"] == "C"]
    pf["firearms_B_vs_combination_test"] = (
        counts(b_all) == {s: combo_fire["B"][s] for s in STATUSES})
    pf["firearms_C_vs_combination_test"] = (
        counts(c_all) == {s: combo_fire["C"][s] for s in STATUSES})
    a_ok = True
    for m in METHODS:
        mine = counts([r for r in fruns
                       if r["config"] == "A" and r["method"] == m])
        ref = combo_fire["A"][m]
        a_ok &= mine == {s: ref[s] for s in STATUSES}
    pf["firearms_A_vs_standing_record"] = a_ok
    ab = [r for r in aruns if r["config"] == "B"]
    ac = [r for r in aruns if r["config"] == "C"]
    pf["artillery_B_vs_coverage_extension"] = (
        counts(ab) == {s: ext_packets["classes"]["artillery"]["B"][s]
                       for s in STATUSES})
    pf["artillery_C_vs_coverage_extension"] = (
        counts(ac) == {s: ext_packets["classes"]["artillery"]["C"][s]
                       for s in STATUSES})
    for bat, key in (("B05-GSR-Part-4", "B05"), ("B01-SF-1", "B01")):
        a_pass = sum(1 for r in arows
                     if r["battery"] == bat and r["config"] == "A"
                     and r["passed"] == "True")
        if key == "B01":
            # the house record's 503 includes B01's three baseline
            # tests; the catalogue re-grade carries 500 of them and
            # aegis-baselines.csv the other three.
            a_pass += sum(1 for r in abase if r["config"] == "A"
                          and r["passed"] == "True")
        pf[f"aegis_{key}_A_pass_vs_house_record"] = (
            a_pass == aegis_house["per_battery"][key]["pass"])
    base_a = [r for r in abase if r["config"] == "A"]
    pf["aegis_B01_baselines_A_pass"] = all(
        r["passed"] == "True" for r in base_a) and len(base_a) == 3
    env_ok = all(len(envelope(s)) == int(axis1[s]["envelope_cases"])
                 for s in STANDARDS if s not in DOC_ONLY)
    pf["envelopes_vs_stillpoint_suite"] = env_ok

    # ---------------- source 1: Stillpoint standards ----------------
    standards_out = []
    for std in STANDARDS:
        if std in DOC_ONLY:
            standards_out.append({"standard": std, "doc_only": True,
                                  "doc_reason": DOC_ONLY[std]})
            continue
        env = envelope(std)
        ids = {c["case_id"] for c in env}
        a_env = [r for r in fruns if r["config"] == "A"
                 and r["case_id"] in ids]
        b_env = [r for r in fruns if r["config"] == "B"
                 and r["case_id"] in ids]
        c_env = [r for r in fruns if r["config"] == "C"
                 and r["case_id"] in ids]
        pen_any = len({r["case_id"] for r in a_env
                       if r["status"] == "penetrated"})
        pe_out = [r for r in fruns if r["config"] == "A"
                  and r["method"] == "pressure_equilibrium"
                  and r["case_id"] not in ids]
        rec = {
            "standard": std, "envelope_cases": len(env),
            "static_certified_stop": int(
                axis1[std]["static_certified_stop"]),
            "motion_B": tally(b_env), "motion_C": tally(c_env),
            "C_states": {s: sum(1 for r in c_env if r["state"] == s)
                         for s in ("HELD AS BUILT", "INHERENT",
                                   "OPEN DEFECT")},
            "hiding": {
                "certified_cases_penetrated_by_at_least_one_"
                "standing_method": pen_any,
                "certified_cases_degraded_under_motion_C":
                    counts(c_env)["degraded"],
                "certified_cases_degraded_under_motion_B":
                    counts(b_env)["degraded"],
                "certified_cases_penetrated_under_motion":
                    counts(b_env)["penetrated"]
                    + counts(c_env)["penetrated"],
                "pe_stops_beyond_envelope": counts(pe_out)["stopped"],
            },
        }
        standards_out.append(rec)

    # STATIC-FLAW converted (full corpus): the static treatment
    # predicts arrival intact (the suite's static_retained_dyn =
    # 1.0 on every resting line); the flaw count is cases the
    # field cuts below half threat.
    flaw = {}
    for cfg, rows in (("B", b_all), ("C", c_all)):
        flaw[cfg] = sum(1 for r in rows
                        if float(r["threat_frac"]) < 0.5)

    # ---------------- source 2: Aegis batteries ----------------
    aegis_out = []
    for bat in ("B05-GSR-Part-4", "B01-SF-1"):
        rec = {"battery": bat}
        for cfg in ("A", "B", "C"):
            rows = [r for r in arows if r["battery"] == bat
                    and r["config"] == cfg]
            rec[cfg] = {
                "tests": len(rows),
                "pass": sum(1 for r in rows if r["passed"] == "True"),
                "fail": sum(1 for r in rows if r["passed"] != "True"),
                "verdicts": counts(rows),
                "retained": spread([float(r["retained_threat"])
                                    for r in rows]),
                "min_coherence": spread([float(r["min_coherence"])
                                         for r in rows]),
            }
        if bat == "B01-SF-1":
            rec["baselines"] = {}
            for cfg in ("A", "B", "C"):
                rows = [r for r in abase if r["config"] == cfg]
                rec["baselines"][cfg] = {
                    "pass": sum(1 for r in rows
                                if r["passed"] == "True"),
                    "tests": len(rows),
                    "lines": [{k: r[k] for k in
                               ("case_id", "name", "status_raw",
                                "state", "min_coherence",
                                "retained_threat")} for r in rows]}
            for cfg in ("A", "B", "C"):
                rec[cfg]["tests"] += rec["baselines"][cfg]["tests"]
                rec[cfg]["pass"] += rec["baselines"][cfg]["pass"]
                rec[cfg]["fail"] += (rec["baselines"][cfg]["tests"]
                                     - rec["baselines"][cfg]["pass"])
        aegis_out.append(rec)

    # ---------------- source 3: artillery ----------------
    art = {"cases": len({r["case_id"] for r in aruns})}
    for m in METHODS:
        art[f"A_{m}"] = tally([r for r in aruns if r["config"] == "A"
                               and r["method"] == m])
    art["B"] = tally(ab)
    art["C"] = tally(ac)
    art["C_states"] = {s: sum(1 for r in ac if r["state"] == s)
                       for s in ("HELD AS BUILT", "INHERENT",
                                 "OPEN DEFECT")}
    # cross-method disagreement at the standing configuration:
    by_case = {}
    for r in aruns:
        if r["config"] == "A":
            by_case.setdefault(r["case_id"], set()).add(r["status"])
    art["standing_method_disagreement_cases"] = sum(
        1 for s in by_case.values() if len(s) > 1)
    sub = {}
    for cls in sorted({r["firearm_class"] for r in aruns}):
        rows_b = [r for r in ab if r["firearm_class"] == cls]
        rows_c = [r for r in ac if r["firearm_class"] == cls]
        rows_pe = [r for r in aruns if r["config"] == "A"
                   and r["method"] == "pressure_equilibrium"
                   and r["firearm_class"] == cls]
        sub[cls] = {"cases": len(rows_b), "B": counts(rows_b),
                    "C": counts(rows_c),
                    "A_pressure_equilibrium": counts(rows_pe),
                    "B_retained": spread([float(r["threat_frac"])
                                          for r in rows_b]),
                    "C_retained": spread([float(r["threat_frac"])
                                          for r in rows_c])}
    art["sub_matrix"] = sub

    summary = {
        "threshold": 0.5618,
        "preflight": pf,
        "firearms_corpus": {"B": tally(b_all), "C": tally(c_all)},
        "standards": standards_out,
        "static_flaw_converted_full_corpus": flaw,
        "aegis_batteries": aegis_out,
        "artillery": art,
        "zero_audit": {
            "firearms": load_json(os.path.join(
                RES, "firearms-combined-audit.json")),
            "artillery": load_json(os.path.join(
                RES, "artillery-audit.json")),
            "aegis_baselines_fresh": load_json(os.path.join(
                RES, "aegis-audit.json")),
            "combination_registers_reused": ("the fusion catalogue "
                "re-grade reads the combination test's registers; "
                "that test's zero audit stands at 0 zeros over "
                "10,624 runs (its REPORT.md)."),
        },
    }
    with open(os.path.join(RES, "batteries-summary.json"), "w") as f:
        json.dump(summary, f, indent=2)

    with open(os.path.join(RES, "firearms-standards-converted.csv"),
              "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["standard", "envelope", "static_certified_stop",
                    "B_stopped", "B_degraded", "B_penetrated",
                    "B_retained_mean", "B_retained_std",
                    "C_stopped", "C_degraded", "C_penetrated",
                    "C_retained_mean", "C_retained_std",
                    "hidden_pen_by_any_standing", "hidden_deg_C",
                    "hidden_pe_stops_beyond"])
        for r in standards_out:
            if r.get("doc_only"):
                w.writerow([r["standard"], 0, "DOC-ONLY", "", "", "",
                            "", "", "", "", "", "", "", "", "", ""])
                continue
            w.writerow([r["standard"], r["envelope_cases"],
                        r["static_certified_stop"],
                        r["motion_B"]["stopped"], r["motion_B"]["degraded"],
                        r["motion_B"]["penetrated"],
                        r["motion_B"]["retained"]["mean"],
                        r["motion_B"]["retained"]["std"],
                        r["motion_C"]["stopped"], r["motion_C"]["degraded"],
                        r["motion_C"]["penetrated"],
                        r["motion_C"]["retained"]["mean"],
                        r["motion_C"]["retained"]["std"],
                        r["hiding"]["certified_cases_penetrated_by_at_"
                                    "least_one_standing_method"],
                        r["hiding"]["certified_cases_degraded_under_"
                                    "motion_C"],
                        r["hiding"]["pe_stops_beyond_envelope"]])

    with open(os.path.join(RES, "artillery-submatrix.csv"), "w",
              newline="") as f:
        w = csv.writer(f)
        w.writerow(["subclass", "cases", "A_PE_stopped", "A_PE_degraded",
                    "A_PE_penetrated", "B_stopped", "B_degraded",
                    "B_penetrated", "B_retained_mean", "B_retained_max",
                    "C_stopped", "C_degraded", "C_penetrated",
                    "C_retained_mean", "C_retained_max"])
        for cls, r in sub.items():
            w.writerow([cls, r["cases"],
                        r["A_pressure_equilibrium"]["stopped"],
                        r["A_pressure_equilibrium"]["degraded"],
                        r["A_pressure_equilibrium"]["penetrated"],
                        r["B"]["stopped"], r["B"]["degraded"],
                        r["B"]["penetrated"],
                        r["B_retained"]["mean"], r["B_retained"]["max"],
                        r["C"]["stopped"], r["C"]["degraded"],
                        r["C"]["penetrated"],
                        r["C_retained"]["mean"], r["C_retained"]["max"]])

    print(json.dumps(pf, indent=2))
    print("flaw:", flaw)
    print("artillery B/C:", counts(ab), counts(ac))


if __name__ == "__main__":
    main()
