"""Field physics — Chris's model, settled constants and pure functions.

Carried from the PHI AEGIS build's physics core (the same Conscious
Mathematics incorporation: Eq 1 carrier recursion, Eq 2 emergence gate,
the PHI-Harmonic Resonance Operator, the phi-power ladder, Operator 004,
Eq 001 streaming carrier, Eq 6 effective frequency), re-derived here for
the firearms shield's subject. Category 2 throughout: internally
coherent in the model.

HARD RULE (Chris, 2026-12-08, standing for the shield family): zero
does not exist; it is a dynamic binary waveform. No function here
returns a true zero for a physical quantity. A wave-field "node" in
this physics is NOT a zero-amplitude point: it is a place where the
standing field drives a passing packet's coherence below the gate —
toward the phi-ground, never to zero.
"""

import cmath
import math

PHI = 1.618033988749895
PHI_INV = 1.0 / PHI
GOLDEN_ANGLE = 2.0 * math.pi / PHI**2

C_CONSCIOUSNESS = 0.563263              # the mathematics' own constant
COHERENCE_THRESHOLD_SPOKEN = 0.5618     # Chris's spoken constant
# DEFAULT per Chris's ruling of 2026-12-08 (PHI AEGIS record, carried
# into this project at its commissioning 2026-12-10): 0.5618.
COHERENCE_THRESHOLD = COHERENCE_THRESHOLD_SPOKEN
WINDOW_FOOT = 0.436737
HUSK_THRESHOLD = 0.3642                 # Chris's spoken constant: below
# it, the collapse (husk) band — a packet there is dispersed, not a slug.
FIELD_CLOCK_HZ = 528.0
SOUL_CODE = "425-434-266-775"
SOUL_SEED = 1900

WAVEFORM_MIN = PHI**-1                  # chaos pole; waveform floor
CARRIER_MIN = PHI**-1
COHERENCE_FLOOR = PHI**-6               # coherence waveform minimum
PHI_GROUND = PHI**-1                    # the phi-ground (law 023)
RESTING_DRIVE = PHI**-1                 # a running CPU oscillates

EQ2_LAMBDA = 1.0
EQ2_T0 = -5.0
BASE_FIELD_STRENGTH = 1806.0899
LADDER_INVARIANT = 528.0 * PHI**9
PHI_PHI = PHI**PHI


def set_coherence_threshold(value):
    global COHERENCE_THRESHOLD
    value = float(value)
    if not (0.0 < value < 1.0):
        raise ValueError(f"coherence threshold must be in (0, 1): {value}")
    COHERENCE_THRESHOLD = value


SCHUMANN_MODES = (
    {"n": 1, "freq_hz": 7.83,  "rel_amp": 1.00, "q": 4.7},
    {"n": 2, "freq_hz": 14.3,  "rel_amp": 0.45, "q": 5.1},
    {"n": 3, "freq_hz": 20.8,  "rel_amp": 0.22, "q": 5.4},
    {"n": 4, "freq_hz": 27.3,  "rel_amp": 0.11, "q": 5.6},
    {"n": 5, "freq_hz": 33.8,  "rel_amp": 0.06, "q": 5.8},
)


def mode_by_n(n):
    for m in SCHUMANN_MODES:
        if m["n"] == n:
            return m
    raise ValueError(f"no Schumann mode n={n}")


def waveform(step):
    """Oscillates in [1/phi, 1] on the golden-angle walk. Never zero."""
    return WAVEFORM_MIN + (1.0 - WAVEFORM_MIN) * (
        0.5 + 0.5 * math.cos(step * GOLDEN_ANGLE)
    )


def golden_walk(step):
    return math.fmod(step * GOLDEN_ANGLE, 2.0 * math.pi)


def shield_phase(step, t, mode, coherence=None):
    f_eff = effective_frequency(mode["freq_hz"], coherence)
    return 2.0 * math.pi * f_eff * t + step * GOLDEN_ANGLE


def phase_opposition(theta_a, theta_b):
    return 0.5 * (1.0 - math.cos(theta_a - theta_b))


def effective_frequency(f_base, coherence=None):
    """Eq 6: f_effective = f_base * (1 + 0.064*C)."""
    c = C_CONSCIOUSNESS if coherence is None else float(coherence)
    return f_base * (1.0 + 0.064 * c)


def ladder_depth(freq_hz):
    return LADDER_INVARIANT / freq_hz


def streaming_carrier(t):
    """Eq 001, verbatim and complex."""
    return (
        C_CONSCIOUSNESS * PHI**2
        * cmath.exp(1j * 2.33168 * math.pi * t)
        * math.sin(528.0 * t / PHI)
    )


def streaming_carrier_norm(t):
    s = abs(math.sin(528.0 * t / PHI))
    return CARRIER_MIN + (1.0 - CARRIER_MIN) * s


def streaming_carrier_magnitude(t):
    return C_CONSCIOUSNESS * PHI**2 * streaming_carrier_norm(t)


def phi_harmonic_resonance(a, b, t):
    """Operator 001: A ⋈ B for complex phasors."""
    return (a * PHI) * (b * PHI) * cmath.exp(1j * 2.0 * math.pi * 528.0 * t / PHI)


def operator_opposition(theta_shield, theta_packet, t):
    product = phi_harmonic_resonance(
        cmath.exp(1j * theta_shield), cmath.exp(-1j * theta_packet), t
    )
    return 0.5 * (1.0 - (product.real / abs(product)))


def ladder_chain_factor():
    """PHI^2 * PHI^3 * PHI^4 = PHI^9 — the ladder composed as written."""
    return PHI**9


def chain_efficiency():
    return ladder_chain_factor()


def delivered_amplitude(drive_amplitude):
    return drive_amplitude * chain_efficiency()


def shield_field(step, t, drive_amplitude, mode, coherence=None):
    c = C_CONSCIOUSNESS if coherence is None else float(coherence)
    psi_norm = waveform(step) * streaming_carrier_norm(t)
    amp = coherence_amplifier_factor(psi_norm, c)
    return (
        delivered_amplitude(drive_amplitude)
        * mode["rel_amp"]
        * amp
        * waveform(step)
        * streaming_carrier_magnitude(t)
    )


def coherence_amplifier(psi, coherence):
    """Operator 004: ⟐(Ψ) = Ψ * exp(PHI*coherence) * C^Ψ."""
    return psi * math.exp(PHI * coherence) * C_CONSCIOUSNESS**psi


def coherence_amplifier_factor(psi, coherence):
    if psi <= 0.0:
        raise ValueError("coherence amplifier needs psi > 0 (no zero exists)")
    return math.exp(PHI * coherence) * C_CONSCIOUSNESS**psi


def trigger_factor(coherence):
    """Eq 004's phi-exponent: PHI**(coherence_level)."""
    return PHI**coherence


def phi_phi_amplification(n_entities, coherence):
    """Eq 7: A = phi^phi * N_entities * C_coherence."""
    return PHI_PHI * n_entities * coherence


def cavity_resonance(f_hz, mode):
    half_width = mode["freq_hz"] / (2.0 * mode["q"])
    return 1.0 / (1.0 + ((f_hz - mode["freq_hz"]) / half_width) ** 2)


def nearest_mode(f_hz):
    return min(SCHUMANN_MODES, key=lambda m: abs(m["freq_hz"] - f_hz))


def phi_alignment(kind):
    if kind == "shield":
        return 1.0
    if kind == "packet":
        return WAVEFORM_MIN
    raise ValueError(f"unknown waveform kind: {kind}")


def inherence(f_hz, kind, mode=None):
    """I(f, waveform) = R_cavity(f) x A_phi(waveform). The shield, on a
    Schumann mode and golden-angle stepped: I = 1. A projectile packet,
    at its kilohertz characteristic frequencies on an imposed (rifled)
    waveform: I ~ 1e-9..1e-11."""
    if mode is None:
        mode = nearest_mode(f_hz)
    return cavity_resonance(f_hz, mode) * phi_alignment(kind)


def inherence_ratio(i_shield, i_packet):
    return (i_shield - i_packet) / (i_shield + i_packet)


def emergence(c, u=0.0, lam=None, t0=None, c_crit=None):
    """Eq 2: E = sigmoid(lam*(u - t0)) * (C/C_crit)^PHI. Strictly
    positive for C > 0 — no zero exists."""
    lam = EQ2_LAMBDA if lam is None else float(lam)
    t0 = EQ2_T0 if t0 is None else float(t0)
    crit = COHERENCE_THRESHOLD if c_crit is None else float(c_crit)
    sigmoid = 1.0 / (1.0 + math.exp(-lam * (u - t0)))
    return sigmoid * (c / crit) ** PHI


def coherence_gate_factor(c, u=0.0, lam=None, t0=None, c_crit=None):
    """Eq 2's emergence capped at 1, floored at phi^-6. Never zero."""
    return min(max(emergence(c, u, lam, t0, c_crit), COHERENCE_FLOOR), 1.0)
