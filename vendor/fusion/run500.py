"""Batch runner — the shield against all 500 catalogue cases.

For every case in data/cases-500.csv, three runs through the existing
engine, all on Schumann mode 1 (7.83 Hz):

  resting   — the shield at its resting waveform (the control; the
              field is never zeroed — zero does not exist)
  drive 4   — mode 1 at CPU drive 4
  drive 8   — mode 1 at CPU drive 8 (full drive)

Each driven run is classified against its own resting run by the
engine's existing classify(). Writes results/results-500.csv (one row
per case) and results/summary-500.json (aggregates for the report).

Run:  python3 src/run500.py [--limit N] [--threshold corpus|spoken]
Deterministic: the engine has no stochastic elements.
"""

import argparse
import csv
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import field_physics as fp
from baselines import Baseline
from catalogue import build_catalogue
from engine import Simulation, classify

RESULTS_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "results")
DRIVES = (4.0, 8.0)
INERTIAL_CLASSES = ("icf", "zpinch")


def baseline_for(row):
    cls = row["device_class"]
    return Baseline(
        name=row["name"],
        kind=cls,
        n_m3=row["n_m3"],
        t_kev=row["t_kev"],
        tau_e=row["tau_e_s"],
        volume_m3=row["volume_m3"],
        b_tesla=row["b_tesla"],
        p_aux_w=row["p_aux_w"],
        duration_s=row["duration_s"],
        power_degradation=(cls == "tokamak"),   # IPB98: tokamaks only
        inertial=(cls in INERTIAL_CLASSES),     # tau ~ r/c_s (research)
        design_p_fus_mw=row["design_p_fus_mw"],
    )


def run_case(row):
    b = baseline_for(row)
    _, resting = Simulation(b).run()
    out = {
        "case_id": row["case_id"], "case_kind": row["case_kind"],
        "name": row["name"], "device_class": row["device_class"],
        "lawson_met": row["lawson_met"],
        "standards_met": row["standards_met"],
        "standards_applicable": row["standards_applicable"],
        "resting_min_coherence": resting["min_coherence"],
        "resting_energy_mj": resting["total_fusion_energy_mj"],
    }
    for drive in DRIVES:
        _, s = Simulation(b, mode_n=1, drive_amplitude=drive).run()
        tag = f"d{int(drive)}"
        out[f"{tag}_status"] = classify(s, resting)
        out[f"{tag}_min_coherence"] = s["min_coherence"]
        out[f"{tag}_final_coherence"] = s["final_coherence"]
        out[f"{tag}_energy_mj"] = s["total_fusion_energy_mj"]
        out[f"{tag}_energy_cut_pct"] = (
            100.0 * (1.0 - s["total_fusion_energy_mj"]
                     / resting["total_fusion_energy_mj"]))
    return out


def main():
    parser = argparse.ArgumentParser(description="Shield vs the 500 catalogue cases")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--threshold", choices=("corpus", "spoken"),
                        default="spoken",
                        help="coherence threshold: spoken 0.5618 (default, "
                             "Chris's ruling 2026-12-08) or corpus 0.563263")
    parser.add_argument("--out", default=None,
                        help="output CSV (default results/results-500-<threshold>.csv)")
    parser.add_argument("--summary-out", default=None,
                        help="summary JSON (default results/summary-500-<threshold>.json)")
    args = parser.parse_args()
    fp.set_coherence_threshold(
        fp.C_CONSCIOUSNESS if args.threshold == "corpus"
        else fp.COHERENCE_THRESHOLD_SPOKEN)
    print(f"threshold: {fp.COHERENCE_THRESHOLD} ({args.threshold})")
    limit = args.limit
    rows = build_catalogue()
    if limit:
        rows = rows[:limit]
    results = []
    t0 = time.time()
    for i, row in enumerate(rows, start=1):
        results.append(run_case(row))
        if i % 25 == 0 or i == len(rows):
            print(f"[{i}/{len(rows)}] {time.time() - t0:.0f}s", flush=True)

    csv_path = args.out or os.path.join(
        RESULTS_DIR, f"results-500-{args.threshold}.csv")
    with open(csv_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        writer.writeheader()
        for r in results:
            writer.writerow({k: (f"{v:.6g}" if isinstance(v, float) else v)
                             for k, v in r.items()})

    def tally(key):
        out = {}
        for r in results:
            out[r[key]] = out.get(r[key], 0) + 1
        return out

    def by_class(key):
        out = {}
        for r in results:
            out.setdefault(r["device_class"], {})
            out[r["device_class"]][r[key]] = \
                out[r["device_class"]].get(r[key], 0) + 1
        return out

    summary = {
        "threshold": fp.COHERENCE_THRESHOLD,
        "cases": len(results),
        "named": sum(1 for r in results if r["case_kind"] == "named"),
        "variants": sum(1 for r in results if r["case_kind"] == "variant"),
        "drive4": tally("d4_status"),
        "drive8": tally("d8_status"),
        "drive4_by_class": by_class("d4_status"),
        "drive8_by_class": by_class("d8_status"),
        "not_quenched_drive8": [
            {"case_id": r["case_id"], "name": r["name"],
             "device_class": r["device_class"],
             "d8_min_coherence": r["d8_min_coherence"],
             "d8_final_coherence": r["d8_final_coherence"],
             "d8_energy_cut_pct": r["d8_energy_cut_pct"]}
            for r in results if r["d8_status"] == "sustained"
        ],
        "not_quenched_drive4": [
            {"case_id": r["case_id"], "name": r["name"],
             "device_class": r["device_class"]}
            for r in results if r["d4_status"] == "sustained"
        ],
        # No elapsed_s in the summary file: a results artifact must
        # be byte-reproducible — a wall-clock field made the JSON
        # differ on every run (judge-pass fix, 2026-12-08). The
        # elapsed time is printed to stdout below instead.
    }
    summary_path = args.summary_out or os.path.join(
        RESULTS_DIR, f"summary-500-{args.threshold}.json")
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps({k: summary[k] for k in
                      ("cases", "named", "variants", "drive4", "drive8")},
                     indent=2))
    print(f"elapsed: {time.time() - t0:.1f}s")
    print(f"Wrote {csv_path}")


if __name__ == "__main__":
    main()
