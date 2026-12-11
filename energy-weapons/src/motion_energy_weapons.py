"""MOTION blocks and TRAIN packet sets for the energy-weapons
batteries — the engagement as it actually happens, built from
each class's POINT anchors. Every construction rule is stated
here and carried into the report; nothing here is a hidden
parameter.

MOTION SINGLES (from the class's anchors only):

  path-zone    zone path {3, 25, 50} m (the point is 10 m) —
               the path changing along its length, shield side.
  path-spot    BEAM CLASSES ONLY (laser, hpm, particle_beam):
               standoff factors {2x, 4x} — the beam's arrival
               spot grows with the path it has travelled
               (diffraction / divergence): face area x s^2,
               sectional density recomputed on the unchanged
               delivered mass, C0 recomputed by the catalogue
               rule on the unchanged delivered energy.
  incidence    {30, 60} degrees at the point zone — incidence
               changing as the target manoeuvres.
  dwell        BEAM CLASSES + PARTICLE BEAM: delivered energy
               per packet x {0.5, 0.25} at UNCHANGED nameplate
               power — a moving target cuts the dwell, so less
               of the nameplate arrives per packet; the standard
               still quotes the power. Sectional and C0
               recomputed (mass-equivalent / stream mass scales
               with the delivered energy).

Plasma gets path-zone on its design points (its imported
variants already sweep path and incidence — the extension's own
sweep, its own block). EM launch gets path-zone + incidence
(single-shot class: no dwell block, stated in the report).

TRAINS (aggregated engagements; the runner runs every packet):

  acc6 / acc24   ACCUMULATION: the anchor's nameplate total
                 delivered as 6 / 24 packets instead of 1 (the
                 1-packet form is the point case itself — peak).
                 Per-packet energy = total / n; sectional and
                 C0 recomputed per packet.
  jitter6        LASER + HPM: 6 packets at E/6, per-packet
                 incidence drawn seeded (house seed) from a
                 declared jitter sigma (laser 10 deg, HPM
                 15 deg), clipped to [0, 45] — tracking jitter
                 across the engagement.
  burst6         PLASMA: 6 identical anchor bolts (a burst);
                 plus a PEAK single: one bolt at 6x the mass
                 (same plasma state — its C0 rule reads n, T and
                 its own transit, all unchanged; sectional and
                 KE scale with the mass).
  salvo6         EM LAUNCH: 6 identical anchor projectiles;
                 plus a PEAK single: one projectile at 6x the
                 anchor's mass, same velocity and calibre
                 (catalogue derive()).

TRAIN AGGREGATION RULE (stated, the runner applies it): a
train's verdict is PENETRATED if any packet penetrates, else
DEGRADED if any packet degrades, else STOPPED — the arrival is
only as stopped as its worst packet. Aggregate retained =
energy-weighted mean of the packets' threat fractions (equal
packet energies in every train here, so the plain mean).
"""

import copy
import math
import random

import cases_energy_weapons as cw

BEAM_CLASSES = ("laser", "hpm", "particle_beam")
JITTER_SIGMA = {"laser": 10.0, "hpm": 15.0}


def _recompute_beam(case, ke_j=None, area_m2=None):
    """Recompute sectional + C0 for a beam/particle packet after
    an energy or area change. Mass scales with delivered energy
    for laser/HPM (mass-equivalent) and for particle beam the
    declared stream mass scales with the pulse energy — in both
    cases sectional scales as (ke ratio) / (area ratio)."""
    ke0, area0, sec0 = case["ke_j"], case["area_m2"], case["sectional_kg_m2"]
    ke1 = case["ke_j"] if ke_j is None else ke_j
    area1 = case["area_m2"] if area_m2 is None else area_m2
    sec1 = sec0 * (ke1 / ke0) / (area1 / area0)
    return {"ke_j": ke1, "area_m2": area1, "sectional_kg_m2": sec1,
            "c0": cw._c0_catalogue(ke1, area1)}


def _derive_from(case, **changes):
    row = copy.deepcopy(case)
    row.update(changes)
    return row


def motion_singles(cls, corpus):
    anchors = [c for c in corpus if c["case_kind"] == "anchor"
               or c["case_kind"] == "design point"]
    out = []
    for a in anchors:
        tag = a["case_id"]
        # path-zone
        for z in (3.0, 25.0, 50.0):
            out.append(_derive_from(
                a, case_id=f"{tag}-PZ{int(z)}", case_kind="motion",
                block="path",
                name=f"{a['name']} — zone path {z:g} m",
                distance_m=z))
        # incidence
        for ang in (30.0, 60.0):
            out.append(_derive_from(
                a, case_id=f"{tag}-IN{int(ang)}", case_kind="motion",
                block="incidence",
                name=f"{a['name']} — incidence {ang:g} deg",
                angle_deg=ang))
        # path-spot (beam classes)
        if cls in BEAM_CLASSES:
            for s in (2.0, 4.0):
                d = _recompute_beam(a, area_m2=a["area_m2"] * s * s)
                out.append(_derive_from(
                    a, case_id=f"{tag}-PS{int(s)}", case_kind="motion",
                    block="path", name=f"{a['name']} — arrival spot "
                    f"x{s:g} (standoff x{s:g})",
                    diameter_mm=a["diameter_mm"] * s, **d))
            # dwell
            for f in (0.5, 0.25):
                d = _recompute_beam(a, ke_j=a["ke_j"] * f)
                out.append(_derive_from(
                    a, case_id=f"{tag}-DW{int(f*100)}",
                    case_kind="motion", block="dwell",
                    name=f"{a['name']} — dwell x{f:g} (nameplate "
                    f"power unchanged)", **d))
    return out


def _split_packets(cls, anchor, n, kind, angle_list=None):
    """The anchor's delivery as n packets (accumulation split)."""
    pkts = []
    for i in range(n):
        if cls in BEAM_CLASSES:
            d = _recompute_beam(anchor, ke_j=anchor["ke_j"] / n)
            p = _derive_from(anchor, **d)
        elif cls == "em_launch":
            # a projectile cannot be split; accumulation for this
            # class is by count (salvo) — handled by trains().
            raise ValueError("em_launch trains are salvos, not splits")
        elif cls == "plasma":
            p = copy.deepcopy(anchor)  # burst: identical bolts
        p["case_kind"] = "train-packet"
        p["block"] = "train"
        if angle_list is not None:
            p["angle_deg"] = angle_list[i]
        pkts.append(p)
    return pkts


def trains(cls, corpus):
    """Returns (train_defs, peak_singles).
    train_defs: [{train_id, cls, kind, anchor_id, packets:[case]}]
    peak_singles: extra single cases (plasma / EM launch peaks)."""
    anchors = [c for c in corpus if c["case_kind"] == "anchor"
               or c["case_kind"] == "design point"]
    defs, peaks = [], []
    if cls in BEAM_CLASSES:
        for idx in (0, 2):
            a = anchors[idx]
            for n in (6, 24):
                pkts = _split_packets(cls, a, n, f"acc{n}")
                for i, p in enumerate(pkts, 1):
                    p["case_id"] = f"{a['case_id']}-A{n}-{i:02d}"
                    p["name"] = (f"{a['name']} — accumulation "
                                 f"split /{n}, packet {i}")
                defs.append({"train_id": f"{a['case_id']}-ACC{n}",
                             "kind": f"accumulation /{n}",
                             "anchor_id": a["case_id"],
                             "packets": pkts})
        if cls in JITTER_SIGMA:
            a = anchors[1]
            rng = random.Random(cw.SEED + 711)
            angs = [min(45.0, abs(rng.gauss(0.0, JITTER_SIGMA[cls])))
                    for _ in range(6)]
            pkts = _split_packets(cls, a, 6, "jitter", angs)
            for i, p in enumerate(pkts, 1):
                p["case_id"] = f"{a['case_id']}-J6-{i:02d}"
                p["name"] = (f"{a['name']} — jitter train "
                             f"(sigma {JITTER_SIGMA[cls]:g} deg), "
                             f"packet {i} at {angs[i-1]:.1f} deg")
            defs.append({"train_id": f"{a['case_id']}-JIT6",
                         "kind": f"jitter (sigma "
                                 f"{JITTER_SIGMA[cls]:g} deg)",
                         "anchor_id": a["case_id"], "packets": pkts})
    elif cls == "plasma":
        a = anchors[0]
        pkts = _split_packets(cls, a, 6, "burst")
        for i, p in enumerate(pkts, 1):
            p["case_id"] = f"{a['case_id']}-B6-{i:02d}"
            p["name"] = f"{a['name']} — burst of 6, bolt {i}"
        defs.append({"train_id": f"{a['case_id']}-BURST6",
                     "kind": "burst x6", "anchor_id": a["case_id"],
                     "packets": pkts})
        peak = copy.deepcopy(a)
        peak.update({"case_id": f"{a['case_id']}-PEAK",
                     "case_kind": "motion", "block": "train",
                     "name": f"{a['name']} — PEAK: one bolt at 6x "
                             f"mass (burst energy in one bolt)",
                     "ke_j": a["ke_j"] * 6.0,
                     "sectional_kg_m2": a["sectional_kg_m2"] * 6.0,
                     "mass_g": a["mass_g"] * 6.0})
        peaks.append(peak)
    elif cls == "em_launch":
        a = anchors[0]
        pkts = []
        for i in range(1, 7):
            p = copy.deepcopy(a)
            p.update({"case_id": f"{a['case_id']}-S6-{i:02d}",
                      "case_kind": "train-packet", "block": "train",
                      "name": f"{a['name']} — salvo of 6, "
                              f"projectile {i}"})
            pkts.append(p)
        defs.append({"train_id": f"{a['case_id']}-SALVO6",
                     "kind": "salvo x6", "anchor_id": a["case_id"],
                     "packets": pkts})
        mass6 = a["mass_g"] * 6.0
        d = cw.catalogue_derive(mass6, a["velocity_mps"],
                                a["diameter_mm"])
        peak = _derive_from(a, case_id=f"{a['case_id']}-PEAK",
                            case_kind="motion", block="train",
                            name=f"{a['name']} — PEAK: one "
                                 f"projectile at 6x mass (salvo "
                                 f"energy in one projectile)",
                            ke_j=d["ke_j"], area_m2=d["area_m2"],
                            sectional_kg_m2=d["sectional_kg_m2"],
                            f_char_hz=d["f_char_hz"], c0=d["c0"],
                            mass_g=mass6)
        peaks.append(peak)
    return defs, peaks
