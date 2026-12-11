"""Coverage-extension packet corpora — reference-parameter cases
for the classes the firearms record does not carry: ARTILLERY
(the whole spectrum, as its own calibre-class sub-matrix),
MORTARS, ROCKETS & MISSILES, GRENADES, AUTOCANNON.

BASIS, stated once and carried on every row: neither parent
record models these classes. Every case here is built from
standard published reference parameters for its class (projectile
mass, muzzle/launch velocity, calibre — the ordinary reference
ranges), NOT from the record-derived corpora of the first test.
The two corpora are reported separately throughout.

Labelling follows both parent catalogues' discipline:
  named   — a real reference type at its published figures.
  variant — a parameterised sweep point inside the documented
            operating envelope of its (calibre) class. A variant
            is NOT a real projectile and is never presented as one.

Derived quantities (KE, face area, sectional density, f_char,
C0) come from the firearm-shield catalogue's own derive() —
imported, not re-implemented — so a case here is built by
exactly the rule a case in the standing corpus is built by.
Scenario form is the standing corpus's: named cases at the
10 m zone, 0 degrees; variants sweep distance 3-25 m and
obliquity 0/15/30/45 degrees. (The engine's zone is the shield's
interaction zone, not the standoff range to the weapon.)
"""

import csv
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(
    os.path.abspath(__file__)), "..", "..", "vendor", "firearm"))
from catalogue import derive  # noqa: E402

SEED = 528

# ------------------------------------------------------------------
# ARTILLERY — the whole spectrum. Per calibre class:
#   calibre_mm, [(named shell, mass_kg, velocity_mps), ...],
#   (mass_lo, mass_hi), (vel_lo, vel_hi)  — the class envelope the
#   variants sweep. Reference figures are the ordinary published
#   ones for the class's standard guns.
# ------------------------------------------------------------------
ARTILLERY = [
    (37,  [("37mm HE (M1939 AA)", 0.73, 880)],
     (0.60, 0.90), (750, 900)),
    (57,  [("57mm BR-271 AP (ZiS-2)", 3.14, 990),
           ("57mm HE-FRAG (S-60 AA)", 2.80, 880)],
     (2.40, 3.20), (700, 1000)),
    (75,  [("75mm M48 HE (M3 gun)", 6.62, 463),
           ("75mm Pzgr. (KwK 40)", 6.80, 740)],
     (5.50, 7.50), (350, 790)),
    (76,  [("76.2mm BR-350 AP (F-34)", 6.50, 655),
           ("76.2mm OF-350 HE (ZiS-3)", 6.20, 680)],
     (5.90, 6.90), (600, 900)),
    (85,  [("85mm BR-365 AP (D-44)", 9.20, 792),
           ("85mm O-365 HE", 9.54, 793)],
     (9.00, 10.00), (750, 1050)),
    (88,  [("88mm Pzgr.39 (FlaK 36)", 10.20, 820),
           ("88mm Pzgr.39/43 (KwK 43)", 10.16, 1000)],
     (7.00, 10.50), (770, 1000)),
    (100, [("100mm BR-412 AP (BS-3)", 15.90, 895),
           ("100mm OF-412 HE (KS-19)", 15.60, 900)],
     (15.00, 16.50), (850, 1000)),
    (105, [("105mm M1 HE (M2A1 howitzer)", 15.00, 494),
           ("105mm HE (leFH 18)", 14.81, 470)],
     (10.50, 16.00), (460, 900)),
    (122, [("122mm OF-471 HE (M-30)", 21.76, 515),
           ("122mm BR-471 AP (A-19)", 25.00, 780)],
     (21.00, 25.50), (500, 800)),
    (130, [("130mm OF-482 HE (M-46)", 33.40, 930),
           ("130mm BR-482 AP (M-46)", 33.40, 930)],
     (33.00, 34.00), (900, 960)),
    (152, [("152mm OF-530 HE (ML-20)", 43.56, 655),
           ("152mm OF-540 HE (2A65)", 43.56, 828)],
     (43.00, 46.00), (600, 830)),
    (155, [("155mm M107 HE (M109)", 43.20, 684),
           ("155mm M795 HE (M777)", 46.70, 827)],
     (41.00, 47.00), (560, 830)),
    (170, [("170mm Sprgr. (17cm K 18)", 68.00, 925),
           ("170mm Pzgr. (17cm K 18)", 62.80, 925)],
     (62.00, 68.00), (860, 925)),
    (180, [("180mm G-832 HE (S-23)", 88.00, 790),
           ("180mm HE (SM-55 naval)", 97.50, 830)],
     (84.00, 97.50), (790, 830)),
    (203, [("203mm F-625 HE (B-4)", 100.00, 607),
           ("203mm M106 HE (M110)", 92.50, 711)],
     (92.00, 110.00), (600, 960)),
    (210, [("210mm Sprgr. (21cm Mrs 18)", 113.00, 565),
           ("210mm HE (21cm K 38)", 120.00, 905)],
     (113.00, 135.00), (560, 905)),
    (240, [("240mm HE (M1918 howitzer)", 161.00, 518),
           ("240mm AP (24cm SK L/40)", 140.00, 690)],
     (130.00, 165.00), (500, 810)),
    (280, [("280mm M67 (M65 Atomic Cannon)", 272.00, 762),
           ("280mm AP (28cm SK L/50)", 302.00, 880)],
     (270.00, 305.00), (700, 880)),
    (305, [("305mm AP (12in/45 naval)", 386.00, 762),
           ("305mm HE (Br-18 howitzer)", 330.00, 530)],
     (290.00, 471.00), (440, 830)),
    (356, [("356mm AP (14in/45 naval)", 635.00, 790),
           ("356mm AP (14in/50 naval)", 680.00, 823)],
     (578.00, 720.00), (716, 823)),
    (380, [("380mm Psgr. (38cm SK C/34)", 800.00, 820),
           ("380mm HE (15in/42 naval)", 879.00, 749)],
     (748.00, 885.00), (730, 830)),
    (406, [("406mm Mk 8 AP (16in/50)", 1225.00, 762),
           ("406mm Mk 13 HC (16in/50)", 862.00, 820)],
     (862.00, 1225.00), (740, 820)),
    (460, [("460mm Type 91 AP (18.1in)", 1460.00, 780),
           ("460mm Type 0 HE (18.1in)", 1360.00, 805)],
     (1330.00, 1460.00), (725, 805)),
    # Super-heavy siege: Karl-Gerät is a self-propelled mortar by
    # classification — carried in the artillery sweep per the
    # expansion's "historical super-heavy classes", flagged here
    # and in the report, not silently reclassed.
    (600, [("600mm s.Gr. (Karl-Gerät, siege mortar)", 2170.00, 220),
           ("600mm l.Gr. (Karl-Gerät, siege mortar)", 1700.00, 283)],
     (1700.00, 2170.00), (220, 290)),
    (800, [("800mm AP (Schwerer Gustav)", 7100.00, 720),
           ("800mm HE (Schwerer Gustav)", 4800.00, 820)],
     (4800.00, 7100.00), (700, 830)),
]
ART_VARIANTS_PER_CALIBRE = 6

# ------------------------------------------------------------------
# The other packet classes: named reference types + one envelope.
# (label, mass_kg, velocity_mps, diameter_mm)
# ------------------------------------------------------------------
MORTARS_NAMED = [
    ("60mm M720 HE", 1.70, 158, 60),
    ("81mm M374 HE", 4.20, 274, 81),
    ("82mm O-832 HE", 3.30, 211, 82),
    ("107mm M329 HE", 12.30, 290, 107),
    ("120mm OF-843 HE", 16.00, 272, 120),
    ("160mm F-852 HE", 38.70, 343, 160),
    ("240mm F-864 HE (2S4)", 130.70, 362, 240),
]
MORTARS_ENV = ((1.50, 131.00), (150, 365), (60, 81, 82, 107, 120, 160, 240))
MORTARS_VARIANTS = 33

ROCKETS_NAMED = [  # the projectile body in flight, as a packet
    ("RPG-7 PG-7VL (flight body)", 2.60, 300, 85),
    ("FIM-92 Stinger (flight body)", 10.10, 750, 70),
    ("9K38 Igla (flight body)", 10.80, 650, 72),
    ("FGM-148 Javelin (flight body)", 11.80, 300, 127),
    ("BGM-71 TOW (flight body)", 18.70, 320, 152),
    ("M-13 Katyusha rocket", 42.50, 355, 132),
    ("9M22 Grad rocket (flight body)", 66.00, 690, 122),
    ("M31 GMLRS rocket (flight body)", 301.00, 850, 227),
]
ROCKETS_ENV = ((2.50, 301.00), (280, 900), (70, 72, 85, 122, 127, 132, 152, 227))
ROCKETS_VARIANTS = 32

GRENADES_NAMED = [  # the grenade body in flight, as a packet
    ("40x46 LV M406 grenade", 0.23, 76, 40),
    ("40x53 HV grenade (Mk 19)", 0.24, 240, 40),
    ("M67 hand grenade (body)", 0.40, 25, 64),
    ("F1 hand grenade (body)", 0.60, 25, 55),
    ("Mk 2 hand grenade (body)", 0.60, 25, 57),
    ("ENERGA rifle grenade", 0.765, 75, 75),
]
GRENADES_ENV = ((0.20, 0.80), (15, 250), (40, 55, 57, 64, 75))
GRENADES_VARIANTS = 30

AUTOCANNON_NAMED = [
    ("20x102 M61 HEI", 0.101, 1030, 20),
    ("20x139 (HS.820)", 0.120, 1100, 20),
    ("23x115 (NR-23)", 0.200, 690, 23),
    ("25x137 M792 HEI-T", 0.185, 1100, 25),
    ("30x173 PGU-14 (GAU-8)", 0.395, 1010, 30),
    ("30x165 (AO-18)", 0.390, 960, 30),
    ("35x228 Oerlikon HEI", 0.550, 1175, 35),
    ("40x364R Bofors L/70 HE", 0.960, 1012, 40),
]
AUTOCANNON_ENV = ((0.09, 1.00), (690, 1400), (20, 23, 25, 30, 35, 40))
AUTOCANNON_VARIANTS = 32


def _case(case_id, kind, name, cls, calibre, mass_kg, vel, dia_mm,
          distance_m, angle_deg, basis):
    row = {"case_id": case_id, "case_kind": kind, "name": name,
           "firearm_class": cls, "calibre_mm": calibre,
           "mass_g": mass_kg * 1000.0, "velocity_mps": float(vel),
           "diameter_mm": float(dia_mm), "distance_m": float(distance_m),
           "angle_deg": float(angle_deg), "source": basis}
    row.update(derive(mass_kg * 1000.0, float(vel), float(dia_mm)))
    return row


def _variants(rng, prefix, cls, calibre, count, m_rng, v_rng, dias):
    (m_lo, m_hi), (v_lo, v_hi) = m_rng, v_rng
    out = []
    for k in range(1, count + 1):
        mass = math.exp(rng.uniform(math.log(m_lo), math.log(m_hi)))
        vel = rng.uniform(v_lo, v_hi)
        dia = rng.choice(dias) if not isinstance(dias, (int, float)) else dias
        out.append(_case(
            f"{prefix}V{k:03d}", "variant",
            f"{cls} variant {k:03d} (seed {SEED} sweep)", cls, calibre,
            mass, vel, dia, rng.uniform(3.0, 25.0),
            rng.choice((0, 0, 0, 15, 30, 45)),
            "reference-parameter sweep"))
    return out


def build_artillery():
    rows = []
    for ci, (cal, named, m_rng, v_rng) in enumerate(ARTILLERY):
        cls = f"artillery-{cal}"
        for ni, (label, mass, vel) in enumerate(named, start=1):
            rows.append(_case(
                f"ART{cal}N{ni}", "named", label, cls, cal,
                mass, vel, cal, 10.0, 0.0, "published reference figures"))
        rng = random.Random(SEED + ci)
        rows.extend(_variants(rng, f"ART{cal}", cls, cal,
                              ART_VARIANTS_PER_CALIBRE, m_rng, v_rng, cal))
    return rows


def _build_class(prefix, cls, named, env, n_var, seed_off):
    rows = []
    for ni, (label, mass, vel, dia) in enumerate(named, start=1):
        rows.append(_case(f"{prefix}N{ni:02d}", "named", label, cls, dia,
                          mass, vel, dia, 10.0, 0.0,
                          "published reference figures"))
    rng = random.Random(SEED + seed_off)
    rows.extend(_variants(rng, prefix, cls, "", n_var, env[0], env[1], env[2]))
    return rows


def build_all():
    return {
        "artillery": build_artillery(),
        "mortars": _build_class("MOR", "mortars", MORTARS_NAMED,
                                MORTARS_ENV, MORTARS_VARIANTS, 101),
        "rockets_missiles": _build_class("RKT", "rockets_missiles",
                                         ROCKETS_NAMED, ROCKETS_ENV,
                                         ROCKETS_VARIANTS, 202),
        "grenades": _build_class("GRN", "grenades", GRENADES_NAMED,
                                 GRENADES_ENV, GRENADES_VARIANTS, 303),
        "autocannon": _build_class("AUT", "autocannon", AUTOCANNON_NAMED,
                                   AUTOCANNON_ENV, AUTOCANNON_VARIANTS, 404),
    }


FIELDNAMES = ["case_id", "case_kind", "name", "firearm_class", "calibre_mm",
              "source", "mass_g", "velocity_mps", "diameter_mm", "distance_m",
              "angle_deg", "ke_j", "area_m2", "sectional_kg_m2", "f_char_hz",
              "c0"]


def main():
    corpora = build_all()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "results", "cases-packets.csv")
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writeheader()
        for rows in corpora.values():
            for row in rows:
                w.writerow({k: (f"{row[k]:.6g}" if isinstance(row[k], float)
                                else row[k]) for k in FIELDNAMES})
    for cls, rows in corpora.items():
        named = sum(1 for r in rows if r["case_kind"] == "named")
        print(f"{cls}: {len(rows)} cases ({named} named, "
              f"{len(rows)-named} variants)")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
