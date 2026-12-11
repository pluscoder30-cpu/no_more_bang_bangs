"""The corporate baselines — fusion systems as industry builds them.

Category 1 (design numbers): published parameters, sourced in
research/fusion-baselines.md. These are the test targets. Each baseline
also carries its frequencies (the plasma represented as frequencies,
per the conversion) and its assigned operating coherence C0, assigned
by the stated rule in research/conversion-to-field-physics.md:

    r  = (n T tau_E) / 3e21        triple product over Lawson
    C0 = 1/2 + 1/2 * r / (1 + r)
"""

import math
from dataclasses import dataclass

import numpy as np

EV_J = 1.602176634e-19          # one electronvolt, joules (exact, SI)
KEV_J = 1.0e3 * EV_J
E_DT_J = 17.6e6 * EV_J          # energy per D-T reaction, joules
ALPHA_FRACTION = 3.5 / 17.6     # alpha share of fusion power (self-heating)
LAWSON_TRIPLE = 3.0e21          # m^-3 keV s, D-T ignition triple product

# D-T reactivity <sigma v>, representative Bosch-Hale values (m^3/s).
_REACT_T = np.array([1, 2, 3, 5, 8, 10, 15, 20, 30, 50, 100], dtype=float)
_REACT_SV = np.array(
    [3.0e-25, 2.0e-24, 6.0e-24, 1.3e-23, 7.0e-23, 1.1e-22,
     2.6e-22, 4.2e-22, 6.3e-22, 8.5e-22, 8.4e-22]
)


def reactivity_dt(t_kev):
    """D-T <sigma v> at temperature t_kev (keV), log-log interpolation.
    Temperature is always strictly positive in this project (no zero),
    so the logarithm is always defined."""
    t = float(np.clip(t_kev, _REACT_T[0], _REACT_T[-1]))
    return float(np.exp(np.interp(np.log(t), np.log(_REACT_T), np.log(_REACT_SV))))


def plasma_frequency_hz(n_m3):
    """Electron plasma frequency: f_pe = 8980 * sqrt(n[cm^-3]) Hz."""
    return 8980.0 * math.sqrt(n_m3 / 1.0e6)


def electron_cyclotron_hz(b_tesla):
    """Electron cyclotron frequency: ~28 GHz per tesla."""
    return 28.0e9 * b_tesla


def ion_cyclotron_hz(b_tesla):
    """Deuteron cyclotron frequency: ~7.6 MHz per tesla."""
    return 7.6e6 * b_tesla


@dataclass(frozen=True)
class Baseline:
    name: str
    kind: str                    # "tokamak" or "icf"
    n_m3: float                  # ion density, m^-3
    t_kev: float                 # design temperature, keV
    tau_e: float                 # energy confinement time, s
    volume_m3: float             # plasma volume, m^3
    b_tesla: float               # toroidal field, T (ICF: no applied field)
    p_aux_w: float               # auxiliary heating, W (ICF burn: pre-loaded, resting minimum)
    duration_s: float            # the incoming case's burn window, s
    power_degradation: bool      # IPB98 tau ~ P^-0.69 (tokamaks)
    inertial: bool               # ICF: tau ~ r/c_s, c_s ~ sqrt(T) (research)
    design_p_fus_mw: float       # published design fusion power, MW

    @property
    def triple_product(self):
        return self.n_m3 * self.t_kev * self.tau_e

    @property
    def lawson_ratio(self):
        return self.triple_product / LAWSON_TRIPLE

    @property
    def c0(self):
        """Assigned operating coherence, by the stated rule."""
        r = self.lawson_ratio
        return 0.5 + 0.5 * r / (1.0 + r)

    @property
    def f_plasma_hz(self):
        """The plasma's dominant radiation frequency (its plasma frequency)."""
        return plasma_frequency_hz(self.n_m3)

    @property
    def w0_j(self):
        """Stored thermal energy at the design point: W = 3 n kT V."""
        return 3.0 * self.n_m3 * self.t_kev * KEV_J * self.volume_m3


def fusion_power_w(n_m3, t_kev, volume_m3):
    """P_fus = n_D n_T <sigma v> E_DT V, with n_D = n_T = n/2."""
    return (n_m3 / 2.0) ** 2 * reactivity_dt(t_kev) * E_DT_J * volume_m3


def bremsstrahlung_w(n_m3, t_kev, volume_m3):
    """Bremsstrahlung loss: P = 5.35e-37 n^2 sqrt(T_keV) V, watts."""
    return 5.35e-37 * n_m3**2 * math.sqrt(t_kev) * volume_m3


BASELINES = {
    "iter": Baseline(
        name="ITER-class tokamak",
        kind="tokamak",
        n_m3=1.0e20,
        t_kev=15.0,
        tau_e=3.0,
        volume_m3=490.0,
        b_tesla=5.3,
        p_aux_w=50.0e6,
        duration_s=10.0,
        power_degradation=True,
        inertial=False,
        design_p_fus_mw=500.0,
    ),
    "sparc": Baseline(
        name="SPARC-class compact high-field tokamak",
        kind="tokamak",
        n_m3=3.1e20,
        t_kev=9.0,
        tau_e=0.8,
        volume_m3=12.0,
        b_tesla=12.2,
        p_aux_w=25.0e6,
        duration_s=5.0,
        power_degradation=True,
        inertial=False,
        design_p_fus_mw=140.0,
    ),
    "nif": Baseline(
        name="NIF-class inertial confinement shot (hot spot)",
        kind="icf",
        n_m3=1.0e31,
        t_kev=10.0,
        tau_e=1.0e-10,
        volume_m3=6.5e-14,
        b_tesla=0.0,
        # No auxiliary heating during the burn; the energy is pre-loaded
        # in W0. The value here is the resting minimum of the heating
        # waveform, not zero — zero does not exist.
        p_aux_w=1.0e3,
        duration_s=2.0e-10,
        power_degradation=False,
        inertial=True,
        design_p_fus_mw=5.0e8,   # ~5e14 W hot-spot power over the burn window
    ),
}
