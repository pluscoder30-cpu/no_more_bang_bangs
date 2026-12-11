"""PHI AEGIS STILLPOINT combination test — FUSION family.

Runs the Aegis 500-case catalogue (vendored import of the
fusion-shield engine, baselines, and catalogue — vendor/fusion/,
carried in this tree) at one drive
(argv: 4 or 8), gate 0.5618, under three configurations:

Usage: python3 src/run_fusion.py <drive> [BC]
  <drive>   4 or 8 — one drive per invocation; no single run
            covers both drives.
  BC        optional second argument: run configurations B and
            C only, and write the -v2 result files
            (results/fusion-runs-d<drive>-v2.csv and
            results/fusion-summary-d<drive>-v2.json) — the
            corrected-port records every reported number rests
            on. Without BC the run covers A, B, and C and writes
            the unsuffixed files.

  A  the Aegis shield alone: the native engine, Schumann mode 1
     (the standing form) — re-verification of the standing record;
  B  COMBINED, no nullification amplification: both shields'
     method sets composed in the plasma's own step. The Aegis
     inherence cancellation stands as the destructive-
     interference term (the same mechanism Stillpoint's DI
     carries — counted once, not twice). Stillpoint's other
     three methods enter as deltas on the Eq 1 field term, each
     evaluated on the same per-step quantities:
       dynamic equilibrium — g = a/(a + PHI^9) of the way from
         psi_hold toward psi_eq (fixed point WINDOW_FOOT);
       pressure equilibrium — psi_hold scaled by the plasma's
         retained-energy share (W/W0)^2, the direct analogue of
         the packet's (v/v0)^2 (there KE share IS (v/v0)^2);
       wave-field nodes — the standing-wave cancellation with
         node_strength in place of opposition, the plasma's
         transit coordinate its confinement clock
         x = (t/tau_E) * PHI^3 (one node spacing per confinement
         time).
  C  COMBINED + NULLIFICATION AMPLIFICATION: the combined shield
     in the matched dynamic-waveform form (per case, the Schumann
     mode nearest the plasma frequency), plus the correction
     loop (Chris, 2026-12-10 12:30): failed matches are located
     coherence/alignment defects, corrected by re-match over all
     five Schumann modes on actual runs; matched-and-held
     through correction stands INHERENT.

Status mapping to the shared verdicts: the Aegis classify()
stands as it stands — collapsed (husk band) = stopped,
quenched = degraded, sustained = penetrated. Retained threat for
this family is the burn's retained energy share:
total fusion energy of the driven run over its own resting run.

Writes results/fusion-runs-d<drive>.csv and
results/fusion-summary-d<drive>.json in THIS workspace (the
-v2 names under BC, above). The parent engine code stands in
vendor/fusion/ and is imported from there; nothing outside
this tree is read.
"""

import csv
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "results")
sys.path.insert(0, os.path.join(HERE, "..", "vendor", "fusion"))

import numpy as np

import field_physics as fp
from baselines import (ALPHA_FRACTION, KEV_J, bremsstrahlung_w,
                       fusion_power_w, reactivity_dt)
from catalogue import build_catalogue
from engine import Simulation, classify
from run500 import baseline_for

ALIGN_FLOOR = fp.PHI**-3
COUPLE_FLOOR = fp.COHERENCE_FLOOR
MODES = (1, 2, 3, 4, 5)
STATUS_MAP = {"collapsed (husk band)": "stopped", "quenched": "degraded",
              "sustained": "penetrated"}

ZERO_AUDIT = {"coherence": 0, "stored_energy": 0, "burn_output": 0,
              "min_coherence": 1.0}


class CombinedSimulation(Simulation):
    """The native Aegis stepper with the Eq 1 field term composed
    from both shields' method sets. Every other line of the step —
    the ladder, Operator 004, the Eq 2 gate, the energy update,
    the floors, the burn waveform — is the native engine's,
    unchanged."""

    def step(self):
        b = self.baseline
        k = self.step_index
        t = k * self.dt

        psi_norm = fp.waveform(k) * fp.streaming_carrier_norm(t)
        amp_factor = fp.coherence_amplifier_factor(psi_norm, self.coherence)
        drive_eff = self.drive
        if self.driven:
            drive_eff = self.drive * fp.trigger_factor(self.coherence)
        a_delivered = (
            fp.delivered_amplitude(drive_eff)
            * self.mode["rel_amp"]
            * amp_factor
        )
        self.shield = fp.shield_field(k, t, drive_eff, self.mode,
                                      self.coherence)
        theta_s = fp.shield_phase(k, t, self.mode, self.coherence)
        theta_p = fp.plasma_phase(t, b.f_plasma_hz)
        opposition = fp.operator_opposition(theta_s, theta_p, t)

        delta = self.dt / b.tau_e
        psi_hold = b.c0 / (fp.PHI**3 * delta)
        # Aegis / destructive interference (one mechanism, once):
        psi_cancel = a_delivered * opposition * self.ratio * self.coherence
        # Dynamic equilibrium (Stillpoint port):
        g = a_delivered / (a_delivered + fp.PHI**9)
        psi_eq = fp.WINDOW_FOOT / (fp.PHI**3 * delta)
        delta_de = g * (psi_eq - psi_hold)
        # Pressure equilibrium (Stillpoint port): the holding term
        # weakens with the retained-energy share, as the packet's
        # weakens with (v/v0)^2. The share is capped at 1: in the
        # packet engine v never exceeds v0 (the method only slows
        # the packet), so the retained share is <= 1 BY
        # CONSTRUCTION there. The plasma's W is not bounded by W0
        # — auxiliary heating can drive it far above — and the
        # uncapped port turned this delta into a coherence
        # AMPLIFIER on GAMMA 10 / PLUM and RT-1 in the first pass
        # (defect named in REPORT.md; first-pass outputs kept as
        # fusion-*-v1). The cap is the faithful port: a retained
        # share cannot exceed the whole.
        share = (min(self.w, b.w0_j) / b.w0_j) ** 2
        delta_pe = psi_hold * (share - 1.0)
        # Wave-field nodes (Stillpoint port): node_strength in
        # place of opposition; transit coordinate the confinement
        # clock, one PHI^3 spacing per confinement time:
        x_node = (t / b.tau_e) * fp.PHI**3
        cyc = 0.5 + 0.5 * math.cos(2.0 * math.pi * x_node / fp.PHI**3)
        coupling = fp.WAVEFORM_MIN + (1.0 - fp.WAVEFORM_MIN) * cyc
        node_strength = (1.0 - coupling) + fp.COHERENCE_FLOOR
        delta_nodes = -a_delivered * node_strength * self.ratio \
            * self.coherence

        psi_total = psi_hold - psi_cancel + delta_de + delta_pe \
            + delta_nodes
        self.coherence = (
            (1.0 / fp.PHI) * self.coherence + fp.PHI * delta * psi_total
        )
        self.coherence = min(max(self.coherence, fp.COHERENCE_FLOOR), 1.0)

        tau_eff = b.tau_e * fp.coherence_gate_factor(
            self.coherence, u=t / b.tau_e
        )
        if b.power_degradation:
            p_heat = b.p_aux_w + ALPHA_FRACTION * self.p_fus_w
            tau_eff *= (b.p_aux_w / p_heat) ** 0.69
        if b.inertial:
            tau_eff *= math.sqrt(b.t_kev / self.t_kev)

        n_eff = b.n_m3 * self.fuel
        self.fuel -= 0.5 * b.n_m3 * reactivity_dt(self.t_kev) \
            * self.fuel**2 * self.dt
        self.fuel = max(self.fuel, fp.COHERENCE_FLOOR)
        p_alpha = ALPHA_FRACTION * self.p_fus_w
        p_loss = self.w / tau_eff + bremsstrahlung_w(
            n_eff, self.t_kev, b.volume_m3)
        self.w += (b.p_aux_w + p_alpha - p_loss) * self.dt
        self.w = max(self.w, b.w0_j * fp.COHERENCE_FLOOR)
        self.t_kev = self.w / (3.0 * b.n_m3 * KEV_J * b.volume_m3)
        self.p_fus_w = fusion_power_w(n_eff, self.t_kev, b.volume_m3)

        burn_wave = fp.WAVEFORM_MIN + (1.0 - fp.WAVEFORM_MIN) * (
            0.5 + 0.5 * math.cos(theta_p)
        )
        p_out_w = self.p_fus_w * burn_wave

        self.step_index += 1
        return {
            "step": k,
            "t_s": t,
            "shield_field": self.shield,
            "coherence": self.coherence,
            "t_kev": self.t_kev,
            "w_j": self.w,
            "p_fus_w": self.p_fus_w,
            "p_out_w": p_out_w,
            "opposition": opposition,
        }


def audit(arr):
    ZERO_AUDIT["coherence"] += int(np.sum(arr["coherence"] == 0.0))
    ZERO_AUDIT["stored_energy"] += int(np.sum(arr["w_j"] == 0.0))
    ZERO_AUDIT["burn_output"] += int(np.sum(arr["p_out_w"] == 0.0))
    ZERO_AUDIT["min_coherence"] = min(ZERO_AUDIT["min_coherence"],
                                      float(np.min(arr["coherence"])))


def grade_run(b, arr, s, resting):
    status_raw = classify(s, resting)
    retained = s["total_fusion_energy_mj"] / resting[
        "total_fusion_energy_mj"]
    opp = float(np.mean(arr["opposition"]))
    kappa = b.c0 - s["min_coherence"]
    if opp < ALIGN_FLOOR:
        defect = "alignment"
    elif kappa < COUPLE_FLOOR:
        defect = "coherence"
    else:
        defect = ""
    grade = ("1-matched-and-held" if not defect and status_raw != "sustained"
             else "3-failed-to-match" if defect
             else "2-matched-did-not-hold")
    return {"status_raw": status_raw, "status": STATUS_MAP[status_raw],
            "grade": grade, "defect": defect, "retained": retained,
            "energy_mj": s["total_fusion_energy_mj"],
            "min_coherence": s["min_coherence"],
            "final_coherence": s["final_coherence"],
            "mean_opposition": opp, "kappa": kappa}


def rank(r):
    return ({"stopped": 0, "degraded": 1, "penetrated": 2}[r["status"]],
            0 if r["grade"] == "1-matched-and-held" else 1,
            0 if not r["defect"] else 1,
            r["retained"])


FIELDS = ["config", "case_id", "name", "device_class", "mode_n",
          "status", "status_raw", "grade", "defect", "state",
          "retained_threat", "energy_mj", "min_coherence",
          "final_coherence", "mean_opposition", "kappa"]


def main():
    drive = float(sys.argv[1])
    bc_only = len(sys.argv) > 2 and sys.argv[2] == "BC"
    suffix = "-v2" if bc_only else ""
    tag = f"d{int(drive)}"
    t0 = time.time()
    rows = []
    catalogue = build_catalogue()

    def emit(config, row, b, r, mode_n, state=""):
        rows.append({
            "config": config, "case_id": row["case_id"],
            "name": row["name"], "device_class": row["device_class"],
            "mode_n": mode_n, "status": r["status"],
            "status_raw": r["status_raw"], "grade": r["grade"],
            "defect": r["defect"], "state": state,
            "retained_threat": r["retained"], "energy_mj": r["energy_mj"],
            "min_coherence": r["min_coherence"],
            "final_coherence": r["final_coherence"],
            "mean_opposition": r["mean_opposition"], "kappa": r["kappa"]})

    def run(sim_cls, b, mode_n):
        sim = sim_cls(b, mode_n=mode_n, drive_amplitude=drive)
        arr, s = sim.run()
        audit(arr)
        return arr, s

    n_held = n_inh = n_open = trials = 0
    for i, row in enumerate(catalogue, start=1):
        b = baseline_for(row)
        arr0, resting = Simulation(b).run()
        audit(arr0)

        if not bc_only:
            arr, s = run(Simulation, b, 1)
            emit("A", row, b, grade_run(b, arr, s, resting), 1)

        arr, s = run(CombinedSimulation, b, 1)
        emit("B", row, b, grade_run(b, arr, s, resting), 1)

        init_mode = fp.nearest_mode(b.f_plasma_hz)["n"]
        arr, s = run(CombinedSimulation, b, init_mode)
        init = grade_run(b, arr, s, resting)
        emit("C-initial", row, b, init, init_mode)
        if init["grade"] == "1-matched-and-held":
            n_held += 1
            emit("C", row, b, init, init_mode, "HELD AS BUILT")
        else:
            best = init
            best_mode = init_mode
            for mode_n in MODES:
                if mode_n == init_mode:
                    continue
                arr, s = run(CombinedSimulation, b, mode_n)
                r = grade_run(b, arr, s, resting)
                trials += 1
                if rank(r) < rank(best):
                    best, best_mode = r, mode_n
            if best is not init and best["grade"] == "1-matched-and-held":
                n_inh += 1
                emit("C", row, b, best, best_mode, "INHERENT")
            else:
                n_open += 1
                emit("C", row, b, best, best_mode, "OPEN DEFECT")
        if i % 50 == 0 or i == len(catalogue):
            print(f"[{i}/{len(catalogue)}] drive {drive} "
                  f"[{time.time()-t0:.0f}s]", flush=True)

    with open(os.path.join(OUT, f"fusion-runs-{tag}{suffix}.csv"), "w",
              newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    def tally(config):
        sel = [r for r in rows if r["config"] == config]
        out = {"stopped": 0, "degraded": 0, "penetrated": 0}
        for r in sel:
            out[r["status"]] += 1
        out["mean_retained_threat"] = (
            float(np.mean([r["retained_threat"] for r in sel]))
            if sel else None)
        return out

    summary = {
        "family": "fusion", "drive": drive,
        "threshold": fp.COHERENCE_THRESHOLD,
        "cases": len(catalogue),
        "A": tally("A") if not bc_only else "not re-run in v2 (v1 A stands — native engine, unaffected by the port defect)", "B": tally("B"), "C": tally("C"),
        "C_initial_matched": tally("C-initial"),
        "C_states": {"held_as_built": n_held, "inherent": n_inh,
                     "open_defect": n_open, "correction_trials": trials},
        "zero_audit": ZERO_AUDIT,
        "elapsed_s": time.time() - t0,
    }
    with open(os.path.join(OUT, f"fusion-summary-{tag}{suffix}.json"),
              "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
