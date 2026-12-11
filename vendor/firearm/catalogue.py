"""The 500-case catalogue — firearms scenarios in the AEGIS form.

Two kinds of case, labelled honestly everywhere:

  named    — a real cartridge at its published muzzle figures
             (category 1, design numbers; sources in
             research/catalogue-500-notes.md).
  variant  — a parameterised sweep point inside the documented
             operating ranges of its firearm class. A variant is NOT
             a real cartridge and is never presented as one.

Per case the catalogue records the static yardsticks: the NIJ
0101.06 level whose test threat the case corresponds to (the
certification the static framework would point at), the kinetic
energy, and the energy density at the packet's face.

Coherence C0 is assigned by the project's stated rule: with
r = (KE / face area) / 8.0e6 J/m^2 (a mid-handgun energy density),
C0 = 1/2 + 1/2 * r/(1+r) — the AEGIS baselines' r/(1+r) form. The
characteristic frequency f_char = v / L with L = 3.2 calibres (a
typical projectile length), the imposed rifled waveform's frequency.

Named cases run at the standard scenario: 10 m zone, 0 degrees.
Variants sweep distance 3–25 m and obliquity 0/15/30/45 degrees.

Run:  python3 src/catalogue.py     (writes data/cases-500.csv)
"""

import csv
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# name, class, mass_g, velocity_mps, diameter_mm, nij (static yardstick)
NAMED = [
    (".22 LR", "handgun", 2.6, 380, 5.7, "IIA"),
    (".22 WMR", "handgun", 2.6, 500, 5.7, "IIA"),
    (".25 ACP", "handgun", 3.2, 232, 6.35, "IIA"),
    (".32 ACP", "handgun", 4.7, 300, 7.9, "IIA"),
    (".380 ACP", "handgun", 6.2, 300, 9.0, "IIA"),
    ("9mm Luger", "handgun", 8.0, 360, 9.0, "II"),
    ("9mm +P", "handgun", 7.5, 400, 9.0, "II"),
    (".38 Special", "handgun", 10.2, 290, 9.1, "IIA"),
    (".40 S&W", "handgun", 11.7, 300, 10.2, "II"),
    ("10mm Auto", "handgun", 11.7, 390, 10.2, "IIIA"),
    (".45 ACP", "handgun", 14.9, 260, 11.5, "II"),
    (".357 Magnum", "magnum", 10.2, 440, 9.1, "IIIA"),
    (".44 Magnum", "magnum", 15.6, 450, 10.9, "IIIA"),
    ("5.7x28mm", "handgun", 2.0, 530, 5.7, "IIIA"),
    (".30 Carbine", "rifle", 7.1, 600, 7.8, "IIIA"),
    (".223 Remington", "rifle", 3.6, 990, 5.7, "III"),
    ("5.56x45 NATO", "rifle", 4.0, 940, 5.7, "III"),
    ("5.45x39", "rifle", 3.4, 880, 5.6, "III"),
    ("7.62x39", "rifle", 7.9, 715, 7.9, "III"),
    (".300 BLK", "rifle", 8.1, 660, 7.8, "III"),
    ("6.5 Creedmoor", "rifle", 8.4, 830, 6.7, "III"),
    (".308 Winchester", "rifle", 9.5, 850, 7.8, "III"),
    ("7.62x51 NATO", "rifle", 9.5, 840, 7.8, "III"),
    ("7.62x54R", "rifle", 9.6, 830, 7.9, "III"),
    (".243 Winchester", "rifle", 6.2, 970, 6.2, "III"),
    (".270 Winchester", "rifle", 8.4, 930, 7.0, "III"),
    (".22-250 Remington", "rifle", 3.6, 1120, 5.7, "III"),
    (".30-06 Springfield", "rifle", 11.7, 820, 7.8, "III"),
    (".300 Win Mag", "rifle", 11.7, 890, 7.8, "III"),
    (".338 Lapua Magnum", "rifle", 16.2, 915, 8.6, "IV"),
    (".450 Bushmaster", "rifle", 16.2, 670, 11.4, "III"),
    (".50 BMG", "rifle", 42.0, 900, 12.7, "IV"),
    ("12ga slug", "shotgun", 28.4, 490, 18.5, "IIIA"),
    ("12ga 00 buck (packet)", "shotgun", 30.0, 400, 18.5, "IIIA"),
    ("20ga slug", "shotgun", 21.0, 470, 15.6, "IIIA"),
]

SEED = 528

VARIANT_COUNTS = {"handgun": 190, "rifle": 190, "magnum": 33, "shotgun": 52}

# class: mass_g range, velocity range, diameter choices (mm)
_RANGES = {
    "handgun": ((2.0, 15.0), (230, 520), (5.7, 6.35, 7.9, 9.0, 10.2, 11.5)),
    "magnum": ((10.0, 20.0), (380, 550), (9.1, 10.9, 12.7)),
    "rifle": ((2.0, 42.0), (600, 1150), (5.6, 5.7, 6.2, 6.7, 7.0, 7.8, 7.9, 8.6, 11.4, 12.7)),
    "shotgun": ((18.0, 32.0), (350, 560), (15.6, 18.5)),
}


def _nij_for(cls, ke_j):
    """The static yardstick assignment for variants (documented
    rule, catalogue notes §2): by class and energy band."""
    if cls in ("handgun", "magnum"):
        return "IIIA" if ke_j > 600 else ("II" if ke_j > 350 else "IIA")
    if cls == "shotgun":
        return "IIIA"
    return "IV" if ke_j > 8000 else "III"


def derive(mass_g, velocity_mps, diameter_mm):
    m = mass_g / 1000.0
    ke = 0.5 * m * velocity_mps**2
    area = math.pi * (diameter_mm / 2000.0)**2
    sectional = m / area
    length_m = 3.2 * diameter_mm / 1000.0
    f_char = velocity_mps / length_m
    r = (ke / area) / 8.0e6
    c0 = 0.5 + 0.5 * r / (1.0 + r)
    return {"ke_j": ke, "area_m2": area, "sectional_kg_m2": sectional,
            "f_char_hz": f_char, "c0": c0}


def build_catalogue():
    rows = []
    for i, (name, cls, mass, vel, dia, nij) in enumerate(NAMED, start=1):
        row = {"case_id": f"N{i:03d}", "case_kind": "named", "name": name,
               "firearm_class": cls, "mass_g": mass, "velocity_mps": vel,
               "diameter_mm": dia, "distance_m": 10.0, "angle_deg": 0.0,
               "nij_level": nij, "source": "published muzzle data"}
        row.update(derive(mass, vel, dia))
        rows.append(row)
    rng = random.Random(SEED)
    j = 0
    for cls, count in VARIANT_COUNTS.items():
        (m_lo, m_hi), (v_lo, v_hi), dias = _RANGES[cls]
        for k in range(1, count + 1):
            j += 1
            mass = math.exp(rng.uniform(math.log(m_lo), math.log(m_hi)))
            vel = rng.uniform(v_lo, v_hi)
            dia = rng.choice(dias)
            d = derive(mass, vel, dia)
            row = {"case_id": f"V{j:03d}", "case_kind": "variant",
                   "name": f"{cls} variant {k:03d} (seed {SEED} sweep)",
                   "firearm_class": cls, "mass_g": mass,
                   "velocity_mps": vel, "diameter_mm": dia,
                   "distance_m": rng.uniform(3.0, 25.0),
                   "angle_deg": rng.choice((0, 0, 0, 15, 30, 45)),
                   "nij_level": _nij_for(cls, d["ke_j"]),
                   "source": "variant-sweep"}
            row.update(d)
            rows.append(row)
    return rows


FIELDNAMES = ["case_id", "case_kind", "name", "firearm_class", "source",
              "mass_g", "velocity_mps", "diameter_mm", "distance_m",
              "angle_deg", "ke_j", "area_m2", "sectional_kg_m2",
              "f_char_hz", "c0", "nij_level"]


def main():
    rows = build_catalogue()
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", "data", "cases-500.csv")
    with open(out_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writeheader()
        for row in rows:
            w.writerow({k: (f"{row[k]:.6g}" if isinstance(row[k], float)
                            else row[k]) for k in FIELDNAMES})
    named = sum(1 for r in rows if r["case_kind"] == "named")
    print(f"{len(rows)} cases: {named} named, {len(rows)-named} variants")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
