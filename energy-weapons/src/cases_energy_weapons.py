"""ENERGY-WEAPONS corpora for the AEGIS STILLPOINT NULLIFICATION
converted corporate batteries (Chris's order, 2026-12-10 14:13 MST).

Five classes, each run as a converted corporate battery against
the COMBINED shield. Every class's threat is an ARRIVAL crossing
the shield zone, so every class rides the packet road — the
coverage extension's stated reason for putting plasma there,
applied to the family. The engine's per-case inputs are:
velocity_mps, c0, angle_deg, distance_m (the shield-zone path the
arrival crosses), f_char_hz, sectional_kg_m2, ke_j.

BASES — stated per class, never blended:

  plasma          the coverage extension's corpus, imported
                  read-only (declared design points; the bolt's
                  plasma state assigned by the fusion record's
                  own rules — see that lane's cases_plasma.py).
  laser           anchors at PUBLISHED programme power classes
                  (30/50/100/150/300 kW and 1 MW HEL classes are
                  public programme figures); point geometry
                  DECLARED (1.07 um fibre wavelength, 10 cm spot
                  at a 1 km standoff class, 10 m zone).
  hpm             DECLARED design points throughout — public
                  figures for high-power-microwave systems are
                  band classes, not nameplate tables; carriers
                  are the public band classes (L/S/C/X), pulse
                  energies and footprints declared.
  particle_beam   DECLARED design points at published programme
                  DESIGN ranges (SDI-era neutral/charged beam
                  design literature: particle energies and pulse
                  energy classes); spot, stream mass, and pulse
                  density declared.
  em_launch       anchors at PUBLISHED programme figures
                  (railgun muzzle-energy classes, HVP class);
                  coil points DECLARED at laboratory scale.

DERIVATION RULES — the record's own, stated once here:

  - Packet coherence C0 by the packet road's stated rule (the
    firearms catalogue's): r = (KE / face area) / 8.0e6 J/m^2,
    C0 = 1/2 + 1/2 * r/(1+r). (Plasma keeps the extension's
    assignment — the Aegis triple-product rule — because its
    corpus is imported as built.)
  - Beam packets (laser, HPM): velocity = c. The packet's mass
    is the delivered energy's mass-equivalent, m = E/c^2 — a
    stated conversion, carried on every row. Sectional density
    = m_eq / spot (or footprint) area. f_char = the beam's
    carrier frequency (laser: c/lambda; HPM: the microwave
    carrier) — the beam's own dominant frequency, as the
    plasmoid's was its plasma frequency.
  - Particle beam: velocity = beta * c at the anchor's particle
    energy; f_char = the beam pulse's plasma frequency by the
    fusion record's own definition (baselines.plasma_frequency_hz)
    on the declared pulse density; sectional = declared stream
    mass / spot area; C0 by the catalogue rule on pulse energy.
  - EM launch: the firearms catalogue's own derive() — this
    class is the catalogue's species (a physical projectile):
    f_char = v / (3.2 calibres), C0 by the catalogue rule.

BLOCKS — every class is built in blocks, so the battery's
DIFFERENCE can be counted per block:

  point      the certified point: fixed zone (10 m), fixed
             target (0 deg), nameplate delivery.
  path       the path changing along its length: zone path
             {3, 25, 50} m at the point geometry; for beam
             classes also the arrival spot grown by standoff
             factors {2x, 4x} (diffraction/divergence — area
             scales as the square, sectional and C0 recomputed).
  incidence  incidence changing as the target manoeuvres:
             {30, 60} degrees at the point zone.
  dwell      dwell time on a moving target: per-packet delivered
             energy scaled by {0.5, 0.25} at UNCHANGED nameplate
             power (the target's motion cuts the dwell; the
             standard still quotes the power). Beam classes and
             particle beam; not built for plasma (its C0 rule
             already carries the bolt's transit across its own
             length) or EM launch (single-shot class) — stated,
             not silent.
  train      pulse trains, built by the runner from anchors:
             accumulation splits (the nameplate total delivered
             as 1 / 6 / 24 packets), jitter trains (laser, HPM:
             per-packet angles drawn seeded from a declared
             jitter sigma), salvo/burst (EM launch, plasma).

Seed 528 throughout — the house seed.
"""

import math
import os
import random
import sys

# Path order matters: 'catalogue' exists in both vendored
# engine trees (vendor/firearm and vendor/fusion). The firearm
# copy must win (its derive() is the packet road's);
# 'baselines' exists only in the fusion copy. Import catalogue
# first so the module cache pins the firearm copy.
_ROOT = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(_ROOT, "vendor", "fusion"))
sys.path.insert(0, os.path.join(_ROOT, "coverage-extension", "src"))
sys.path.insert(0, os.path.join(_ROOT, "vendor", "firearm"))

from catalogue import derive as catalogue_derive  # noqa: E402
from baselines import plasma_frequency_hz  # noqa: E402  (fusion record)

C_LIGHT = 299_792_458.0
SEED = 528
POINT_ZONE_M = 10.0

CLASSES = ("plasma", "laser", "hpm", "particle_beam", "em_launch")


def _c0_catalogue(ke_j, area_m2):
    r = (ke_j / area_m2) / 8.0e6
    return 0.5 + 0.5 * r / (1.0 + r)


def _beam_packet(ke_j, spot_dia_m, f_char_hz):
    """A beam delivery as one packet: mass-equivalent from the
    delivered energy (stated conversion), face = the spot."""
    m_eq = ke_j / C_LIGHT**2
    area = math.pi * (spot_dia_m / 2.0) ** 2
    return {"ke_j": ke_j, "area_m2": area,
            "sectional_kg_m2": m_eq / area,
            "f_char_hz": f_char_hz,
            "c0": _c0_catalogue(ke_j, area), "mass_eq_kg": m_eq}


def _case(case_id, kind, block, cls, name, vel, dia_mm, dist, ang,
          derived, basis, extra=None):
    row = {"case_id": case_id, "case_kind": kind, "block": block,
           "weapon_class": cls, "name": name,
           "velocity_mps": float(vel), "diameter_mm": float(dia_mm),
           "distance_m": float(dist), "angle_deg": float(ang),
           "source": basis}
    row.update(derived)
    if extra:
        row.update(extra)
    return row


# ---------------------------------------------------------------- plasma
def build_plasma():
    """The extension's corpus, imported as built; its 8 design
    points stand at the standard scenario (10 m, 0 deg) and form
    the POINT block; its 32 variants swept distance 3-25 m and
    angles {0,15,30,45} and form the MOTION (path/incidence)
    block, labelled as the extension's own sweep."""
    import cases_plasma
    rows = []
    for c in cases_plasma.build_plasma():
        block = "point" if c["case_kind"] == "design point" else "motion"
        rows.append({
            "case_id": c["case_id"], "case_kind": c["case_kind"],
            "block": block, "weapon_class": "plasma",
            "name": c["name"], "velocity_mps": c["velocity_mps"],
            "diameter_mm": c["diameter_mm"],
            "distance_m": c["distance_m"], "angle_deg": c["angle_deg"],
            "source": c["source"], "ke_j": c["ke_j"],
            "area_m2": c["area_m2"],
            "sectional_kg_m2": c["sectional_kg_m2"],
            "f_char_hz": c["f_char_hz"], "c0": c["c0"],
            "mass_g": c["mass_g"], "n_m3": c["n_m3"],
            "t_kev": c["t_kev"]})
    return rows


# ---------------------------------------------------------------- laser
LASER_WAVELENGTH_M = 1.07e-6
LASER_F_CHAR = C_LIGHT / LASER_WAVELENGTH_M
LASER_POINT_SPOT_M = 0.10
# (label, power_kw, dwell_s) — published programme power classes;
# dwell and spot are the declared point geometry.
LASER_ANCHORS = [
    ("HEL 30 kW class point", 30.0, 2.0),
    ("HEL 50 kW class point", 50.0, 2.0),
    ("HEL 100 kW class point", 100.0, 2.0),
    ("HEL 150 kW class point", 150.0, 2.0),
    ("HEL 300 kW class point", 300.0, 2.0),
    ("HEL 300 kW class, long dwell", 300.0, 4.0),
    ("HEL 50 kW class, short dwell", 50.0, 0.5),
    ("HEL 1 MW class point", 1000.0, 2.0),
]


def _laser_derived(power_kw, dwell_s, spot_m):
    return _beam_packet(power_kw * 1000.0 * dwell_s, spot_m, LASER_F_CHAR)


def build_laser():
    rows = []
    basis = ("published programme power class; declared point "
             "geometry (1.07 um, spot, dwell)")
    for i, (label, kw, dwell) in enumerate(LASER_ANCHORS, 1):
        d = _laser_derived(kw, dwell, LASER_POINT_SPOT_M)
        rows.append(_case(f"LASN{i:02d}", "anchor", "point", "laser",
                          label, C_LIGHT, LASER_POINT_SPOT_M * 1000.0,
                          POINT_ZONE_M, 0.0, d, basis,
                          {"power_kw": kw, "dwell_s": dwell,
                           "spot_m": LASER_POINT_SPOT_M}))
    rng = random.Random(SEED + 611)
    for k in range(1, 17):
        kw = math.exp(rng.uniform(math.log(10.0), math.log(1000.0)))
        dwell = rng.uniform(0.25, 4.0)
        spot = rng.uniform(0.05, 0.20)
        d = _laser_derived(kw, dwell, spot)
        rows.append(_case(f"LASV{k:03d}", "variant", "point", "laser",
                          f"laser variant {k:03d} (seed {SEED} sweep)",
                          C_LIGHT, spot * 1000.0, POINT_ZONE_M, 0.0, d,
                          "seeded sweep inside the declared class "
                          "envelope (power, dwell, spot)",
                          {"power_kw": kw, "dwell_s": dwell,
                           "spot_m": spot}))
    return rows


# ---------------------------------------------------------------- hpm
# (label, pulse_kj, carrier_ghz, footprint_m) — DECLARED design
# points; carriers are the public band classes.
HPM_ANCHORS = [
    ("HPM wide-area class point", 1.0, 1.3, 100.0),
    ("HPM 10 kJ S-band point", 10.0, 3.0, 30.0),
    ("HPM 10 kJ X-band point", 10.0, 9.5, 10.0),
    ("HPM 100 kJ C-band point", 100.0, 5.8, 30.0),
    ("HPM 100 kJ L-band point", 100.0, 1.3, 100.0),
    ("HPM 1 MJ heavy class point", 1000.0, 5.8, 30.0),
    ("HPM 1 kJ X-band tight point", 1.0, 9.5, 10.0),
    ("HPM 50 kJ L-band point", 50.0, 1.3, 150.0),
]


def _hpm_derived(pulse_kj, carrier_ghz, footprint_m):
    return _beam_packet(pulse_kj * 1000.0, footprint_m,
                        carrier_ghz * 1.0e9)


def build_hpm():
    rows = []
    basis = ("declared design point (pulse energy, carrier band, "
             "footprint) — no nameplate table exists to copy")
    for i, (label, kj, ghz, foot) in enumerate(HPM_ANCHORS, 1):
        d = _hpm_derived(kj, ghz, foot)
        rows.append(_case(f"HPMN{i:02d}", "anchor", "point", "hpm",
                          label, C_LIGHT, foot * 1000.0, POINT_ZONE_M,
                          0.0, d, basis,
                          {"pulse_kj": kj, "carrier_ghz": ghz,
                           "spot_m": foot}))
    rng = random.Random(SEED + 622)
    bands = (1.3, 3.0, 5.8, 9.5)
    for k in range(1, 17):
        kj = math.exp(rng.uniform(math.log(0.5), math.log(1000.0)))
        ghz = rng.choice(bands)
        foot = math.exp(rng.uniform(math.log(5.0), math.log(200.0)))
        d = _hpm_derived(kj, ghz, foot)
        rows.append(_case(f"HPMV{k:03d}", "variant", "point", "hpm",
                          f"hpm variant {k:03d} (seed {SEED} sweep)",
                          C_LIGHT, foot * 1000.0, POINT_ZONE_M, 0.0, d,
                          "seeded sweep inside the declared class "
                          "envelope (pulse energy, band, footprint)",
                          {"pulse_kj": kj, "carrier_ghz": ghz,
                           "spot_m": foot}))
    return rows


# ---------------------------------------------------------------- particle beam
# (label, beta, pulse_mj, spot_cm, stream_mass_mg, n_m3) — DECLARED
# design points at published programme design ranges.
PB_ANCHORS = [
    ("Proton beam 100 MeV point", 0.428, 1.0, 5.0, 1.0, 1.0e16),
    ("Proton beam 250 MeV point", 0.614, 10.0, 5.0, 5.0, 1.0e17),
    ("Electron beam 10 MeV point", 0.9988, 0.1, 2.0, 0.05, 1.0e15),
    ("Electron beam 50 MeV point", 0.99998, 1.0, 2.0, 0.10, 1.0e16),
    ("Proton beam 100 MeV, wide spot", 0.428, 0.1, 10.0, 0.20, 1.0e15),
    ("Neutral beam 200 MeV point", 0.566, 5.0, 8.0, 3.0, 5.0e16),
    ("Electron beam 25 MeV point", 0.9897, 0.5, 3.0, 0.08, 5.0e15),
    ("Proton beam 500 MeV point", 0.758, 10.0, 5.0, 4.0, 1.0e17),
]


def _pb_derived(pulse_mj, spot_cm, mass_mg, n_m3):
    ke = pulse_mj * 1.0e6
    area = math.pi * (spot_cm / 200.0) ** 2
    return {"ke_j": ke, "area_m2": area,
            "sectional_kg_m2": (mass_mg / 1.0e6) / area,
            "f_char_hz": plasma_frequency_hz(n_m3),
            "c0": _c0_catalogue(ke, area), "n_m3": n_m3}


def build_particle_beam():
    rows = []
    basis = ("declared design point at published programme design "
             "ranges (particle energy, pulse class); spot, stream "
             "mass, pulse density declared")
    for i, (label, beta, mj, spot, mg, n) in enumerate(PB_ANCHORS, 1):
        d = _pb_derived(mj, spot, mg, n)
        rows.append(_case(f"PBN{i:02d}", "anchor", "point",
                          "particle_beam", label, beta * C_LIGHT,
                          spot * 10.0, POINT_ZONE_M, 0.0, d, basis,
                          {"pulse_mj": mj, "beta": beta,
                           "spot_m": spot / 100.0, "mass_mg": mg}))
    rng = random.Random(SEED + 633)
    betas = (0.428, 0.566, 0.614, 0.758, 0.9897, 0.9988)
    dens = (1.0e15, 1.0e16, 1.0e17)
    for k in range(1, 17):
        mj = math.exp(rng.uniform(math.log(0.05), math.log(20.0)))
        beta = rng.choice(betas)
        spot = rng.uniform(2.0, 10.0)
        mg = math.exp(rng.uniform(math.log(0.02), math.log(5.0)))
        n = rng.choice(dens)
        d = _pb_derived(mj, spot, mg, n)
        rows.append(_case(f"PBV{k:03d}", "variant", "point",
                          "particle_beam",
                          f"particle beam variant {k:03d} "
                          f"(seed {SEED} sweep)", beta * C_LIGHT,
                          spot * 10.0, POINT_ZONE_M, 0.0, d,
                          "seeded sweep inside the declared class "
                          "envelope (pulse energy, beta, spot, "
                          "stream mass, density)",
                          {"pulse_mj": mj, "beta": beta,
                           "spot_m": spot / 100.0, "mass_mg": mg}))
    return rows


# ---------------------------------------------------------------- em launch
# (label, mass_g, velocity_mps, diameter_mm, kind-note)
EM_ANCHORS = [
    # 32 MJ class: velocity derived from the class muzzle energy
    # at the stated mass (v = sqrt(2E/m) = 1,789 m/s at 20 kg).
    ("Railgun 32 MJ class (programme muzzle-energy class)",
     20000.0, 1789.0, 155.0),
    ("Railgun 64 MJ goal class (programme figures)", 20000.0, 2530.0, 155.0),
    # HVP: programme reporting puts the class at Mach 3.
    ("HVP class point (programme reporting, Mach 3 class)",
     12700.0, 1030.0, 155.0),
    ("Railgun 5-inch class point (declared)", 12000.0, 2000.0, 127.0),
    ("Railgun subscale point (declared)", 2000.0, 2200.0, 60.0),
    ("HVP light class point (declared)", 8000.0, 1600.0, 105.0),
    ("Coilgun laboratory point (declared)", 50.0, 500.0, 40.0),
    ("Coilgun demonstrator point (declared)", 500.0, 300.0, 80.0),
]


def build_em_launch():
    rows = []
    for i, (label, mass, vel, dia) in enumerate(EM_ANCHORS, 1):
        d = catalogue_derive(mass, vel, dia)
        kind = "anchor"
        rows.append(_case(f"EMN{i:02d}", kind, "point", "em_launch",
                          label, vel, dia, POINT_ZONE_M, 0.0,
                          {"ke_j": d["ke_j"], "area_m2": d["area_m2"],
                           "sectional_kg_m2": d["sectional_kg_m2"],
                           "f_char_hz": d["f_char_hz"], "c0": d["c0"]},
                          "programme figures" if "programme" in label
                          else "declared design point",
                          {"mass_g": mass}))
    rng = random.Random(SEED + 644)
    dias = (40.0, 60.0, 80.0, 105.0, 127.0, 155.0)
    for k in range(1, 17):
        mass = math.exp(rng.uniform(math.log(50.0), math.log(25000.0)))
        vel = rng.uniform(300.0, 2600.0)
        dia = rng.choice(dias)
        d = catalogue_derive(mass, vel, dia)
        rows.append(_case(f"EMV{k:03d}", "variant", "point", "em_launch",
                          f"em launch variant {k:03d} "
                          f"(seed {SEED} sweep)", vel, dia,
                          POINT_ZONE_M, 0.0,
                          {"ke_j": d["ke_j"], "area_m2": d["area_m2"],
                           "sectional_kg_m2": d["sectional_kg_m2"],
                           "f_char_hz": d["f_char_hz"], "c0": d["c0"]},
                          "seeded sweep inside the class envelope "
                          "(mass, velocity, calibre)",
                          {"mass_g": mass}))
    return rows


BUILDERS = {"plasma": build_plasma, "laser": build_laser,
            "hpm": build_hpm, "particle_beam": build_particle_beam,
            "em_launch": build_em_launch}

FIELDNAMES = ["case_id", "case_kind", "block", "weapon_class", "name",
              "source", "velocity_mps", "diameter_mm", "distance_m",
              "angle_deg", "ke_j", "area_m2", "sectional_kg_m2",
              "f_char_hz", "c0"]


def main():
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "..", "results")
    os.makedirs(out_dir, exist_ok=True)
    import csv
    for cls, fn in BUILDERS.items():
        rows = fn()
        out = os.path.join(out_dir, f"cases-{cls}.csv")
        with open(out, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=FIELDNAMES,
                               extrasaction="ignore")
            w.writeheader()
            for row in rows:
                w.writerow({k: (f"{row[k]:.6g}"
                                if isinstance(row[k], float) else row[k])
                            for k in FIELDNAMES})
        print(f"{cls}: {len(rows)} point/motion cases -> {out}")


if __name__ == "__main__":
    main()
