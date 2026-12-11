"""The 500-case catalogue — every corporate fusion design we can pull,
plus parameterised variants sweeping the published design space.

Two kinds of case, labelled honestly everywhere (the catalogue CSV,
the research notes, and the report):

  named    — a real device or published design, at its published
             design-point parameters (category 1, design numbers;
             sources in research/catalogue-500-notes.md).
  variant  — a parameterised sweep point inside the documented
             operating ranges of its device class. A variant is NOT a
             real reactor and is never presented as one.

Per case the catalogue also records the governing fusion standards
(the yardsticks of research/catalogue-500-notes.md): Lawson triple
product, design Q, and — for tokamaks, where they apply — the
Greenwald density fraction, Troyon normalised beta, the kink safety
factor q95, and the IPB98(y,2) confinement H-factor.

Coherence C0 is assigned by the project's existing stated rule
(baselines.py): r = (n T tau_E)/3e21, C0 = 1/2 + 1/2 * r/(1+r).
No new physics rules are introduced here; the generation rules for
variants (documented additions, research/catalogue-500-notes.md §4)
only choose design points — the shield physics is untouched.

Run:  python3 src/catalogue.py     (writes data/cases-500.csv)
"""

import csv
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from baselines import KEV_J, LAWSON_TRIPLE, fusion_power_w, plasma_frequency_hz

MU0 = 4.0e-7 * math.pi
RESTING_P_AUX_W = 1.0e3   # the resting minimum of the heating waveform
                          # (no zero exists) — used where a design has
                          # no auxiliary heating during the burn (ICF).

# ---------------------------------------------------------------------------
# Named designs. Fields:
#   name, device_class, n_m3, t_kev, tau_e_s, volume_m3, b_tesla,
#   p_aux_w, duration_s, design_p_fus_mw (published; None = computed
#   from the project's own fusion-power formula and marked so),
#   ip_ma, r_m, a_m, kappa (tokamak geometry; None where not applicable),
#   source key (research/catalogue-500-notes.md §2)
# Duration rule (documented addition): magnetic classes run 5 tau_E of
# the case's burn; ICF runs 2 tau_E (as the project's NIF baseline);
# Z-pinch runs 10 tau_E. ITER / SPARC / NIF carry the project's own
# baseline durations so the named cases reproduce the original three.
# ---------------------------------------------------------------------------

def _dur(cls, tau):
    if cls == "icf":
        return 2.0 * tau
    if cls == "zpinch":
        return 10.0 * tau
    return 5.0 * tau


def _named(name, cls, n, t, tau, vol, b, p_aux, pfus, ip, r, a, kappa, src,
           duration=None):
    return {
        "name": name, "device_class": cls, "n_m3": n, "t_kev": t,
        "tau_e_s": tau, "volume_m3": vol, "b_tesla": b, "p_aux_w": p_aux,
        "duration_s": duration if duration is not None else _dur(cls, tau),
        "design_p_fus_mw": pfus, "ip_ma": ip, "r_m": r, "a_m": a,
        "kappa": kappa, "source": src,
    }


NAMED = [
    # --- Tokamaks -----------------------------------------------------
    _named("ITER", "tokamak", 1.0e20, 15.0, 3.0, 490.0, 5.3, 50.0e6, 500.0,
           15.0, 6.2, 2.0, 1.85, "iter-org", duration=10.0),
    _named("SPARC", "tokamak", 3.1e20, 9.0, 0.8, 12.0, 12.2, 25.0e6, 140.0,
           8.7, 1.85, 0.57, 1.75, "sparc-jpp2020", duration=5.0),
    _named("ARC (CFS/MIT design)", "tokamak", 1.5e20, 12.0, 1.2, 83.0, 9.2,
           35.0e6, 525.0, 7.8, 3.3, 1.13, 1.6, "arc-fusengdes2015"),
    _named("CFETR", "tokamak", 1.2e20, 15.0, 3.0, 1100.0, 6.5, 70.0e6, 1000.0,
           12.0, 7.2, 2.2, 1.8, "cfetr-design"),
    _named("EU DEMO (DEMO1 design)", "tokamak", 1.0e20, 15.0, 3.5, 2500.0,
           6.0, 80.0e6, 2000.0, 18.0, 9.0, 2.9, 1.6, "eu-demo-design"),
    _named("K-DEMO (design)", "tokamak", 1.1e20, 15.0, 3.0, 900.0, 7.0,
           80.0e6, 1500.0, 12.0, 6.8, 2.1, 1.7, "k-demo-design"),
    _named("Ignitor (design)", "tokamak", 1.0e21, 10.0, 0.5, 10.0, 13.0,
           10.0e6, 100.0, 11.0, 1.3, 0.47, 1.8, "ignitor-design"),
    _named("FIRE (design)", "tokamak", 5.0e20, 12.0, 1.0, 25.0, 10.0,
           20.0e6, 150.0, 7.7, 2.14, 0.6, 1.8, "fire-design"),
    _named("JET", "tokamak", 1.0e20, 10.0, 0.5, 80.0, 3.45, 30.0e6, 16.0,
           3.0, 2.96, 0.96, 1.7, "jet-eurofusion"),
    _named("TFTR", "tokamak", 1.0e20, 20.0, 0.25, 35.0, 5.0, 40.0e6, 10.7,
           2.7, 2.4, 0.85, 1.4, "tftr-pppl"),
    _named("JT-60U", "tokamak", 8.0e19, 15.0, 0.4, 90.0, 4.2, 40.0e6, None,
           3.0, 3.4, 1.0, 1.6, "jt60-qst"),
    _named("JT-60SA", "tokamak", 8.0e19, 10.0, 0.5, 60.0, 2.25, 41.0e6, None,
           5.5, 2.55, 0.95, 1.7, "jt60sa-qst"),
    _named("DIII-D", "tokamak", 1.0e20, 10.0, 0.15, 20.0, 2.1, 20.0e6, None,
           2.0, 1.67, 0.67, 1.8, "diiid-ga"),
    _named("ASDEX Upgrade", "tokamak", 1.0e20, 8.0, 0.2, 13.0, 2.5, 20.0e6,
           None, 1.2, 1.65, 0.5, 1.6, "aug-ipp"),
    _named("EAST", "tokamak", 5.0e19, 8.0, 0.3, 16.0, 3.5, 10.0e6, None,
           1.0, 1.85, 0.45, 1.7, "east-asipp"),
    _named("KSTAR", "tokamak", 6.0e19, 10.0, 0.3, 17.0, 3.5, 8.0e6, None,
           2.0, 1.8, 0.5, 1.8, "kstar-nfri"),
    _named("WEST (Tore Supra)", "tokamak", 6.0e19, 5.0, 0.3, 25.0, 4.5,
           10.0e6, None, 1.7, 2.25, 0.7, 1.4, "west-cea"),
    _named("HL-2M", "tokamak", 8.0e19, 8.0, 0.2, 20.0, 2.2, 10.0e6, None,
           2.5, 1.78, 0.65, 1.7, "hl2m-swIP"),
    _named("T-15MD", "tokamak", 6.0e19, 8.0, 0.2, 13.0, 2.0, 15.0e6, None,
           2.0, 1.48, 0.67, 1.5, "t15md-kurchatov"),
    _named("FTU", "tokamak", 1.5e20, 6.0, 0.1, 1.4, 8.0, 5.0e6, None,
           1.6, 0.93, 0.28, 1.3, "ftu-enea"),
    _named("Alcator C-Mod", "tokamak", 2.0e20, 5.0, 0.07, 0.9, 5.4, 5.0e6,
           None, 1.5, 0.67, 0.22, 1.6, "cmod-mit"),
    _named("TCV", "tokamak", 5.0e19, 5.0, 0.05, 1.5, 1.45, 2.0e6, None,
           1.0, 0.88, 0.25, 1.6, "tcv-epfl"),
    _named("COMPASS", "tokamak", 5.0e19, 2.0, 0.02, 0.6, 1.15, 0.5e6, None,
           0.4, 0.56, 0.23, 1.7, "compass-ipp"),
    _named("SST-1", "tokamak", 3.0e19, 2.0, 0.05, 0.8, 3.0, 1.0e6, None,
           0.22, 1.1, 0.2, 1.7, "sst1-ipr"),
    _named("ADITYA-U", "tokamak", 2.0e19, 0.5, 0.01, 0.9, 1.2, 0.3e6, None,
           0.2, 0.75, 0.25, 1.2, "aditya-ipr"),
    _named("HT-7", "tokamak", 3.0e19, 2.0, 0.05, 1.6, 2.0, 1.0e6, None,
           0.25, 1.22, 0.27, 1.3, "ht7-asipp"),
    _named("J-TEXT", "tokamak", 4.0e19, 1.0, 0.03, 1.2, 2.0, 0.5e6, None,
           0.2, 1.05, 0.25, 1.2, "jtext-hust"),
    _named("MAST-U (spherical)", "tokamak", 5.0e19, 5.0, 0.05, 8.0, 0.8,
           5.0e6, None, 2.0, 0.85, 0.65, 2.0, "mastu-ccfe"),
    _named("NSTX-U (spherical)", "tokamak", 1.0e20, 8.0, 0.05, 12.0, 1.0,
           10.0e6, None, 2.0, 0.93, 0.62, 2.0, "nstxu-pppl"),
    _named("ST40 (spherical)", "tokamak", 1.0e20, 8.6, 0.03, 0.6, 3.0, 2.0e6,
           None, 2.0, 0.4, 0.25, 1.8, "st40-te"),
    _named("Globus-M2 (spherical)", "tokamak", 5.0e19, 3.0, 0.01, 0.4, 0.5,
           1.0e6, None, 0.5, 0.36, 0.24, 1.8, "globus-ioffe"),
    _named("QUEST (spherical)", "tokamak", 1.0e19, 0.5, 0.01, 1.5, 0.25,
           0.5e6, None, 0.1, 0.68, 0.4, 1.8, "quest-kyushu"),
    _named("LTX-beta (spherical)", "tokamak", 5.0e19, 0.3, 0.005, 0.3, 0.3,
           0.3e6, None, 0.15, 0.4, 0.26, 1.6, "ltx-pppl"),
    _named("Pegasus (spherical)", "tokamak", 3.0e19, 0.3, 0.005, 0.6, 0.15,
           0.5e6, None, 0.3, 0.45, 0.4, 1.8, "pegasus-wisconsin"),
    _named("DTT (design)", "tokamak", 1.0e20, 10.0, 0.4, 35.0, 6.0,
           45.0e6, None, 5.5, 2.19, 0.7, 1.7, "dtt-enea"),
    # --- Stellarators ---------------------------------------------------
    _named("Wendelstein 7-X", "stellarator", 1.0e20, 8.0, 0.3, 30.0, 3.0,
           10.0e6, None, None, 5.5, 0.53, 1.0, "w7x-ipp"),
    _named("LHD", "stellarator", 5.0e19, 8.0, 0.3, 30.0, 2.75, 15.0e6, None,
           None, 3.9, 0.6, 1.0, "lhd-nifs"),
    _named("W7-AS", "stellarator", 8.0e19, 3.0, 0.05, 0.6, 2.5, 2.0e6, None,
           None, 2.0, 0.13, 1.0, "w7as-ipp"),
    _named("HSX", "stellarator", 3.0e19, 1.0, 0.01, 0.35, 1.0, 0.1e6, None,
           None, 1.2, 0.15, 1.0, "hsx-wisconsin"),
    _named("TJ-II", "stellarator", 2.0e19, 1.0, 0.01, 1.0, 1.0, 1.0e6, None,
           None, 1.5, 0.2, 1.0, "tjii-ciemat"),
    _named("NCSX (design)", "stellarator", 8.0e19, 5.0, 0.1, 2.5, 1.7,
           6.0e6, None, 0.18, 1.4, 0.32, 1.6, "ncsx-pppl"),
    _named("CFQS", "stellarator", 3.0e19, 1.0, 0.01, 0.8, 1.0, 0.5e6, None,
           None, 1.0, 0.25, 1.0, "cfqs-nifs"),
    # --- Inertial confinement -------------------------------------------
    _named("NIF", "icf", 1.0e31, 10.0, 1.0e-10, 6.5e-14, 0.0, RESTING_P_AUX_W,
           5.0e8, None, None, None, None, "nif-llnl", duration=2.0e-10),
    _named("LMJ", "icf", 8.0e30, 9.0, 1.2e-10, 6.0e-14, 0.0, RESTING_P_AUX_W,
           2.0e8, None, None, None, None, "lmj-cea"),
    _named("OMEGA (direct drive)", "icf", 5.0e30, 5.0, 5.0e-11, 3.0e-14, 0.0,
           RESTING_P_AUX_W, 1.0e8, None, None, None, None, "omega-lle"),
    _named("Shenguang-III", "icf", 3.0e30, 4.0, 4.0e-11, 2.0e-14, 0.0,
           RESTING_P_AUX_W, 5.0e7, None, None, None, None, "sgiii-caep"),
    _named("GEKKO XII", "icf", 2.0e30, 3.0, 3.0e-11, 1.5e-14, 0.0,
           RESTING_P_AUX_W, 3.0e7, None, None, None, None, "gekko-osaka"),
    _named("HiPER (design)", "icf", 2.0e31, 12.0, 1.5e-10, 1.0e-13, 0.0,
           RESTING_P_AUX_W, 1.0e9, None, None, None, None, "hiper-eu"),
    _named("LIFE (design)", "icf", 1.5e31, 11.0, 1.2e-10, 8.0e-14, 0.0,
           RESTING_P_AUX_W, 8.0e8, None, None, None, None, "life-llnl"),
    # --- Field-reversed configurations ----------------------------------
    _named("TAE C-2W (Norman)", "frc", 3.0e19, 3.0, 0.005, 10.0, 0.3,
           15.0e6, None, None, None, None, None, "c2w-tae"),
    _named("Helion (Polaris-class design)", "frc", 1.0e22, 10.0, 0.001, 0.1,
           5.0, 5.0e6, 10.0, None, None, None, None, "helion-design"),
    _named("PFRC-2", "frc", 1.0e19, 0.5, 0.002, 0.01, 0.1, 0.1e6, None,
           None, None, None, None, "pfrc-pppl"),
    _named("LSX (historical)", "frc", 5.0e20, 1.0, 0.0005, 0.2, 1.0, 1.0e6,
           None, None, None, None, None, "lsx-uw"),
    # --- Mirrors ----------------------------------------------------------
    _named("GDT (Novosibirsk)", "mirror", 1.0e19, 1.0, 0.01, 10.0, 0.35,
           5.0e6, None, None, None, None, None, "gdt-binp"),
    _named("WHAM", "mirror", 5.0e18, 1.0, 0.005, 0.5, 2.0, 1.0e6, None,
           None, None, None, None, "wham-wisconsin"),
    _named("GAMMA 10 / PLUM", "mirror", 2.0e18, 0.5, 0.05, 5.0, 0.4, 2.0e6,
           None, None, None, None, None, "gamma10-tsukuba"),
    _named("MFTF-B (design)", "mirror", 5.0e19, 10.0, 0.5, 40.0, 2.0,
           50.0e6, 100.0, None, None, None, None, "mftfb-llnl"),
    _named("TMX", "mirror", 1.0e19, 0.3, 0.01, 3.0, 1.0, 2.0e6, None,
           None, None, None, None, "tmx-llnl"),
    # --- Z-pinches --------------------------------------------------------
    _named("Z Machine (fuel at stagnation)", "zpinch", 5.0e29, 3.0, 1.0e-8,
           1.0e-9, 0.0, RESTING_P_AUX_W, 1.0e8, None, None, None, None,
           "z-sandia"),
    _named("MAGPIE", "zpinch", 1.0e24, 0.3, 2.0e-7, 1.0e-6, 1.0,
           RESTING_P_AUX_W, None, None, None, None, None, "magpie-imperial"),
    _named("ZaP-HD (sheared-flow)", "zpinch", 1.0e23, 1.0, 5.0e-5, 1.0e-4,
           1.0, RESTING_P_AUX_W, None, None, None, None, None, "zap-uw"),
    # --- Spheromaks -------------------------------------------------------
    _named("SSPX", "spheromak", 5.0e19, 0.2, 0.001, 0.5, 0.5, 2.0e6, None,
           None, None, None, None, "sspx-llnl"),
    _named("TS-4", "spheromak", 1.0e20, 0.3, 0.0005, 0.3, 0.3, 1.0e6, None,
           None, None, None, None, "ts4-utokyo"),
    # --- Levitated dipoles --------------------------------------------------
    _named("LDX", "dipole", 5.0e17, 1.0, 0.05, 5.0, 0.3, 0.5e6, None,
           None, None, None, None, "ldx-mit"),
    _named("RT-1", "dipole", 1.0e18, 0.5, 0.02, 1.0, 0.2, 0.3e6, None,
           None, None, None, None, "rt1-utokyo"),
    _named("Levitated Dipole Experiment (design)", "dipole", 1.0e19, 5.0,
           0.5, 10.0, 1.0, 5.0e6, 50.0, None, None, None, None, "lde-openstar"),
    # --- Magnetised target ---------------------------------------------------
    _named("FRCHX / FRX-L", "mtf", 5.0e22, 0.5, 2.0e-5, 0.01, 5.0,
           1.0e6, None, None, None, None, None, "frchx-afrl"),
    _named("General Fusion MTF (PCS-class)", "mtf", 1.0e20, 0.5, 0.001, 1.0,
           1.0, 2.0e6, None, None, None, None, None, "gf-mtf"),
    _named("LINUS (concept)", "mtf", 1.0e24, 5.0, 1.0e-4, 0.01, 10.0,
           RESTING_P_AUX_W, 100.0, None, None, None, None, "linus-nrl"),
    # --- Reversed-field pinches ----------------------------------------------
    _named("MST", "rfp", 1.0e19, 0.4, 0.01, 8.0, 0.3, 1.0e6, None,
           0.5, 1.5, 0.52, 1.2, "mst-wisconsin"),
    _named("RFX-mod", "rfp", 1.0e19, 0.5, 0.005, 11.0, 0.5, 1.0e6, None,
           2.0, 2.0, 0.46, 1.2, "rfx-consorzio"),
    _named("EXTRAP T2R", "rfp", 1.0e19, 0.5, 0.005, 0.8, 0.5, 1.0e6, None,
           0.6, 1.24, 0.18, 1.2, "t2r-kth"),
]

# ---------------------------------------------------------------------------
# Variant generation — documented additions (research notes §4).
# Seed 528: the field clock. Deterministic. Ranges are the documented
# operating ranges of each class (research notes §3).
# ---------------------------------------------------------------------------

SEED = 528

# class: (count, generator key)
VARIANT_COUNTS = {
    "tokamak": 190, "stellarator": 45, "icf": 55, "frc": 28, "mirror": 26,
    "zpinch": 22, "spheromak": 16, "dipole": 13, "mtf": 18, "rfp": 15,
}


def _logu(rng, lo, hi):
    return math.exp(rng.uniform(math.log(lo), math.log(hi)))


def _pfus_w(n, t, v):
    return fusion_power_w(n, t, v)


def _aux_for_q(rng, pfus_w, q_lo, q_hi, floor_w, cap_w):
    """Choose auxiliary heating so the design Q lands in [q_lo, q_hi].
    Floored at the waveform resting minimum of the class — never zero."""
    q = _logu(rng, q_lo, q_hi)
    return min(max(pfus_w / q, floor_w), cap_w)


def _ipb98_tau_s(ip, b, n_m3, p_heat_w, r, a, kappa, mass=2.5):
    """IPB98(y,2): tau = 0.0562 Ip^.93 B^.15 n19^.41 P^-.69 R^1.97
    eps^.58 kappa^.78 M^.19 (Ip MA, n in 1e19 m^-3, P in MW)."""
    p_mw = max(p_heat_w / 1.0e6, 1.0e-6)
    return (0.0562 * ip**0.93 * b**0.15 * (n_m3 / 1.0e19) ** 0.41
            * p_mw**-0.69 * r**1.97 * (a / r) ** 0.58 * kappa**0.78
            * mass**0.19)


def _gen_tokamak(rng):
    r = _logu(rng, 0.4, 9.5)
    a = r * rng.uniform(0.25, 0.36)
    kappa = rng.uniform(1.4, 2.0)
    b = _logu(rng, 0.2, 13.0)
    ip = _logu(rng, 0.1, 20.0)
    vol = 2.0 * math.pi**2 * r * a**2 * kappa
    n_gw = ip / (math.pi * a**2)          # in 1e20 m^-3
    n = rng.uniform(0.2, 1.05) * n_gw * 1.0e20
    n = min(n, 2.0e21)
    t = _logu(rng, 1.0, 25.0)
    pfus = _pfus_w(n, t, vol)
    p_aux = _aux_for_q(rng, pfus, 0.05, 12.0, 1.0e5, 2.0e8)
    tau98 = _ipb98_tau_s(ip, b, n, p_aux + pfus * 3.5 / 17.6, r, a, kappa)
    tau = rng.uniform(0.5, 1.3) * tau98
    return {"device_class": "tokamak", "n_m3": n, "t_kev": t, "tau_e_s": tau,
            "volume_m3": vol, "b_tesla": b, "p_aux_w": p_aux,
            "duration_s": 5.0 * tau, "ip_ma": ip, "r_m": r, "a_m": a,
            "kappa": kappa}


def _gen_magnetic(rng, cls, n_rng, t_rng, tau_rng, v_rng, b_rng, q_rng,
                  p_floor, p_cap):
    n = _logu(rng, *n_rng)
    t = _logu(rng, *t_rng)
    tau = _logu(rng, *tau_rng)
    vol = _logu(rng, *v_rng)
    b = _logu(rng, *b_rng) if b_rng else 0.0
    pfus = _pfus_w(n, t, vol)
    p_aux = _aux_for_q(rng, pfus, *q_rng, p_floor, p_cap)
    return {"device_class": cls, "n_m3": n, "t_kev": t, "tau_e_s": tau,
            "volume_m3": vol, "b_tesla": b, "p_aux_w": p_aux,
            "duration_s": _dur(cls, tau), "ip_ma": None, "r_m": None,
            "a_m": None, "kappa": None}


def _gen_icf(rng):
    n = _logu(rng, 1.0e30, 3.0e31)
    t = _logu(rng, 3.0, 15.0)
    tau = _logu(rng, 2.0e-11, 3.0e-10)
    vol = _logu(rng, 1.0e-14, 2.0e-13)
    return {"device_class": "icf", "n_m3": n, "t_kev": t, "tau_e_s": tau,
            "volume_m3": vol, "b_tesla": 0.0, "p_aux_w": RESTING_P_AUX_W,
            "duration_s": 2.0 * tau, "ip_ma": None, "r_m": None,
            "a_m": None, "kappa": None}


def _gen_zpinch(rng):
    n = _logu(rng, 1.0e23, 1.0e30)
    t = _logu(rng, 0.2, 6.0)
    tau = _logu(rng, 1.0e-8, 1.0e-4)
    vol = _logu(rng, 1.0e-9, 1.0e-3)
    b = _logu(rng, 0.5, 10.0)
    return {"device_class": "zpinch", "n_m3": n, "t_kev": t, "tau_e_s": tau,
            "volume_m3": vol, "b_tesla": b, "p_aux_w": RESTING_P_AUX_W,
            "duration_s": 10.0 * tau, "ip_ma": None, "r_m": None,
            "a_m": None, "kappa": None}


_GENERATORS = {
    "tokamak": _gen_tokamak,
    "stellarator": lambda rng: _gen_magnetic(
        rng, "stellarator", (1e19, 3e20), (0.5, 12.0), (0.005, 0.6),
        (0.3, 35.0), (0.9, 3.5), (0.001, 2.0), 1.0e4, 3.0e7),
    "icf": _gen_icf,
    "frc": lambda rng: _gen_magnetic(
        rng, "frc", (1e19, 1e21), (0.3, 12.0), (2e-4, 2e-2),
        (0.01, 15.0), (0.1, 6.0), (0.001, 3.0), 1.0e4, 5.0e7),
    "mirror": lambda rng: _gen_magnetic(
        rng, "mirror", (1e18, 1e20), (0.2, 12.0), (1e-3, 0.6),
        (0.3, 45.0), (0.3, 3.0), (0.001, 2.0), 1.0e4, 5.0e7),
    "zpinch": _gen_zpinch,
    "spheromak": lambda rng: _gen_magnetic(
        rng, "spheromak", (1e19, 3e20), (0.05, 1.5), (2e-4, 5e-3),
        (0.2, 2.0), (0.2, 1.0), (0.001, 1.0), 1.0e4, 1.0e7),
    "dipole": lambda rng: _gen_magnetic(
        rng, "dipole", (1e17, 1e20), (0.3, 8.0), (0.01, 1.0),
        (0.8, 12.0), (0.15, 1.2), (0.001, 2.0), 1.0e4, 2.0e7),
    "mtf": lambda rng: _gen_magnetic(
        rng, "mtf", (1e20, 1e24), (0.3, 8.0), (1e-5, 2e-3),
        (0.005, 2.0), (1.0, 12.0), (0.001, 3.0), 1.0e4, 5.0e7),
    "rfp": lambda rng: _gen_magnetic(
        rng, "rfp", (5e18, 5e19), (0.2, 1.0), (0.002, 0.02),
        (0.5, 12.0), (0.2, 0.6), (0.001, 1.0), 1.0e4, 1.0e7),
}


def generate_variants():
    rng = random.Random(SEED)
    out = []
    for cls, count in VARIANT_COUNTS.items():
        gen = _GENERATORS[cls]
        for k in range(1, count + 1):
            row = gen(rng)
            row["name"] = f"{cls} variant {k:03d} (seed {SEED} sweep)"
            row["source"] = "variant-sweep"
            row["design_p_fus_mw"] = None
            out.append(row)
    return out


# ---------------------------------------------------------------------------
# Standards — the yardsticks (research notes §1). Computed at the design
# point, i.e. the shield-off baseline state of the case.
# ---------------------------------------------------------------------------

TRIANGULARITY = 0.4   # documented assumption for the q95 shape factor


def standards(row):
    n, t, tau = row["n_m3"], row["t_kev"], row["tau_e_s"]
    vol, b, p_aux = row["volume_m3"], row["b_tesla"], row["p_aux_w"]
    pfus_w = _pfus_w(n, t, vol)
    triple = n * t * tau
    lawson_ratio = triple / LAWSON_TRIPLE
    out = {
        "triple_product": triple,
        "lawson_ratio": lawson_ratio,
        "lawson_met": lawson_ratio >= 1.0,
        "c0": 0.5 + 0.5 * lawson_ratio / (1.0 + lawson_ratio),
        "f_pe_hz": plasma_frequency_hz(n),
        "pfus_computed_mw": pfus_w / 1.0e6,
        # Design Q applies where auxiliary heating is a real input;
        # ICF / Z-pinch burns are pre-loaded, so Q is not applicable.
        "q_design": (pfus_w / p_aux) if row["device_class"] not in
                    ("icf", "zpinch") else None,
        "greenwald_fraction": None, "beta_pct": None, "beta_n": None,
        "troyon_ok": None, "q95": None, "kink_ok": None,
        "ipb98_h": None,
    }
    if b > 0.0:
        pressure = 2.0 * n * t * KEV_J          # electrons + ions, Pa
        out["beta_pct"] = 2.0 * MU0 * pressure / b**2 * 100.0
    if row["device_class"] == "tokamak" and row["ip_ma"]:
        ip, a, r, kappa = row["ip_ma"], row["a_m"], row["r_m"], row["kappa"]
        n_gw = ip / (math.pi * a**2)            # 1e20 m^-3
        out["greenwald_fraction"] = (n / 1.0e20) / n_gw
        out["beta_n"] = out["beta_pct"] * a * b / ip
        out["troyon_ok"] = out["beta_n"] <= 2.8
        f_shape = (1.0 + kappa**2 * (1.0 + 2.0 * TRIANGULARITY**2
                                     - 1.2 * TRIANGULARITY**3)) / 2.0
        out["q95"] = 5.0 * a**2 * b * f_shape / (r * ip)
        out["kink_ok"] = out["q95"] >= 2.0
        tau98 = _ipb98_tau_s(ip, b, n, p_aux + pfus_w * 3.5 / 17.6,
                             r, a, kappa)
        out["ipb98_h"] = tau / tau98
    checks = [out["lawson_met"]]
    if out["q_design"] is not None:
        checks.append(out["q_design"] >= 1.0)
    if out["greenwald_fraction"] is not None:
        checks.append(out["greenwald_fraction"] <= 1.0)
    if out["troyon_ok"] is not None:
        checks.append(out["troyon_ok"])
    if out["kink_ok"] is not None:
        checks.append(out["kink_ok"])
    out["standards_applicable"] = len(checks)
    out["standards_met"] = sum(1 for c in checks if c)
    return out


FIELDNAMES = [
    "case_id", "case_kind", "name", "device_class", "source",
    "n_m3", "t_kev", "tau_e_s", "volume_m3", "b_tesla", "p_aux_w",
    "duration_s", "design_p_fus_mw", "design_p_fus_source",
    "ip_ma", "r_m", "a_m", "kappa", "c0", "f_pe_hz",
    "triple_product", "lawson_ratio", "lawson_met", "q_design",
    "greenwald_fraction", "beta_pct", "beta_n", "troyon_ok", "q95",
    "kink_ok", "ipb98_h", "standards_applicable", "standards_met",
]


def build_catalogue():
    rows = []
    for i, raw in enumerate(NAMED, start=1):
        row = dict(raw)
        row["case_id"] = f"N{i:03d}"
        row["case_kind"] = "named"
        rows.append(row)
    for j, raw in enumerate(generate_variants(), start=1):
        row = dict(raw)
        row["case_id"] = f"V{j:03d}"
        row["case_kind"] = "variant"
        rows.append(row)
    for row in rows:
        st = standards(row)
        row.update(st)
        if row["design_p_fus_mw"] is None:
            row["design_p_fus_mw"] = st["pfus_computed_mw"]
            row["design_p_fus_source"] = "computed (project formula)"
        else:
            row["design_p_fus_source"] = "published design value"
    return rows


def _fmt(v):
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, float):
        return f"{v:.6g}"
    return v


def main():
    rows = build_catalogue()
    out_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "data",
        "cases-500.csv")
    with open(out_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: _fmt(row.get(k)) for k in FIELDNAMES})
    named = sum(1 for r in rows if r["case_kind"] == "named")
    print(f"{len(rows)} cases: {named} named, {len(rows) - named} variants")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
