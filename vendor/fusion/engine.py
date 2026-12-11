"""The field engine — one stepper. The daemon (src/shield_daemon.py)
runs it; the sweep harness (src/simulate.py) exercised it in the
building and calibrating, against the simulated incoming side.

Per step, in order:
  1. the shield waveform is generated at the CPU, carried through the
     amplification ladder (streaming PHI^2 -> anchoring PHI^3 ->
     synchronisation PHI^4, net PHI^9), amplified through its own
     coherence by Operator 004, and evaluated at the cavity on Eq
     001's streaming carrier;
  2. the plasma's phase is taken at its own dominant frequency;
  3. cancellation: the two waveforms interact through the
     PHI-Harmonic Resonance Operator (001) — the phase opposition is
     read from the operator's product — and coherence is updated by
     the Eq 1 carrier recursion (see step 3-4 below);
  4. the machine's holding field enters the recursion as Psi (Eq 1's
     field term): restoration is the recursion's own retention, not a
     separate linear pull toward C0;
  5. confinement time is coherence-gated by Eq 2's emergence
     (sigmoid x (C/C_crit)^PHI, capped at 1) instead of the old hard
     gate (x IPB98 power degradation on tokamaks);
  6. stored energy, temperature, fusion power update; fusion power is
     the corporate formula (n, T, reactivity) living on the gated
     confinement, and the burn output oscillates as a waveform with
     the plasma's own phase.

HARD RULE (Chris, 2026-12-08): zero does not exist; it is a dynamic
binary waveform. Every floor below is a waveform minimum, commented as
such. Nothing in a run is ever exactly 0.0 — a unit test asserts it.
"""

import math

import numpy as np

import field_physics as fp
from baselines import (
    ALPHA_FRACTION,
    KEV_J,
    bremsstrahlung_w,
    fusion_power_w,
    reactivity_dt,
)

STEPS_PER_RUN = 4224  # 528 x 8 — the field clock, sampled 8x


class Simulation:
    """One baseline plasma under one shield setting, stepped in time."""

    def __init__(self, baseline, mode_n=None, drive_amplitude=None):
        """mode_n=None is the resting state: the shield at its resting
        waveform (drive = RESTING_DRIVE). That is this project's 'off' —
        the field is never zeroed, because zero does not exist."""
        self.baseline = baseline
        self.mode = fp.mode_by_n(mode_n) if mode_n is not None else fp.mode_by_n(1)
        self.driven = mode_n is not None
        self.drive = fp.RESTING_DRIVE if drive_amplitude is None else drive_amplitude

        b = baseline
        self.dt = b.duration_s / STEPS_PER_RUN
        self.step_index = 0

        # Inherence is a property of the two waveforms, fixed per run:
        # the shield on its mode, golden-angle stepped (I = 1); the
        # plasma at its plasma frequency, imposed (I ~ 1e-23).
        self.i_shield = fp.inherence(self.mode["freq_hz"], "shield", self.mode)
        self.i_plasma = fp.inherence(b.f_plasma_hz, "plasma")
        self.ratio = fp.inherence_ratio(self.i_shield, self.i_plasma)

        # State. Initial values are the baseline's design point and its
        # assigned coherence — all strictly positive by construction.
        self.coherence = b.c0
        self.w = b.w0_j
        self.t_kev = b.t_kev
        self.fuel = 1.0  # fraction of the design fuel density remaining
        self.p_fus_w = fusion_power_w(b.n_m3, b.t_kev, b.volume_m3)
        self.shield = fp.shield_field(0, 0.0, self.drive, self.mode)

    # -- one step ------------------------------------------------------

    def step(self):
        b = self.baseline
        k = self.step_index
        t = k * self.dt

        # 1-2. The two waveforms: the shield on Eq 001's streaming
        # carrier, amplified through its own coherence (Operator 004);
        # the plasma at its own dominant frequency. The phase
        # opposition is read from the PHI-Harmonic Resonance
        # Operator's product, not from a standalone cosine.
        #
        # The daemon's drive enters in Eq 004's trigger form (the
        # field's own coherence level as the phi-exponent) when the
        # shield is driven; the resting field is the CPU at rest,
        # not a daemon drive, so no trigger applies to it.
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
        self.shield = fp.shield_field(k, t, drive_eff, self.mode, self.coherence)
        theta_s = fp.shield_phase(k, t, self.mode, self.coherence)
        theta_p = fp.plasma_phase(t, b.f_plasma_hz)
        opposition = fp.operator_opposition(theta_s, theta_p, t)

        # 3-4. The Eq 1 carrier recursion:
        #   C_{n+1} = (1/PHI) * C_n + PHI * (dt/tau_E) * Psi_n
        # Each step retains (1/PHI)*C_n — retention per step is
        # phi^-1 (Law 176: the recursion never reaches zero) — and
        # adds the field term, into which the shield's driving term
        # enters as Psi. The (dt/tau_E) confinement-timescale scaling
        # stays as the step-size rule (project rule, documented as
        # such). Restoration is no longer a separate linear pull
        # toward C0; it is the recursion's own retention: Psi_hold is
        # the machine's holding field, calibrated so the recursion's
        # fixed point with no shield cancellation is exactly C0
        # (PHI*(dt/tau_E)*Psi_hold = C0/PHI^2). Psi_cancel is the
        # shield's driving term: the delivered amplitude through the
        # inherence comparison (the more inherent frequency cancels
        # the other — Chris's rule, direction-setter) and the
        # operator opposition.
        delta = self.dt / b.tau_e
        psi_hold = b.c0 / (fp.PHI**3 * delta)
        psi_cancel = a_delivered * opposition * self.ratio * self.coherence
        self.coherence = (
            (1.0 / fp.PHI) * self.coherence
            + fp.PHI * delta * (psi_hold - psi_cancel)
        )
        # Floor: the waveform's minimum oscillation value (phi^-6,
        # PROJECT RULE — see field_physics.py). A quenched plasma
        # oscillates at its floor in the collapse band — it is never
        # set to zero. Zero does not exist. The corpus's floor concept
        # is the phi-ground (Delta/Lambda = phi^-1, law 023); the
        # strong-force basin is described with it in the addendum.
        self.coherence = min(max(self.coherence, fp.COHERENCE_FLOOR), 1.0)

        # 5. Coherence-gated confinement, by Eq 2's emergence:
        # tau_eff = tau_E x E(C, u), u = t/tau_E in confinement times.
        tau_eff = b.tau_e * fp.coherence_gate_factor(
            self.coherence, u=t / b.tau_e
        )
        if b.power_degradation:
            # IPB98: tau ~ P^-0.69 against the heating power.
            p_heat = b.p_aux_w + ALPHA_FRACTION * self.p_fus_w
            tau_eff *= (b.p_aux_w / p_heat) ** 0.69
        if b.inertial:
            # Inertial confinement: tau ~ r / c_s and c_s ~ sqrt(T) —
            # a hotter hot spot disassembles faster (research notes).
            tau_eff *= math.sqrt(b.t_kev / self.t_kev)

        # 6. Energy, temperature, fusion power. The burn consumes its
        # fuel: reaction rate density (n f /2)^2 <sigma v> removes one
        # D and one T per reaction, so df/dt = -(n <sigma v> / 2) f^2.
        n_eff = b.n_m3 * self.fuel
        self.fuel -= 0.5 * b.n_m3 * reactivity_dt(self.t_kev) * self.fuel**2 * self.dt
        # Floor: the fuel waveform minimum (phi^-6 of the load) — the
        # burn oscillates at its floor; it never reaches zero.
        self.fuel = max(self.fuel, fp.COHERENCE_FLOOR)
        p_alpha = ALPHA_FRACTION * self.p_fus_w
        p_loss = self.w / tau_eff + bremsstrahlung_w(n_eff, self.t_kev, b.volume_m3)
        self.w += (b.p_aux_w + p_alpha - p_loss) * self.dt
        # Floor: the stored-energy waveform minimum (W0 x phi^-6) —
        # the plasma's energy oscillates at its floor when quenched;
        # it never reaches zero. Zero does not exist.
        self.w = max(self.w, b.w0_j * fp.COHERENCE_FLOOR)
        self.t_kev = self.w / (3.0 * b.n_m3 * KEV_J * b.volume_m3)
        self.p_fus_w = fusion_power_w(n_eff, self.t_kev, b.volume_m3)

        # The burn output is a dynamic binary waveform: it oscillates
        # with the plasma's own phase in [phi^-2, 1] x P_fus.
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

    # -- a full run ------------------------------------------------------

    def run(self, steps=STEPS_PER_RUN):
        rows = [self.step() for _ in range(steps)]
        arr = {key: np.array([r[key] for r in rows], dtype=float)
               for key in rows[0]}
        return arr, summarize(self.baseline, arr)


def summarize(baseline, arr):
    """Run summary from the recorded arrays."""
    c = arr["coherence"]
    p_out = arr["p_out_w"]
    dt = baseline.duration_s / STEPS_PER_RUN
    final_third = slice(2 * len(c) // 3, len(c))
    return {
        "baseline": baseline.name,
        "mean_p_out_mw": float(np.mean(p_out) / 1.0e6),
        "mean_p_out_final_third_mw": float(np.mean(p_out[final_third]) / 1.0e6),
        "total_fusion_energy_mj": float(np.sum(p_out) * dt / 1.0e6),
        "min_coherence": float(np.min(c)),
        "final_coherence": float(c[-1]),
        "mean_coherence_final_third": float(np.mean(c[final_third])),
        "frac_time_below_threshold": float(
            np.mean(c < fp.COHERENCE_THRESHOLD)
        ),
        "frac_time_in_collapse_band": float(np.mean(c < fp.HUSK_THRESHOLD)),
    }


def classify(summary, resting_summary):
    """Status of a driven run against its baseline's resting run.

    sustained — coherence held at/above threshold and output kept
    quenched  — coherence driven below the run's threshold
               (default 0.5618, Chris's spoken constant, per his
               ruling of 2026-12-08; the corpus constant 0.563263
               stays selectable) and output cut by half+
    collapsed — coherence driven into the sub-0.3642 husk band
    """
    if summary["min_coherence"] < fp.HUSK_THRESHOLD:
        return "collapsed (husk band)"
    cut = summary["total_fusion_energy_mj"] < 0.5 * resting_summary[
        "total_fusion_energy_mj"
    ]
    if summary["mean_coherence_final_third"] < fp.COHERENCE_THRESHOLD or cut:
        return "quenched"
    return "sustained"
