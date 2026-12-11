"""Coverage-extension PLASMA WEAPONS corpus — added on Chris's
word (2026-12-10 14:10 MST), the plasma rifle named explicitly.

BASIS, stated plainly because this class differs from the other
eight: there is no standard published reference table for plasma
rifles — the class is experimental, and no honest table of
"published muzzle figures" exists to copy. The class's form is
therefore drawn from the Aegis record's own plasma physics,
where that record honestly reaches:

  - the bolt is a travelling plasma packet, run on the packet
    road (its threat is an arrival, not a confined burn);
  - its characteristic frequency is its PLASMA FREQUENCY — the
    fusion record's own definition of a plasma's dominant
    frequency (baselines.py: f_pe = 8980 sqrt(n[cm^-3]) Hz),
    imported from the fusion tree, not re-implemented;
  - its coherence C0 is assigned by the AEGIS baselines' stated
    rule — r = (n T tau)/3e21 (triple product over Lawson),
    C0 = 1/2 + 1/2 r/(1+r) — with tau the bolt's transit time
    across its own length (L = 3.2 calibres, the firearms
    catalogue's projectile-length rule);
  - bolt plasma state (density, temperature) is swept INSIDE
    the ranges the fusion record itself represents
    (n 1e20-1e25 m^-3, T 0.05-5 keV for a bolt — the record's
    machine plasmas run hotter and denser; a bolt is the cold,
    fast end of its own record's scales).

Mass, velocity, and calibre are DECLARED DESIGN PARAMETERS for
the class (laboratory plasmoid scale: compact-toroid and
plasmoid accelerators run micrograms-to-grams at 1e4-1e6 m/s),
labelled "declared design point" on every row — no case here is
presented as a real weapon's published figures, because there
are none to present. Anchor points are named design points, not
"named" cases in the parent catalogues' sense, and the
case_kind column says so.
"""

import csv
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(
    os.path.abspath(__file__)), "..", "..", "vendor", "firearm"))
sys.path.insert(0, os.path.join(os.path.dirname(
    os.path.abspath(__file__)), "..", "..", "vendor", "fusion"))
from baselines import plasma_frequency_hz  # noqa: E402

SEED = 528
LAWSON_TRIPLE = 3.0e21

# (label, mass_g, velocity_mps, diameter_mm, n_m3, t_kev)
ANCHORS = [
    ("Plasma bolt design point — laboratory plasmoid, low",
     0.010, 5.0e4, 20, 1.0e21, 0.10),
    ("Plasma bolt design point — laboratory plasmoid, mid",
     0.050, 2.0e5, 25, 1.0e22, 0.50),
    ("Plasma bolt design point — compact toroid class",
     0.100, 4.0e5, 30, 1.0e23, 1.00),
    ("Plasma bolt design point — dense plasmoid class",
     0.500, 6.0e5, 30, 1.0e24, 2.00),
    ("Plasma rifle design point A", 0.200, 3.0e5, 20, 5.0e22, 0.80),
    ("Plasma rifle design point B", 1.000, 8.0e5, 40, 1.0e24, 3.00),
    ("Plasma rifle design point C (heavy bolt)", 5.000, 5.0e5, 40,
     5.0e23, 2.00),
    ("Plasma rifle design point D (fast, light bolt)", 0.020, 1.0e6, 15,
     1.0e22, 1.50),
]
ENV = {"mass_g": (0.001, 10.0), "vel": (3.0e4, 1.2e6),
       "dia": (15, 20, 25, 30, 40), "n": (1.0e20, 1.0e25),
       "t": (0.05, 5.0)}
N_VARIANTS = 32


def _derive_plasma(mass_g, vel, dia_mm, n_m3, t_kev):
    m = mass_g / 1000.0
    ke = 0.5 * m * vel**2
    area = math.pi * (dia_mm / 2000.0) ** 2
    sectional = m / area
    length_m = 3.2 * dia_mm / 1000.0
    tau = length_m / vel
    r = (n_m3 * t_kev * tau) / LAWSON_TRIPLE
    c0 = 0.5 + 0.5 * r / (1.0 + r)
    return {"ke_j": ke, "area_m2": area, "sectional_kg_m2": sectional,
            "f_char_hz": plasma_frequency_hz(n_m3), "c0": c0,
            "n_m3": n_m3, "t_kev": t_kev, "tau_s": tau}


def _case(case_id, kind, name, mass_g, vel, dia, dist, ang, n, t, basis):
    row = {"case_id": case_id, "case_kind": kind, "name": name,
           "firearm_class": "plasma", "calibre_mm": dia,
           "mass_g": mass_g, "velocity_mps": float(vel),
           "diameter_mm": float(dia), "distance_m": float(dist),
           "angle_deg": float(ang), "source": basis}
    row.update(_derive_plasma(mass_g, float(vel), float(dia), n, t))
    return row


def build_plasma():
    rows = []
    for i, (label, mass, vel, dia, n, t) in enumerate(ANCHORS, 1):
        rows.append(_case(f"PLSN{i:02d}", "design point", label, mass, vel,
                          dia, 10.0, 0.0, n, t,
                          "declared design point; plasma state per the "
                          "fusion record's rules"))
    rng = random.Random(SEED + 505)
    e = ENV
    for k in range(1, N_VARIANTS + 1):
        mass = math.exp(rng.uniform(math.log(e["mass_g"][0]),
                                     math.log(e["mass_g"][1])))
        vel = math.exp(rng.uniform(math.log(e["vel"][0]),
                                   math.log(e["vel"][1])))
        dia = rng.choice(e["dia"])
        n = math.exp(rng.uniform(math.log(e["n"][0]), math.log(e["n"][1])))
        t = math.exp(rng.uniform(math.log(e["t"][0]), math.log(e["t"][1])))
        rows.append(_case(
            f"PLSV{k:03d}", "variant",
            f"plasma variant {k:03d} (seed {SEED} sweep)", mass, vel, dia,
            rng.uniform(3.0, 25.0), rng.choice((0, 0, 0, 15, 30, 45)),
            n, t, "declared-parameter sweep; plasma state per the "
                  "fusion record's rules"))
    return rows


FIELDNAMES = ["case_id", "case_kind", "name", "firearm_class", "calibre_mm",
              "source", "mass_g", "velocity_mps", "diameter_mm", "distance_m",
              "angle_deg", "ke_j", "area_m2", "sectional_kg_m2", "f_char_hz",
              "c0", "n_m3", "t_kev", "tau_s"]


def main():
    rows = build_plasma()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "results", "cases-plasma.csv")
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writeheader()
        for row in rows:
            w.writerow({k: (f"{row[k]:.6g}" if isinstance(row[k], float)
                            else row[k]) for k in FIELDNAMES})
    print(f"plasma: {len(rows)} cases "
          f"({len(ANCHORS)} design points, {len(rows)-len(ANCHORS)} variants)")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
