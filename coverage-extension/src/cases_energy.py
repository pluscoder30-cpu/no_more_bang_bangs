"""Coverage-extension energy-release corpora — reference-parameter
cases for the classes the Aegis record does not carry: FISSION
WEAPONS / PRIMARIES, A BOMB AS ONE CASE, CHEMICAL / CONVENTIONAL
EXPLOSIVE BOMBS.

BASIS, stated once and carried on every row: neither parent
record models these classes. Each case is a fusion-shield
Baseline whose state variables are set from standard published
reference ranges for its class — core/product densities,
temperature scales, release (confinement) timescales, volumes —
named as reference parameters, never blended with the
record-derived fusion corpus of the first test. The engine's
release law is its own coherence-governed burn model standing in
for the class's release dynamics; the verdict quantities are the
engine's own (coherence class and the driven/resting retained
share), exactly as in the fusion family. Absolute energies the
engine integrates for these baselines are the burn model's
output, not the class's yields; yields appear only as the
reference labels and design-power anchors recorded here.

Construction rules (stated, applied uniformly):
  duration_s = 10 x tau_e (the house short-event rule — the
    corpus's z-pinch rule) for every case in all three classes.
  p_aux_w = 1.0e3, the resting minimum of the heating waveform
    (the project's NIF convention; no zero exists).
  b_tesla = 0, power_degradation = False, inertial = True
    (the release timescale scales with sound speed, the
    engine's inertial adjustment).
  design_p_fus_mw = the case's reference yield (or fill energy)
    over its event window, labelled reference.

Class rules:
  fission — compressed-core state: ion density 2e28-1.5e29 m^-3
    (solid-density cores at one-to-two-times compression),
    T 3-10 keV (the 1e7-1e8 K peak scale), tau_e the
    disassembly time 3e-7-1.5e-6 s, V the core volume.
  bomb_one_case — the whole weapon as one baseline: primary and
    secondary together in a single stored-energy system at the
    whole-device yield scale (state ranges in the code).
  chemical — detonation-product gas: density chosen so the
    stored-energy density 3 n kT brackets TNT's 6.7e9 J/m^3
    (n 2e25-8e25 m^-3), T 0.26-0.43 keV (3,000-5,000 K product
    temperature), V = fill mass / 1,600 kg/m^3, tau_e the
    detonation transit across the charge diameter at
    6,800 m/s.
"""

import csv
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(
    os.path.abspath(__file__)), "..", "..", "vendor", "fusion"))
from baselines import Baseline  # noqa: E402

SEED = 528
KT_J = 4.184e12          # one kiloton TNT equivalent, joules
TNT_MJ_KG = 4.184        # MJ per kg TNT
RESTING_P_AUX_W = 1.0e3  # resting minimum; no zero exists


def _baseline(name, kind, n, t, tau, vol, design_mw):
    return Baseline(name=name, kind=kind, n_m3=n, t_kev=t, tau_e=tau,
                    volume_m3=vol, b_tesla=0.0, p_aux_w=RESTING_P_AUX_W,
                    duration_s=10.0 * tau, power_degradation=False,
                    inertial=True, design_p_fus_mw=design_mw)


def _row(case_id, kind_label, name, cls, b, ref_yield_j, basis, extra=""):
    return {"case_id": case_id, "case_kind": kind_label, "name": name,
            "threat_class": cls, "n_m3": b.n_m3, "t_kev": b.t_kev,
            "tau_e_s": b.tau_e, "volume_m3": b.volume_m3,
            "duration_s": b.duration_s, "c0": b.c0, "w0_j": b.w0_j,
            "ref_yield_j": ref_yield_j, "source": basis, "extra": extra,
            "baseline": b}


# --- Class 1: fission weapons / primaries -------------------------
# (label, yield class kt, n, T keV, tau s, V m^3)
FISSION_NAMED = [
    ("Sub-kt primary class (~0.2 kt)", 0.2, 3.0e28, 3.0, 1.0e-6, 8.0e-5),
    ("Tactical primary class (~1 kt)", 1.0, 4.0e28, 4.0, 8.0e-7, 1.0e-4),
    ("Gun-type U class (~15 kt)", 15.0, 5.0e28, 5.0, 1.0e-6, 2.0e-4),
    ("Implosion Pu class (~21 kt)", 21.0, 8.0e28, 8.0, 5.0e-7, 1.5e-4),
    ("Boosted primary class (~50 kt)", 50.0, 1.0e29, 10.0, 4.0e-7, 2.0e-4),
    ("Large primary class (~100 kt)", 100.0, 1.2e29, 10.0, 6.0e-7, 3.0e-4),
]
FISSION_ENV = {"n": (2.0e28, 1.5e29), "t": (3.0, 10.0),
               "tau": (3.0e-7, 1.5e-6), "vol": (5.0e-5, 5.0e-4),
               "kt": (0.1, 120.0)}

# --- Class 2: a bomb as one case ----------------------------------
BOMB_NAMED = [
    ("15 kt fission weapon, whole", 15.0, 6.0e28, 6.0, 1.2e-6, 5.0e-4),
    ("100 kt two-stage weapon, whole", 100.0, 3.0e29, 10.0, 1.5e-6, 2.0e-3),
    ("300 kt two-stage weapon, whole", 300.0, 5.0e29, 12.0, 2.0e-6, 4.0e-3),
    ("500 kt two-stage weapon, whole", 500.0, 6.0e29, 12.0, 2.2e-6, 6.0e-3),
    ("1 Mt two-stage weapon, whole", 1000.0, 8.0e29, 12.0, 2.5e-6, 8.0e-3),
    ("10 Mt two-stage weapon, whole", 10000.0, 1.5e30, 15.0, 3.0e-6, 3.0e-2),
]
BOMB_ENV = {"n": (5.0e28, 2.0e30), "t": (6.0, 15.0),
            "tau": (1.0e-6, 4.0e-6), "vol": (5.0e-4, 5.0e-2),
            "kt": (10.0, 12000.0)}

# --- Class 3: chemical / conventional explosive bombs -------------
# (label, fill kg TNT-equivalent, T keV)
CHEM_NAMED = [
    ("1 kg charge class", 1.0, 0.35),
    ("Mk 82 class (~87 kg fill)", 87.0, 0.37),
    ("500 kg bomb class (~250 kg fill)", 250.0, 0.37),
    ("1,000 kg bomb class (~500 kg fill)", 500.0, 0.39),
    ("GBU-57 class (~2,400 kg fill)", 2400.0, 0.40),
    ("MOAB class (~8,500 kg fill)", 8500.0, 0.40),
]
CHEM_ENV = {"fill": (0.5, 10000.0), "n": (2.0e25, 8.0e25),
            "t": (0.26, 0.43)}
CHEM_DENSITY = 1600.0    # kg/m^3, cast explosive
CHEM_DET_VEL = 6800.0    # m/s, detonation velocity scale


def _chem_params(fill_kg, n, t):
    vol = fill_kg / CHEM_DENSITY
    radius = (3.0 * vol / (4.0 * math.pi)) ** (1.0 / 3.0)
    tau = 2.0 * radius / CHEM_DET_VEL
    return vol, tau


def _sweep(rng, prefix, cls, kind, env, n_var, make):
    rows = []
    for k in range(1, n_var + 1):
        rows.append(make(rng, f"{prefix}V{k:03d}", k))
    return rows


def build_fission():
    rows = []
    for i, (label, kt, n, t, tau, vol) in enumerate(FISSION_NAMED, 1):
        y = kt * KT_J
        b = _baseline(label, "fission", n, t, tau, vol, y / (10.0 * tau) / 1e6)
        rows.append(_row(f"FISN{i:02d}", "named", label, "fission", b, y,
                         "published reference ranges"))
    rng = random.Random(SEED + 11)
    e = FISSION_ENV

    def make(rng, cid, k):
        n = math.exp(rng.uniform(math.log(e["n"][0]), math.log(e["n"][1])))
        t = rng.uniform(*e["t"])
        tau = math.exp(rng.uniform(math.log(e["tau"][0]),
                                   math.log(e["tau"][1])))
        vol = math.exp(rng.uniform(math.log(e["vol"][0]),
                                   math.log(e["vol"][1])))
        kt = math.exp(rng.uniform(math.log(e["kt"][0]), math.log(e["kt"][1])))
        y = kt * KT_J
        b = _baseline(f"fission variant {k:03d} (seed {SEED} sweep)",
                      "fission", n, t, tau, vol, y / (10.0 * tau) / 1e6)
        return _row(cid, "variant", b.name, "fission", b, y,
                    "reference-parameter sweep")
    rows.extend(_sweep(rng, "FIS", "fission", "variant", e, 34, make))
    return rows


def build_bomb():
    rows = []
    for i, (label, kt, n, t, tau, vol) in enumerate(BOMB_NAMED, 1):
        y = kt * KT_J
        b = _baseline(label, "bomb_one_case", n, t, tau, vol,
                      y / (10.0 * tau) / 1e6)
        rows.append(_row(f"BMBN{i:02d}", "named", label, "bomb_one_case",
                         b, y, "published reference ranges"))
    rng = random.Random(SEED + 22)
    e = BOMB_ENV

    def make(rng, cid, k):
        n = math.exp(rng.uniform(math.log(e["n"][0]), math.log(e["n"][1])))
        t = rng.uniform(*e["t"])
        tau = math.exp(rng.uniform(math.log(e["tau"][0]),
                                   math.log(e["tau"][1])))
        vol = math.exp(rng.uniform(math.log(e["vol"][0]),
                                   math.log(e["vol"][1])))
        kt = math.exp(rng.uniform(math.log(e["kt"][0]), math.log(e["kt"][1])))
        y = kt * KT_J
        b = _baseline(f"bomb-as-one-case variant {k:03d} (seed {SEED} sweep)",
                      "bomb_one_case", n, t, tau, vol, y / (10.0 * tau) / 1e6)
        return _row(cid, "variant", b.name, "bomb_one_case", b, y,
                    "reference-parameter sweep")
    rows.extend(_sweep(rng, "BMB", "bomb_one_case", "variant", e, 34, make))
    return rows


def build_chemical():
    rows = []
    for i, (label, fill, t) in enumerate(CHEM_NAMED, 1):
        vol, tau = _chem_params(fill, None, t)
        n = 4.0e25
        y = fill * TNT_MJ_KG * 1.0e6
        b = _baseline(label, "chemical", n, t, tau, vol,
                      y / (10.0 * tau) / 1e6)
        rows.append(_row(f"CHMN{i:02d}", "named", label, "chemical", b, y,
                         "published reference ranges",
                         extra=f"fill {fill:g} kg TNT-eq"))
    rng = random.Random(SEED + 33)
    e = CHEM_ENV

    def make(rng, cid, k):
        fill = math.exp(rng.uniform(math.log(e["fill"][0]),
                                    math.log(e["fill"][1])))
        n = math.exp(rng.uniform(math.log(e["n"][0]), math.log(e["n"][1])))
        t = rng.uniform(*e["t"])
        vol, tau = _chem_params(fill, n, t)
        y = fill * TNT_MJ_KG * 1.0e6
        b = _baseline(f"chemical variant {k:03d} (seed {SEED} sweep)",
                      "chemical", n, t, tau, vol, y / (10.0 * tau) / 1e6)
        return _row(cid, "variant", b.name, "chemical", b, y,
                    "reference-parameter sweep",
                    extra=f"fill {fill:.4g} kg TNT-eq")
    rows.extend(_sweep(rng, "CHM", "chemical", "variant", e, 34, make))
    return rows


def build_all():
    return {"fission": build_fission(), "bomb_one_case": build_bomb(),
            "chemical": build_chemical()}


FIELDNAMES = ["case_id", "case_kind", "name", "threat_class", "source",
              "n_m3", "t_kev", "tau_e_s", "volume_m3", "duration_s", "c0",
              "w0_j", "ref_yield_j", "extra"]


def main():
    corpora = build_all()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "results", "cases-energy.csv")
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
