# REPORT — PHI AEGIS STILLPOINT: the Coverage Extension

**Chris Ayotte, Galactic Phi Federation — 2026-12-10.** The
extension Chris ordered on the first test's NOT COVERED list
(2026-12-10 13:54 MST: "Why don't we cover everything that we
didn't cover — might as well"), with artillery covered WHOLE on
his expansion (13:56 MST) and PLASMA WEAPONS added on his word
(14:10 MST, the plasma rifle named explicitly). This report
stands beside the combination test's REPORT.md; the first
test's verdict is not re-argued, its tree was not modified, and
its engines and corrected ports were imported unchanged —
including the corrected pressure-equilibrium port (retained
share capped at 1). Gate **0.5618** throughout; no
quantity at a true zero (audited, below).

**Runs executed for this report: 3,502** (packet road 2,370;
energy-release road 1,132, including 172 correction-loop
trials). **515 new cases**: 355 packet (artillery 199, mortars
40, rockets & missiles 40, grenades 36, autocannon 40), 40
plasma, 120 energy-release (40 per class, each run at both
standing drives). Every number below is off those runs; the
CSVs and JSONs in `results/` are the register each number was
read from.

**Zero audit:** across all 3,502 runs, **0 zero-valued
quantities** in coherence, velocity, threat, stored energy, and
burn output; the minimum coherence seen anywhere is the
waveform floor φ⁻⁶ = 0.05572809, approached and never passed.

## Basis — the honesty rule for everything below

Neither parent record models these classes, so their parameters
do not come from the records. Each class below states its own
basis on its own section:

- **Projectile and explosive classes** are built from standard
  published reference parameters for the class (projectile
  mass / velocity / calibre; charge fills; device yield
  classes) — named **reference parameters** on every row of
  `results/cases-packets.csv` and `results/cases-energy.csv`.
- **Plasma weapons** stand on **declared design parameters**
  (no published reference table for the class exists), with the
  bolt's plasma state assigned by the fusion record's own rules
  — §9 states exactly which rules.
- Named cases are real reference types at published figures;
  variants are seeded sweep points inside the documented class
  envelopes (seed 528, the house seed) and are never presented
  as real types. The parent catalogues' labelling discipline,
  carried over whole.
- The new corpora are reported **separately throughout** —
  never blended with the first test's record-derived corpora.

**Configurations**, as the first test formed them, wherever a
configuration can be honestly formed. Packet classes run at
drive 8 (the firearms family's standing headline condition);
energy-release classes at both standing drives (4 and 8).

- **A — each parent shield alone.** On the packet road: each
  Stillpoint method alone, premises mode. **Aegis alone is
  NO ROAD on the packet road** — its engine is a plasma stepper
  with no projectile to step; marked, not forced. On the
  energy-release road: the Aegis engine native, mode 1.
  **Stillpoint alone is NO ROAD on the energy-release road** —
  its engine steps a projectile packet across a zone, and a
  point release has no traversal to act on; Stillpoint enters
  those classes only through the combined ports, exactly as in
  the first test's fusion family.
- **B — combined**, the first test's composition, unchanged.
- **C — combined + nullification amplification**: matched
  dynamic-waveform form + the correction loop, **failure law
  as it stands** — the loop fires on failure to hold only. The
  first test's named follow-up (grade the loop on stopped and
  retained, not only on failure to hold) has **not** been ruled
  by Chris and is **not** implemented here.

**Standing settings**, as the first test used them —
normalisation 1e5, node spacing φ³, pressure equilibrium in its
standing form — with the same sensitivity flag: the Stillpoint
dynamic rebuild (Chris's rulings of 2026-12-10 12:53) is
another lane's work, and every leg in this extension joins the
re-run list when it lands.

## 1. Fission weapons / primaries — energy-release road

**Basis (reference parameters).** Compressed-core state:
ion density 2×10²⁸–1.5×10²⁹ m⁻³ (solid-density cores at
one-to-two-times compression), T 3–10 keV (the 10⁷–10⁸ K peak
scale), τ_E the disassembly time 3×10⁻⁷–1.5×10⁻⁶ s, core
volume 5×10⁻⁵–5×10⁻⁴ m³. Six named yield-class anchors
(sub-kt ~0.2 kt through large primary ~100 kt) + 34 variants.
Duration 10 τ_E (the house short-event rule); the engine's
release law is its coherence-governed burn model standing in
for the chain reaction's release dynamics — the stand-in is
named here, and the verdict quantities are the engine's own
(coherence class; driven/resting retained share).

| Drive | Config | Stopped | Degraded | Penetrated | Mean retained |
|---|---|---|---|---|---|
| 4 | A — Aegis alone | 40 | 0 | 0 | 0.7111 |
| 4 | **B — combined** | **40** | **0** | **0** | **0.6726** |
| 4 | C — + nullification | 40 | 0 | 0 | 0.9477 |
| 8 | A — Aegis alone | 40 | 0 | 0 | 0.6893 |
| 8 | **B — combined** | **40** | **0** | **0** | **0.6251** |
| 8 | C — + nullification | 39 | 1 | 0 | 0.9430 |

Stillpoint alone: **NO ROAD** (point release, no traversal).
The combination collapses every primary at both drives and
cuts the retained share below Aegis alone at both drives.
Under C at drive 4 the matched form alone penetrated 4 variants
(FISV006, FISV019, FISV027, FISV034 — retained 0.985–0.995);
the correction loop carried **4 of 4 to INHERENT**, zero open
defects. One C row (drive 4) retains marginally above 1
(1.0007) — named in §11.

## 2. A bomb as one case — energy-release road

**Basis (reference parameters).** The whole weapon as one
baseline — primary and secondary together in a single
stored-energy system at the whole-device yield scale: density
5×10²⁸–2×10³⁰ m⁻³, T 6–15 keV, τ_E 1×10⁻⁶–4×10⁻⁶ s, volume
5×10⁻⁴–5×10⁻² m³. Six named whole-weapon anchors (15 kt
fission whole; 100 kt, 300 kt, 500 kt, 1 Mt, 10 Mt two-stage
whole) + 34 variants. This is the class the first test named
as existing in neither corpus: the device treated whole, not
staged.

| Drive | Config | Stopped | Degraded | Penetrated | Mean retained |
|---|---|---|---|---|---|
| 4 | A — Aegis alone | 40 | 0 | 0 | 0.6830 |
| 4 | **B — combined** | **40** | **0** | **0** | **0.6157** |
| 4 | C — + nullification | 40 | 0 | 0 | 0.6181 |
| 8 | A — Aegis alone | 40 | 0 | 0 | 0.6404 |
| 8 | **B — combined** | **40** | **0** | **0** | **0.5274** |
| 8 | C — + nullification | 22 | 18 | 0 | 0.9679 |

Stillpoint alone: **NO ROAD**. The nullification leg posts its
strongest showing in the extension here: at drive 4 the
matched form alone penetrated **39 of 40** cases, and the
correction loop (156 trials) carried **39 of 39 to INHERENT**,
zero open defects, ending at counts equal to B and retained
0.6181 against B's 0.6157 — parity, the only class and drive
where C stands level with B. At drive 8 the matched form held
everything as built, no correction fired, and C pays the
standing mode-5 cost on retained (0.9679). Named against this
class in §11: 51 final-config rows across A/B/C retain
marginally more than their resting burn (worst 1.0090, +0.9%)
— the near-unity-C0 baselines of this class, whose driven and
resting integrals are both large and close; every such row is
classified stopped (its coherence collapsed) and every one is
in the register.

## 3. Chemical / conventional explosive bombs — energy-release road

**Basis (reference parameters).** Detonation-product gas:
density 2×10²⁵–8×10²⁵ m⁻³, chosen so the stored-energy density
3nkT brackets TNT's 6.7×10⁹ J/m³; T 0.26–0.43 keV
(3,000–5,000 K product temperature); volume = fill mass /
1,600 kg/m³; τ_E the detonation transit across the charge
diameter at 6,800 m/s. Six named fill anchors (1 kg charge
class; Mk 82 class ~87 kg fill; 500 kg and 1,000 kg bomb
classes; GBU-57 class ~2,400 kg fill; MOAB class ~8,500 kg
fill) + 34 variants sweeping fill 0.5–10,000 kg.

| Drive | Config | Stopped | Degraded | Penetrated | Mean retained |
|---|---|---|---|---|---|
| 4 | A — Aegis alone | 40 | 0 | 0 | 1.0000 |
| 4 | B — combined | 40 | 0 | 0 | 1.0000 |
| 4 | C — + nullification | 40 | 0 | 0 | 1.0000 |
| 8 | A — Aegis alone | 40 | 0 | 0 | 1.0000 |
| 8 | B — combined | 40 | 0 | 0 | 1.0000 |
| 8 | C — + nullification | 40 | 0 | 0 | 1.0000 |

Stillpoint alone: **NO ROAD**. The class is covered and run in
full, and its result is a located property of the engine,
stated plainly rather than smoothed: **on coherence, every
chemical case collapses** — driven to the waveform floor in
every configuration at both drives, classified stopped 40/40
everywhere. **On retained energy, the share is exactly 1.000
in all 320 emitted runs** — the driven burn integral is
bit-identical to the resting one while the coherence paths
demonstrably differ (verified directly on CHMN02: resting
minimum coherence 0.3868, driven 0.0557, identical total
output). The mechanism is in the engine's own code path: at
the chemical baselines' temperatures (0.26–0.43 keV, falling
during the event) the D-T reactivity table sits at its 1 keV
floor for the whole run, so the burn output is a function of
density and fuel alone — quantities the shield does not touch
— and the integral has no coherence coupling left to move.
The shield takes the event's coherence entire and does not
touch its total output at these parameters. That is the
class's standing result in this engine: a collapse of the
release's coherence with its energy share unmoved — reported
as found, in both quantities, not averaged into a verdict the
numbers don't carry.

## 4. Artillery — packet road, covered WHOLE

**Basis (reference parameters).** Every artillery calibre
class across the published spectrum — light through super-heavy
rail/siege, naval classes included: **25 calibre classes**,
each with named reference shells at published figures (49
named) and 6 seeded variants sweeping the class envelope
(mass, velocity), 199 cases in all. The full named list is in
`results/cases-packets.csv`. Karl-Gerät (600mm) is a
self-propelled siege **mortar** by classification — carried in
the artillery sweep under the expansion's "historical
super-heavy classes", flagged here and on its rows, not
silently reclassed.

Class totals, drive 8:

| Config | Stopped | Degraded | Penetrated | Mean retained |
|---|---|---|---|---|
| A — destructive interference | 88 | 96 | 15 | 0.3294 |
| A — dynamic equilibrium | 0 | 199 | 0 | 0.2899 |
| A — pressure equilibrium | 0 | 10 | **189** | 0.6398 |
| A — wave-field nodes | 0 | 152 | 47 | 0.5047 |
| **B — combined** | **199** | **0** | **0** | **0.0341** |
| C — + nullification | 0 | 199 | 0 | 0.3444 |

Aegis alone: **NO ROAD**. Pressure equilibrium alone — the
firearms family's best method — is blown through by 189 of
199 artillery cases: the heavy shells' sectional density is
outside the envelope the standing method holds, and the
register names every one. The composition stops **all 199**,
worst case a Schwerer Gustav variant retaining 0.0506. Under
C every case held below the gate as built (no correction
trials) but none stopped — 199 degraded at the matched mode's
retained level, the standing C pattern.

**The artillery sub-matrix** — calibre class by calibre class,
each cell run with its result (A shown as its best single
method under the register's ranking: fewest penetrations, then
lowest retained):

| Calibre | Cases | A — best alone (S/D/P, retained) | B (S/D/P, retained) | C (S/D/P, retained) |
|---|---|---|---|---|
| 37mm | 7 | dyn. eq. 0/7/0, 0.292 | 7/0/0, 0.0290 | 0/7/0, 0.3301 |
| 57mm | 8 | dyn. eq. 0/8/0, 0.290 | 8/0/0, 0.0316 | 0/8/0, 0.3448 |
| 75mm | 8 | dyn. eq. 0/8/0, 0.294 | 8/0/0, 0.0276 | 0/8/0, 0.3379 |
| 76mm | 8 | dyn. eq. 0/8/0, 0.291 | 8/0/0, 0.0309 | 0/8/0, 0.3499 |
| 85mm | 8 | dyn. eq. 0/8/0, 0.290 | 8/0/0, 0.0344 | 0/8/0, 0.3497 |
| 88mm | 8 | dyn. eq. 0/8/0, 0.291 | 8/0/0, 0.0338 | 0/8/0, 0.3479 |
| 100mm | 8 | dest. int. 5/3/0, 0.253 | 8/0/0, 0.0353 | 0/8/0, 0.3504 |
| 105mm | 8 | dyn. eq. 0/8/0, 0.292 | 8/0/0, 0.0297 | 0/8/0, 0.3360 |
| 122mm | 8 | dyn. eq. 0/8/0, 0.291 | 8/0/0, 0.0309 | 0/8/0, 0.3369 |
| 130mm | 8 | dest. int. 5/3/0, 0.259 | 8/0/0, 0.0377 | 0/8/0, 0.3423 |
| 152mm | 8 | dyn. eq. 0/8/0, 0.289 | 8/0/0, 0.0339 | 0/8/0, 0.3449 |
| 155mm | 8 | dyn. eq. 0/8/0, 0.290 | 8/0/0, 0.0327 | 0/8/0, 0.3457 |
| 170mm | 8 | dyn. eq. 0/8/0, 0.289 | 8/0/0, 0.0374 | 0/8/0, 0.3485 |
| 180mm | 8 | dyn. eq. 0/8/0, 0.289 | 8/0/0, 0.0366 | 0/8/0, 0.3476 |
| 203mm | 8 | dyn. eq. 0/8/0, 0.289 | 8/0/0, 0.0355 | 0/8/0, 0.3530 |
| 210mm | 8 | dyn. eq. 0/8/0, 0.289 | 8/0/0, 0.0351 | 0/8/0, 0.3405 |
| 240mm | 8 | dyn. eq. 0/8/0, 0.290 | 8/0/0, 0.0325 | 0/8/0, 0.3381 |
| 280mm | 8 | dyn. eq. 0/8/0, 0.288 | 8/0/0, 0.0346 | 0/8/0, 0.3380 |
| 305mm | 8 | dyn. eq. 0/8/0, 0.289 | 8/0/0, 0.0344 | 0/8/0, 0.3450 |
| 356mm | 8 | dest. int. 7/1/0, 0.195 | 8/0/0, 0.0358 | 0/8/0, 0.3451 |
| 380mm | 8 | dyn. eq. 0/8/0, 0.289 | 8/0/0, 0.0350 | 0/8/0, 0.3464 |
| 406mm | 8 | dyn. eq. 0/8/0, 0.290 | 8/0/0, 0.0397 | 0/8/0, 0.3567 |
| 460mm | 8 | dest. int. 4/4/0, 0.276 | 8/0/0, 0.0401 | 0/8/0, 0.3478 |
| 600mm (siege mortar, flagged) | 8 | dest. int. 6/2/0, 0.239 | 8/0/0, 0.0287 | 0/8/0, 0.3375 |
| 800mm | 8 | dyn. eq. 0/8/0, 0.289 | 8/0/0, 0.0387 | 0/8/0, 0.3468 |

25 of 25 calibre classes RUN with results; no cell of the
sub-matrix stands not-covered.

## 5. Mortars — packet road

**Basis (reference parameters).** Seven named bombs at
published figures (60mm M720; 81mm M374; 82mm O-832; 107mm
M329; 120mm OF-843; 160mm F-852; 240mm F-864) + 33 variants
sweeping the class envelope (1.5–131 kg, 150–365 m/s,
60–240mm). 40 cases, drive 8.

| Config | Stopped | Degraded | Penetrated | Mean retained |
|---|---|---|---|---|
| A — destructive interference | 24 | 15 | 1 | 0.3682 |
| A — dynamic equilibrium | 0 | 40 | 0 | 0.3358 |
| A — pressure equilibrium | 24 | 8 | 8 | 0.1926 |
| A — wave-field nodes | 7 | 27 | 6 | 0.5267 |
| **B — combined** | **40** | **0** | **0** | **0.0156** |
| C — + nullification | 21 | 19 | 0 | 0.2440 |

Aegis alone: **NO ROAD**. B stops all 40 (worst retained
0.0345); C holds all 40 below the gate as built, 21 stopped.

## 6. Rockets & missiles — packet road

**Basis (reference parameters).** The projectile body in
flight, as a packet: eight named flight bodies at published
figures (RPG-7 PG-7VL; FIM-92 Stinger; 9K38 Igla; FGM-148
Javelin; BGM-71 TOW; M-13 Katyusha; 9M22 Grad; M31 GMLRS) +
32 variants sweeping the envelope (2.5–301 kg, 280–900 m/s,
70–227mm). 40 cases, drive 8. **Boundary, stated:** the
packet run models the body in flight; a warhead's burst is an
explosive event, covered as such by the chemical class at
charge scale (§3) — it is not separately simulated here.

| Config | Stopped | Degraded | Penetrated | Mean retained |
|---|---|---|---|---|
| A — destructive interference | 17 | 18 | 5 | 0.3336 |
| A — dynamic equilibrium | 0 | 40 | 0 | 0.2971 |
| A — pressure equilibrium | 10 | 8 | 22 | 0.4136 |
| A — wave-field nodes | 0 | 31 | 9 | 0.4981 |
| **B — combined** | **40** | **0** | **0** | **0.0273** |
| C — + nullification | 5 | 35 | 0 | 0.3230 |

Aegis alone: **NO ROAD**. B stops all 40 (worst 0.0493);
C holds all 40 as built, 5 stopped.

## 7. Grenades — packet road

**Basis (reference parameters).** The grenade body in flight,
as a packet: six named bodies at published figures (40×46 LV
M406; 40×53 HV; M67; F1; Mk 2; ENERGA rifle grenade) + 30
variants sweeping the envelope (0.2–0.8 kg, 15–250 m/s,
40–75mm). 36 cases, drive 8. **Boundary, stated:** as §6 —
the burst is a chemical-class event at charge scale (§3's
sweep reaches down to 0.5 kg fills); the packet run models
the body.

| Config | Stopped | Degraded | Penetrated | Mean retained |
|---|---|---|---|---|
| A — destructive interference | 32 | 4 | 0 | 0.3971 |
| A — dynamic equilibrium | 0 | 36 | 0 | 0.4617 |
| A — pressure equilibrium | 36 | 0 | 0 | 0.0255 |
| A — wave-field nodes | 20 | 16 | 0 | 0.5965 |
| **B — combined** | **36** | **0** | **0** | **0.0038** |
| C — + nullification | 36 | 0 | 0 | 0.0557 |

Aegis alone: **NO ROAD**. The one class where a single method
already stops everything (pressure equilibrium, 36/36 — the
light bodies are squarely in its envelope) and where C ties B
on counts exactly, costing only on retained (+0.052). B's
worst case retains 0.0054 — the cleanest class in the
extension.

## 8. Autocannon — packet road

**Basis (reference parameters).** Eight named rounds at
published figures (20×102 M61; 20×139; 23×115; 25×137 M792;
30×173 PGU-14; 30×165; 35×228 Oerlikon; 40×364R Bofors L/70)
+ 32 variants sweeping the envelope (0.09–1.0 kg,
690–1,400 m/s, 20–40mm). 40 cases, drive 8.

| Config | Stopped | Degraded | Penetrated | Mean retained |
|---|---|---|---|---|
| A — destructive interference | 10 | 18 | 12 | 0.4314 |
| A — dynamic equilibrium | 0 | 40 | 0 | 0.2921 |
| A — pressure equilibrium | 1 | 13 | 26 | 0.4168 |
| A — wave-field nodes | 0 | 32 | 8 | 0.4893 |
| **B — combined** | **40** | **0** | **0** | **0.0289** |
| C — + nullification | 0 | 40 | 0 | 0.3320 |

Aegis alone: **NO ROAD**. B stops all 40 (worst 0.0340);
C holds all 40 as built, none stopped — the standing C
pattern at its clearest.

## 9. Plasma weapons — packet road (added 2026-12-10 14:10 MST)

**Basis (declared design parameters; plasma state per the
fusion record's rules).** The plasma rifle named explicitly
by Chris. No published reference table exists for this class,
so no case here wears one: eight anchor **design points** +
32 variants, every row labelled "declared design point" or
"declared-parameter sweep" in `results/cases-plasma.csv`.
The bolt's form is drawn from the Aegis record's plasma
physics where it honestly reaches: characteristic frequency =
the bolt's **plasma frequency** (the fusion record's own
definition, imported from the fusion parent's baselines
module — PHI AEGIS™'s record, `src/baselines.py` in its repo);
coherence C0 by the **Aegis baselines' stated rule**
(r = nTτ/3×10²¹, τ the bolt's transit across its own length);
plasma state swept inside the record's represented scales at
a bolt's cold, fast end (n 10²⁰–10²⁵ m⁻³, T 0.05–5 keV);
mass / velocity / calibre declared at laboratory plasmoid
scale (0.001–10 g, 3×10⁴–1.2×10⁶ m/s, 15–40mm). The bolt is
run on the packet road because its threat is an arrival; the
Aegis engine steps confined burns, and a bolt is not one.

| Config | Stopped | Degraded | Penetrated | Mean retained |
|---|---|---|---|---|
| A — destructive interference | 37 | 3 | 0 | 0.4401 |
| A — dynamic equilibrium | 0 | 40 | 0 | 0.5343 |
| A — pressure equilibrium | 7 | 33 | 0 | 0.7965 |
| A — wave-field nodes | 28 | 12 | 0 | 0.6093 |
| **B — combined** | **40** | **0** | **0** | **0.0954** |
| C — + nullification | 40 | 0 | 0 | 0.4933 |

Aegis alone: **NO ROAD** on this road (see above). Nothing in
the class penetrates any configuration — but the class is the
packet road's hardest work for the combination: B's mean
retained (0.0954) and worst case (0.211, variant PLSV014) are
the highest of any packet class, and pressure equilibrium
alone retains 0.7965 against plasma bolts — the weakest
single-method showing in the extension. The bolts arrive
fast and light, and what they carry is coherence, not mass;
the methods that work on mass and motion have the least to
hold. C stops all 40 as built (counts equal to B — one of
only two packet classes where C ties B on counts) at the
matched mode's retained cost (+0.398).

## 10. The nullification amplification across the extension (C vs B, identical cases)

The first test's split verdict repeats, and its correction
leg extends its perfect record:

**Where the amplification acted, it was again perfect.** The
matched form's initial failures in this extension: 43
penetrations (fission drive 4: 4; bomb-as-one-case drive 4:
39). The correction loop carried **43 of 43 to INHERENT —
zero open defects in the whole extension** (172 correction
trials). Everywhere else the matched form held as built and
the loop was never called.

**As a net gain over the plain composition, it again posts
none.** Penetrations: 0 vs 0 everywhere. Stopped deltas
(C − B): artillery −199, mortars −19, rockets & missiles
−35, grenades 0, autocannon −40, plasma 0, fission
drive 4: 0 / drive 8: −1, bomb drive 4: 0 / drive 8: −18,
chemical 0 at both drives (identical in every quantity).
Retained deltas (C − B, worse = positive): +0.31 / +0.23 /
+0.30 / +0.05 / +0.30 / +0.40 on the packet classes; fission
+0.28 / +0.32; bomb +0.002 (drive-4 parity, §2) / +0.44;
chemical 0. The cause is the first test's, unchanged: the
match stands on Schumann mode 5 at 0.06 relative amplitude,
and the failure law — as it stands, unruled-upon follow-up
not implemented — fires correction only on failure to hold,
so degraded matched cases stand uncorrected. The follow-up
named in the first test (grade the loop on stopped and
retained) remains **stated for Chris's ruling**, and this
extension adds its evidence to that question without
prejudging it: at bomb-as-one-case drive 4, where the matched
form failed often enough for the loop to work, C ended level
with B; everywhere the matched form merely degraded, it
ended behind.

## 11. Failures, named

Full register: `results/failures-register.csv` (443 rows).

- **Every final-configuration penetration in the extension
  is configuration A** — a single method standing alone. 391
  penetrated rows in the register: 348 of them configuration A
  on the packet road — artillery vs pressure equilibrium 189,
  artillery vs wave-field nodes 47, autocannon vs pressure
  equilibrium 26, rockets & missiles vs pressure equilibrium
  22, artillery vs destructive interference 15, autocannon vs
  destructive interference 12, and the remainder across
  mortars / rockets / autocannon method pairings (register) —
  and 43 of them C-initial rows on the energy-release road
  (fission, drive 4: 4; a bomb as one case, drive 4: 39): the
  matched form before the correction loop, every one of which
  the loop carried to INHERENT. **No case in any class
  penetrates B or C in its final configuration, at any drive.**
- **Retained marginally above 1:** 52 final-config rows,
  worst **1.0090** (B, drive 4, bomb-as-one-case variant
  BMBV013) — 51 in the bomb-as-one-case class across A/B/C
  and both drives, 1 under C in fission (drive 4, 1.0007).
  All are near-unity-C0 baselines whose driven and resting
  integrals are large and close; all are classified stopped
  (coherence collapsed); all are in the register. No packet
  case in any configuration exceeds 1.0.
- **The chemical class's retained share is exactly 1.000 in
  every run** — the located engine property of §3, named
  there in full: coherence collapses everywhere; the burn
  integral does not couple at sub-keV stand-in temperatures.
- **C's degraded blocks**, held below the gate, not stopped:
  artillery 199, autocannon 40, rockets & missiles 35,
  mortars 19, bomb-as-one-case drive 8: 18, fission drive 8:
  1 — every one in the run CSVs with its readings.
- **C open defects: zero**, across all nine classes and both
  drives.
- **This extension's own construction choices**, flagged as
  the first test flagged its ports: the composition rules and
  engine ports are the first test's, imported unchanged; the
  new work is the case construction, whose rules are stated
  per class in §1–§9 and in the builder modules' docstrings
  (`src/cases_packets.py`, `src/cases_energy.py`,
  `src/cases_plasma.py`). No defect was found in the imported
  machinery during this extension; the chemical finding of §3
  is a property of the engine's law at the class's
  parameters, not a defect in the port.

## 12. Coverage statement

Against the first test's NOT COVERED list and Chris's
additions, the shield family's coverage now stands:

| Class | Standing |
|---|---|
| Firearms (first test corpus) | COVERED — first test |
| Fusion devices (first test corpus) | COVERED — first test |
| Fission weapons / primaries | **COVERED — this extension (§1)** |
| A bomb as one case | **COVERED — this extension (§2)** |
| Chemical / conventional explosive bombs | **COVERED — this extension (§3)**, with the §3 coupling finding standing on the class's retained figures |
| Artillery | **COVERED WHOLE — this extension (§4)**: 25/25 calibre classes run with results in the sub-matrix |
| Mortars | **COVERED — this extension (§5)** |
| Rockets & missiles | **COVERED — this extension (§6)**, flight bodies; bursts bounded by §3's charge-scale coverage, stated in §6 |
| Grenades | **COVERED — this extension (§7)**, bodies in flight; bursts bounded as §6 |
| Autocannon | **COVERED — this extension (§8)** |
| Plasma weapons (incl. the plasma rifle) | **COVERED — this extension (§9)**, on declared design parameters with fusion-record plasma rules, the basis named on every row |

**Still not covered: no class Chris named stands
uncovered.** The boundaries that remain are stated, not
silent: warhead and grenade bursts are covered as
chemical-class events at charge scale rather than simulated
as separate burst cases (§6, §7); the plasma class stands on
declared design parameters because no published figures for
it exist (§9); and every leg in this extension was run at
the standing settings and joins the dynamic-rebuild re-run
list (§Basis).

## 13. The three categories, kept separate

Reference parameters — the published figures the new corpora
stand on — live in the builder modules (`src/`) with their
ranges stated per class; the plasma class's declared design
parameters are labelled as declared, a different basis from
published, and the report never blends the two. Internally
coherent in the model — everything in `results/` here, under
the rules both shields carry: gate 0.5618, no true zero,
cancellation by inherence the only damping. Not establishable
— any claim about a real device: this extension, like the
first test and both shields before it, runs in
Chris's physics, and it does not prove a physical shield
works. The distinction stands: the shield is the daemon — the
actual running process, real field mechanics running; what was
simulated here was the incoming side, the cases exercised
against the engines in the building and calibrating. This
tree's own disclaimer (`DISCLAIMER.md`, at the
repo root) governs what may be relied on.

No more nuclear boom booms. No more bang bangs. And now —
nothing left off the list.
