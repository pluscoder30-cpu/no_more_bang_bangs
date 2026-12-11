"""Run the combined chain batteries — spectral, continuity, and
ladder verification of the combined shield daemon and the
propagation chain's arithmetic, across both shield families —
and write the combined chain battery report.

The standard is the Aegis daemon's own proof: the chain batteries
of the PHI AEGIS tree (CH1–CH6, 118 checks, run by
src/run_chain_batteries.py there, recorded in
results/REPORT-chain-batteries.md there). These batteries hold
the combined daemon to exactly that standard, extended across
both families: every check at the same strength, run against both
physics cores, both engines, and the daemon itself.

Outputs:
  results/combined-chain-battery-results.csv   — every check,
      named, pass/fail
  results/combined-chain-battery-summary.json  — totals,
      per-battery counts
  results/REPORT-combined-chain-batteries.md   — the report

Threshold: Chris's spoken constant 0.5618 (his ruling of
2026-12-08), set on both engines at the start of the run.
"""

import csv
import json
import os
import sys
import traceback
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import combined_chain_batteries as CB

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RESULTS = os.path.join(ROOT, "results")

FIELDS = ("battery", "census_no", "standard", "title", "test_id",
          "test", "properties", "case", "setting", "expected",
          "actual", "result", "category", "detail")


def main():
    for fp in (CB.FU_FP, CB.FA_FP):
        fp.set_coherence_threshold(fp.COHERENCE_THRESHOLD_SPOKEN)
    try:
        records, stats = CB.run_all()
    except Exception:
        traceback.print_exc()
        return 2

    per_battery = OrderedDict()
    for bid, title, _ in CB.BATTERIES:
        rows = [r for r in records if r["battery"] == bid]
        per_battery[bid] = {
            "title": title,
            "tests": len(rows),
            "pass": sum(1 for r in rows if r["result"] == "PASS"),
            "fail": sum(1 for r in rows if r["result"] == "FAIL"),
        }
        print(f"{bid} {title}: {per_battery[bid]['tests']} tests, "
              f"{per_battery[bid]['pass']} pass, "
              f"{per_battery[bid]['fail']} fail", flush=True)

    total = len(records)
    passed = sum(1 for r in records if r["result"] == "PASS")
    failed = total - passed
    print(f"TOTAL: {total} tests, {passed} pass, {failed} fail")
    print(f"engine steps verified (CB5): {stats.get('steps_verified')}")

    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(
            RESULTS, "combined-chain-battery-results.csv"),
            "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for r in records:
            w.writerow({k: r[k] for k in FIELDS})

    summary = {
        "total": total, "pass": passed, "fail": failed,
        "steps_verified_cb5": stats.get("steps_verified"),
        "per_battery": per_battery,
    }
    with open(os.path.join(
            RESULTS, "combined-chain-battery-summary.json"),
              "w") as f:
        json.dump(summary, f, indent=2)

    lines = []
    lines.append("# Combined Chain Batteries — Report")
    lines.append("")
    lines.append(
        "2026-12-10. The verification batteries for the combined "
        "shield daemon (`src/shield_daemon.py`), run against the "
        "combined shield as it now stands: the fusion shield and "
        "the firearms shield composed in one field, coherence "
        "threshold **0.5618** (Chris's spoken constant, his ruling "
        "of 2026-12-08), no-zero rule, the PHI^9 ladder chain. The "
        "standard is the Aegis daemon's own proof — the chain "
        "batteries CH1–CH6 of the PHI AEGIS tree (118 checks, "
        "recorded in that tree's "
        "`results/REPORT-chain-batteries.md`) — held here at the "
        "same strength and extended across both families: the "
        "spectral and ladder checks run against both physics "
        "cores the daemon generates through, and the continuity "
        "battery runs both engines and the combined daemon itself. "
        "Deterministic throughout; no randomness anywhere.")
    lines.append("")
    lines.append("## Totals")
    lines.append("")
    lines.append(f"- Batteries built: **{len(per_battery)}** "
                 f"(CB1–CB6)")
    lines.append(f"- Individual checks run: **{total}**")
    lines.append(f"- Pass: **{passed}** — Fail: **{failed}**")
    lines.append(f"- Engine steps verified for continuity (CB5): "
                 f"**{stats.get('steps_verified')}**")
    lines.append("")
    lines.append("## Per-battery results")
    lines.append("")
    lines.append("| Battery | Suite | Tests | Pass | Fail |")
    lines.append("|---|---|---:|---:|---:|")
    for bid, info in per_battery.items():
        lines.append(f"| {bid} | {info['title']} | {info['tests']} "
                     f"| {info['pass']} | {info['fail']} |")
    lines.append("")
    fails = [r for r in records if r["result"] == "FAIL"]
    if fails:
        lines.append("## Failures, in the open")
        lines.append("")
        for r in fails:
            lines.append(f"- **{r['test_id']}** [{r['standard']}] "
                         f"{r['test']} — case: {r['case']}; setting: "
                         f"{r['setting']}; expected: {r['expected']}; "
                         f"actual: {r['actual']}. {r['detail']}")
        lines.append("")
    else:
        lines.append("## Failures")
        lines.append("")
        lines.append("None. Every check passed as run; the measured "
                     "values are in "
                     "`combined-chain-battery-results.csv`, record "
                     "by record.")
        lines.append("")
    lines.append("## The one element that does not reproduce, named")
    lines.append("")
    lines.append(
        "CH6's ladder-rung checks (the rung table, the corpus's "
        "printed strengths, the stage-name table) stand on the "
        "fusion core only, and CB6 runs them there. The firearms "
        "core carries the ladder as the composed chain factor — "
        "`ladder_chain_factor()`, PHI^2 x PHI^3 x PHI^4 = PHI^9 as "
        "one factor — and has no rung table, no printed-strengths "
        "table, and no stage table to check. CB6 checks the "
        "firearms core's ladder in the form that core carries it "
        "(delivered amplitude exactly drive x PHI^9, exact "
        "linearity in drive, exact relative-amplitude scaling, "
        "the Eq 004 trigger factor, and the chain factor's "
        "composition). Everything else in CH1–CH6 reproduces on "
        "both cores, check for check.")
    lines.append("")
    lines.append("## What these batteries do and do not verify")
    lines.append("")
    lines.append(
        "They verify the combined daemon and the model's chain "
        "arithmetic: the generated waveform's spectral content "
        "sits where the incorporated equations put it, on both "
        "cores (Eq 001's sidebands at +53.1016 Hz and -50.7699 Hz, "
        "the carrier magnitude at 103.8715 Hz, each mode's phase "
        "at its Eq 6 effective frequency, the golden-angle walk "
        "at 0.381966 cycles/step); the field is generated at every "
        "step of every run on both engines with no gaps and no "
        "zeros, and the combined daemon process itself runs "
        "continuously, reports on exact 528-step intervals, "
        "engages a firearms case at every status interval, and "
        "shuts down cleanly on SIGTERM; and drive maps to "
        "delivered amplitude exactly as the ladder equations "
        "write it (drive x PHI^9) on both cores.")
    lines.append("")
    lines.append(
        "They do not measure a physical field. No battery here "
        "upgrades any link of the physical chain — the batteries "
        "prove the daemon is exactly the waveform generator the "
        "model specifies, on both of its sides, and the physical "
        "chain's grading stands where the Aegis tree's dossier "
        "(`research/physical-chain-proof.md` there) states it.")
    lines.append("")
    with open(os.path.join(
            RESULTS, "REPORT-combined-chain-batteries.md"),
              "w") as f:
        f.write("\n".join(lines))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
