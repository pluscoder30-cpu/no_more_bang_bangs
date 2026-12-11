"""The simulation engine — one stepper for a projectile packet
crossing the shield's interaction zone, used by the catalogue runner
(src/run500.py), the batteries (src/batteries.py), and the daemon
(src/shield_daemon.py).

The packet is a coherent kinetic packet in Chris's physics: mass and
velocity (design numbers), and a coherence C — the degree to which
the packet holds together as one directed slug. C0 is assigned by
the project's stated rule (catalogue.py): from the packet's energy
density at its face, r/(1+r) form as in the AEGIS baselines.

Per step (position-stepped across the zone, N = 1056 steps):
  1. the shield waveform is generated and delivered through the
     ladder (net PHI^9), amplified through its own coherence by
     Operator 004, the drive entering in Eq 004's trigger form;
  2. the packet's phase is taken at its characteristic frequency
     (spin/transit — an imposed, rifled waveform);
  3. the chosen METHOD contributes the field term psi and any
     velocity factor (src/methods.py);
  4. coherence updates by the Eq 1 carrier recursion, floored at
     phi^-6 — a dispersed packet oscillates at its floor, it is
     never zeroed;
  5. velocity updates by the method's factor, floored at v0*phi^-6
     — a stopped packet creeps at its waveform floor, never zero.

HARD RULE: zero does not exist. A unit test asserts no simulated
quantity ever equals exactly 0.0 across a full run.
"""

import math

import numpy as np

import field_physics as fp
from methods import METHOD_FUNCS

STEPS_PER_RUN = 1056  # 528 x 2 — the field clock, sampled 2x


class PacketSimulation:
    """One projectile packet under one method at one drive."""

    def __init__(self, case, method, drive_amplitude=None, mode_n=1):
        if method not in METHOD_FUNCS:
            raise ValueError(f"unknown method: {method}")
        self.case = case
        self.method = method
        self.mode = fp.mode_by_n(mode_n)
        self.driven = drive_amplitude is not None
        self.drive = fp.RESTING_DRIVE if drive_amplitude is None \
            else float(drive_amplitude)

        c = case
        self.v0 = c["velocity_mps"]
        self.v = self.v0
        self.coherence = c["c0"]
        # Obliquity: the path through the zone lengthens by 1/cos,
        # and the normal (penetrating) share of the energy falls by
        # cos^2 — both recorded, both applied (catalogue notes §3).
        cos_a = math.cos(math.radians(c["angle_deg"]))
        self.zone_m = c["distance_m"] / max(cos_a, fp.COHERENCE_FLOOR)
        self.dx = self.zone_m / STEPS_PER_RUN
        self.x = 0.0
        self.step_index = 0
        self.tau_f = self.zone_m / self.v0       # initial transit time
        self.t = 0.0

        self.i_shield = fp.inherence(self.mode["freq_hz"], "shield", self.mode)
        self.i_packet = fp.inherence(c["f_char_hz"], "packet")
        self.ratio = fp.inherence_ratio(self.i_shield, self.i_packet)
        self.shield = fp.shield_field(0, 0.0, self.drive, self.mode)

    def step(self):
        c = self.case
        k = self.step_index
        dt = self.dx / self.v
        self.t += dt
        delta = dt / self.tau_f

        psi_norm = fp.waveform(k) * fp.streaming_carrier_norm(self.t)
        amp_factor = fp.coherence_amplifier_factor(psi_norm, self.coherence)
        drive_eff = self.drive
        if self.driven:
            drive_eff = self.drive * fp.trigger_factor(self.coherence)
        a_delivered = (fp.delivered_amplitude(drive_eff)
                       * self.mode["rel_amp"] * amp_factor)
        self.shield = fp.shield_field(k, self.t, drive_eff, self.mode,
                                      self.coherence)
        theta_s = fp.shield_phase(k, self.t, self.mode, self.coherence)
        theta_p = math.fmod(2.0 * math.pi * c["f_char_hz"] * self.t,
                            2.0 * math.pi)
        opposition = fp.operator_opposition(theta_s, theta_p, self.t)

        psi_hold = c["c0"] / (fp.PHI**3 * delta)
        ctx = {
            "a_delivered": a_delivered, "opposition": opposition,
            "ratio": self.ratio, "coherence": self.coherence,
            "psi_hold": psi_hold, "delta": delta,
            "c_eq": fp.WINDOW_FOOT, "v": self.v, "v0": self.v0,
            "sectional": c["sectional_kg_m2"], "x": self.x,
        }
        psi, v_factor = METHOD_FUNCS[self.method](ctx)

        self.coherence = (1.0 / fp.PHI) * self.coherence \
            + fp.PHI * delta * psi
        # Floor: the coherence waveform minimum (phi^-6). Never zero.
        self.coherence = min(max(self.coherence, fp.COHERENCE_FLOOR), 1.0)

        self.v *= v_factor
        # Floor: the velocity waveform minimum (v0 x phi^-6). A
        # stopped packet creeps at its floor; it never reaches zero.
        self.v = max(self.v, self.v0 * fp.COHERENCE_FLOOR)

        self.x += self.dx
        self.step_index += 1
        return {
            "step": k, "t_s": self.t, "x_m": self.x,
            "shield_field": self.shield, "coherence": self.coherence,
            "v_mps": self.v, "opposition": opposition,
        }

    def run(self, steps=STEPS_PER_RUN):
        rows = [self.step() for _ in range(steps)]
        arr = {key: np.array([r[key] for r in rows], dtype=float)
               for key in rows[0]}
        return arr, summarize(self.case, arr)


def summarize(case, arr):
    c = arr["coherence"]
    v = arr["v_mps"]
    ke_frac = (v[-1] / case["velocity_mps"])**2
    return {
        "case_id": case["case_id"],
        "min_coherence": float(np.min(c)),
        "final_coherence": float(c[-1]),
        "final_v_mps": float(v[-1]),
        "ke_frac": float(ke_frac),
        "threat_frac": float(ke_frac * c[-1] / case["c0"]),
        "frac_time_below_threshold": float(
            np.mean(c < fp.COHERENCE_THRESHOLD)),
        "frac_time_in_husk_band": float(np.mean(c < fp.HUSK_THRESHOLD)),
    }


def classify(summary):
    """stopped   — coherence into the husk band (< 0.3642) or the
                   packet's kinetic share under a tenth: dispersed.
       degraded  — coherence below the gate (0.5618) at the plane, or
                   kinetic share halved: arrives broken, not a slug.
       penetrated— arrives coherent with its energy: the shield did
                   not stop this packet at this drive."""
    if summary["final_coherence"] < fp.HUSK_THRESHOLD \
            or summary["ke_frac"] < 0.10:
        return "stopped"
    if summary["final_coherence"] < fp.COHERENCE_THRESHOLD \
            or summary["ke_frac"] < 0.50:
        return "degraded"
    return "penetrated"
