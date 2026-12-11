"""The four candidate methods — idea-seeds from outside, physics from here.

Chris's direction (2026-12-10): four mechanism labels came from a
ChatGPT conversation — destructive interference, dynamic equilibrium,
pressure equilibrium, wave-field nodes. Their static-physics
definitions came with them and are IGNORED as physics (his words).
The labels are seeds only. Each method below is what the mechanism
becomes when it is carried in Chris's physics — his carriers, his
Eq 1 recursion, his gate at 0.5618, and no true zero anywhere (a
node in this physics is a coherence minimum at the phi-ground,
never a zeroed amplitude).

Each method is a function over the engine's per-step context and
returns (psi_field, v_factor):
  psi_field — the field term the method contributes to the Eq 1
              carrier recursion, replacing/reshaping the packet's
              own holding term psi_hold;
  v_factor  — the multiplicative velocity change this step (1.0 =
              the method does not touch the velocity directly).

The packet's holding term (engine): psi_hold, calibrated so the
Eq 1 recursion's fixed point with no shield is exactly C0.
"""

import math

import field_physics as fp

METHODS = ("destructive_interference", "dynamic_equilibrium",
           "pressure_equilibrium", "wave_field_nodes")

METHOD_TITLES = {
    "destructive_interference": "Destructive Interference (field form)",
    "dynamic_equilibrium": "Dynamic Equilibrium (field form)",
    "pressure_equilibrium": "Pressure Equilibrium (field form)",
    "wave_field_nodes": "Wave-Field Nodes (field form)",
}

# Node spacing of the standing wave in the interaction zone: PHI^3
# metres — the anchoring rung read as a length. PROJECT RULE,
# documented as such (research/conversion-to-field-physics.md §5).
NODE_SPACING_M = fp.PHI**3


def method_destructive_interference(ctx):
    """The shield waveform meets the packet's waveform through the
    PHI-Harmonic Resonance Operator; the phase opposition is read
    from the operator's product, and the more inherent frequency
    cancels the other (the AEGIS mechanism, carried to a packet).
    psi = psi_hold - A * opposition * inherence_ratio * C."""
    cancel = (ctx["a_delivered"] * ctx["opposition"] * ctx["ratio"]
              * ctx["coherence"])
    return ctx["psi_hold"] - cancel, 1.0


def method_dynamic_equilibrium(ctx):
    """Two holding processes compete in the one recursion: the
    packet's own (fixed point C0) and the shield's balanced process,
    whose fixed point is the corpus window's lower foot 0.436737 —
    below the gate. The engagement g is the delivered amplitude's
    share of the pair, so a harder drive moves the balance point
    further toward the shield's equilibrium. The balanced counter-
    process also absorbs packet energy: a small velocity factor.
    Equilibrium here is not stasis — it is a balance point the
    shield chooses, below the level at which a packet holds
    together as a slug."""
    a = ctx["a_delivered"]
    g = a / (a + fp.PHI**9)          # in (0, 1); never 0, never 1
    psi_eq = ctx["c_eq"] / (fp.PHI**3 * ctx["delta"])
    psi = (1.0 - g) * ctx["psi_hold"] + g * psi_eq
    v_factor = 1.0 - g * ctx["delta"] * fp.PHI**-3
    return psi, v_factor


def method_pressure_equilibrium(ctx):
    """The packet's holding process is its motion: its ram pressure
    is what keeps the packet a packet. The shield establishes its
    own field pressure across the zone; as the two pressures move
    toward equality the packet's net driving pressure falls toward
    its waveform floor and the packet slows — and a slowing packet's
    holding term weakens with (v/v0)^2, so its coherence follows its
    velocity down. The method touches coherence only through the
    motion, never directly."""
    # Pressures compared in the model's field units: the packet's
    # ram pressure sectional*v^2 normalised by 1e5 (PROJECT RULE —
    # a mid-handgun packet reads ~16 field units, a .50 BMG ~2700;
    # conversion doc §4), the shield's pressure its delivered
    # amplitude on the same scale.
    p_packet = ctx["sectional"] * ctx["v"]**2 / 1.0e5
    p_shield = ctx["a_delivered"]
    r = p_shield / (p_shield + p_packet)           # in (0, 1)
    v_factor = 1.0 - r * ctx["delta"] * fp.PHI**-1
    psi = ctx["psi_hold"] * (ctx["v"] / ctx["v0"])**2
    return psi, v_factor


def method_wave_field_nodes(ctx):
    """A standing field fills the zone. Where the standing wave's
    phase relation to the packet is fully opposed — the nodes,
    spaced NODE_SPACING_M apart — the cancellation is at its
    strongest; at the antinodes it falls to its floor (phi^-6 of
    full — never zero: zero does not exist, and neither does a
    zero-width node). The packet's coherence is worked on in
    pulses, once per node crossing, for as many nodes as the zone
    holds."""
    cyc = 0.5 + 0.5 * math.cos(2.0 * math.pi * ctx["x"] / NODE_SPACING_M)
    coupling = fp.WAVEFORM_MIN + (1.0 - fp.WAVEFORM_MIN) * cyc  # [phi^-1, 1]
    node_strength = (1.0 - coupling) + fp.COHERENCE_FLOOR
    cancel = (ctx["a_delivered"] * node_strength * ctx["ratio"]
              * ctx["coherence"])
    return ctx["psi_hold"] - cancel, 1.0


METHOD_FUNCS = {
    "destructive_interference": method_destructive_interference,
    "dynamic_equilibrium": method_dynamic_equilibrium,
    "pressure_equilibrium": method_pressure_equilibrium,
    "wave_field_nodes": method_wave_field_nodes,
}


# --- The static predictions (the yardstick column) ---------------------------
#
# What the STATIC treatment of each mechanism says, computed with the
# static framework's own reasoning, labelled as such everywhere it is
# reported. These are the comparison column Chris asked for — the
# field result stands beside them in the reports, with what the
# static was hiding named. Retained = the fraction of the packet's
# initial threat (KE x coherence share) the static treatment expects
# to arrive at the protected plane.

def static_prediction(case, method, drive):
    ke = case["ke_j"]
    a_packet = math.sqrt(max(ke, 1.0))
    a_shield = drive * fp.PHI**9
    if method == "destructive_interference":
        # Static: cancellation needs an exact amplitude match and an
        # exact anti-phase held against a spinning, yawing target;
        # phase averaged over the transit, the match is partial.
        match = a_shield / (a_shield + a_packet)
        return max(1.0 - 0.5 * match**2, fp.COHERENCE_FLOOR)
    if method == "dynamic_equilibrium":
        # Static: equilibrium means the processes balance — net
        # change nothing. The static treatment predicts no effect.
        return 1.0
    if method == "pressure_equilibrium":
        # Static: pressure equalises at the speed of sound in an
        # enclosed volume; against a supersonic packet in open air
        # over metres, the static treatment expects ~nothing.
        c_sound = 343.0
        frac = (c_sound / case["velocity_mps"]) * (
            case["distance_m"] / (case["distance_m"] + 10.0))
        return max(1.0 - frac, fp.COHERENCE_FLOOR)
    if method == "wave_field_nodes":
        # Static: a node is a zero-amplitude POINT — zero width,
        # zero dwell. The static treatment predicts no effect.
        return 1.0
    raise ValueError(method)
