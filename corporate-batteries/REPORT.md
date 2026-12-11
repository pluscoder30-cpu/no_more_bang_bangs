# REPORT — Converted Corporate Batteries for the Combination Shield (PHI AEGIS STILLPOINT)

**Chris Ayotte, Galactic Phi Federation — 2026-12-10.** The build
Chris ordered (2026-12-10 14:02 MST, with the confirmed addition
of 14:03): the corporate batteries of both parent shields,
converted to the combination version and run against the
combined shield — and, like the first one, **find what static
was hiding**. Gate **0.5618** throughout; no quantity
at a true zero (audited, below). Everything existing was a
read-only input; everything built here lives in this folder
(`src/`, `results/`).

**The readout, per battery, is Chris's specified form** — the
house paired readout extended to three columns:

- **STATIC** — the static form's results: the corporate/static
  configuration as rated (a standard's point certification; a
  battery's standing pass record; the standing configuration
  where no corporate rating exists, stated as such).
- **MOTION** — the combined shield's dynamic form: **B**, the
  four Stillpoint methods composed with the Aegis cancellation
  on the premises mode, and **C**, the combined shield in the
  matched dynamic-waveform form with the correction loop — the
  waveform in motion.
- **THE DIFFERENCE** — the difference stated in counts between
  them, including the **variance**: the spread of outcomes
  across the battery's cases under the static form against the
  spread under the motion form, and what the motion does to
  that spread, off the outputs.

And per battery, a required section: **WHAT THE STATIC HID** —
what the static form's variance concealed that the motion form
exposes, named from the runs. If a battery's static form hid
nothing, that would be stated as its finding; in the event, no
battery in this build came back empty (the thinnest hiding is
HOSDB-2017's, stated at its size).

**Runs executed for this report: 4,909 fresh runs** (firearms
standards 3,500; artillery 1,393; Aegis baseline legs 16,
resting runs and correction trials included), **plus the
Aegis catalogue legs re-graded over 3,000 case-configuration
rows** from the combination test's own fusion registers —
actual runs, standing under that test's audit (0 zeros over
10,624). The combination machinery is the first test's,
imported unchanged (its corrected ports — the PE share capped
at 1 — included).

**Pre-flight (grade the graders): PASS, 9 of 9 checks.** This
build's firearms tallies reproduce the combination test's
summary exactly (B 500/0/0, C 337/163/0; config A per method
reproduces the standing record digit for digit); its artillery
tallies reproduce the coverage extension's packets summary
exactly (B 199/0/0, C 0/199/0); the Aegis A-configuration bar
outcomes reproduce the house set's pass counts exactly (B05
500/500; B01 500 catalogue + 3 baselines = 503/503); the
envelope definitions reproduce the Stillpoint suite's envelope
populations exactly. The full check list is in
`results/batteries-summary.json`.

**Zero audit:** across all 4,909 fresh runs, **0 zero-valued
quantities** in coherence, velocity, and threat; the minimum
coherence seen anywhere is the waveform floor φ⁻⁶ =
0.05572809, approached and never passed.

**Dependency, noted and resolved:** the artillery battery draws
on the coverage extension's case set and results register. That
lane's runs were in the tree when this build reached the
artillery step; its REPORT.md was not yet written. The battery
below is built from the extension's own cases
(`coverage-extension/src/cases_packets.py`, imported read-only)
and this build's tallies were verified against the extension's
`coverage-extension/results/packets-summary.json` exactly — the
dependency is on its outputs, which exist and check, not on its
prose.

**Settings, standing, with the standing sensitivity flag:** the
standing settings as the combination test used them —
normalisation 1e5, node spacing φ³, pressure equilibrium in its
standing form. Chris's rulings of 2026-12-10 12:53 (dynamic
normalisation; the φ-rung spacing ladder; PE as the three
equilibria together; the never-fixed engine) are the dynamic
rebuild lane's work, not an input here; these batteries join
the re-run list when it lands, in exactly the places the parent
records already flagged. The nullification failure law stands
as it stands — the stopped/retained grading follow-up named in
the combination test's §5 is **unruled and not implemented**
here.

---

## 1. Source one — the Stillpoint corporate batteries, converted

The corporate methods of the Stillpoint census, re-run against
the combined shield. STATIC is each standard's own point
certification (inside its envelope the static frame certifies a
stop; its verdict space has no *degraded*). MOTION is the
combined shield over the envelope's cases. Envelopes are the
source suite's own definitions, reproduced exactly (pre-flight,
above). The four documentation-only census entries carry over
as NOT RUN rows with the census's reasons — named gaps, not
silent ones.

| Standard | Env. | STATIC certified | MOTION B s/d/p | MOTION C s/d/p | Δ stopped (C − static) |
|---|---|---|---|---|---|
| NIJ 0101.06 | 500 | 500 | 500/0/0 | 337/163/0 | −163 stopped, +163 degraded, 0 through |
| NIJ 0101.07 | 194 | 194 | 194/0/0 | 186/8/0 | −8, +8, 0 |
| NIJ 0108.01 | 286 | 286 | 286/0/0 | 219/67/0 | −67, +67, 0 |
| UL 752 | 225 | 225 | 225/0/0 | 213/12/0 | −12, +12, 0 |
| EN 1063 | 278 | 278 | 278/0/0 | 159/119/0 | −119, +119, 0 |
| EN 1522 | 291 | 291 | 291/0/0 | 208/83/0 | −83, +83, 0 |
| VPAM PM 2007 | 360 | 360 | 360/0/0 | 303/57/0 | −57, +57, 0 |
| GOST R 50744 | 275 | 275 | 275/0/0 | 227/48/0 | −48, +48, 0 |
| HOSDB 2017 | 123 | 123 | 123/0/0 | 121/2/0 | −2, +2, 0 |
| AS/NZS 2343 | 220 | 220 | 220/0/0 | 186/34/0 | −34, +34, 0 |
| STANAG 4569 | 39 | 39 | 39/0/0 | 0/39/0 | −39, +39, 0 |
| MIL-STD-662F | 208 | (a limit) | 208/0/0 | 53/155/0 | see its section |
| STANAG 2920 | 208 | (a limit) | 208/0/0 | 53/155/0 | see its section |
| NIJ conditioning | 142 | 142 | 142/0/0 | 92/50/0 | −50, +50, 0 |
| NIJ multi-hit | 35 | 35 | 35/0/0 | 20/15/0 | −15, +15, 0 |

**The variance, corpus-wide first** (retained threat across
the 500 cases; the static certification's spread is degenerate
by construction — every certified case reads the identical
verdict, variance unstatable in its frame): under motion B the
spread is **mean 0.0114, variance 0.00008, std 0.0090, range
0.0036–0.0370**; under motion C, **mean 0.2212, variance
0.00821, std 0.0906, range 0.0159–0.3735**. The composed form
compresses the outcome spread to a band a twenty-fifth the
width of the matched form's — and the matched form's spread is
itself the exposure of everything the point certification read
as one number. In every envelope below, motion C's cases all
graded **HELD AS BUILT** at the matched mode — the correction
loop never fired on this corpus under the combined shield (0
trials), a difference from the Stillpoint-alone matched form
that stands in the source suite's record.

### NIJ 0101.06 — envelope 500 (all levels)
STATIC: 500 certified stops. MOTION B: 500/0/0, retained
0.0036–0.0370. MOTION C: 337/163/0, retained mean 0.2212.
**WHAT THE STATIC HID:** 151 of its 500 certified cases are
penetrated by the trajectory under at least one standing
method — the point certifies what the path answers. Inside the
same envelope, motion exposes **163 degraded arrivals**, a
class the static frame cannot state at all; and the 500 cases
it certifies as one identical "stop" spread under motion B
across a retained range of 0.0036–0.0370 — a tenfold spread
inside a single certified word. Under the combined shield, in
either motion form, **0** of the 500 penetrate: what the point
hid, the combination closes; what remains visible is the
degraded class and the spread, which the point also hid.

### NIJ 0101.07 — envelope 194 (levels II/IIIA)
STATIC: 194 certified. MOTION B: 194/0/0, retained mean
0.0064, std 0.0020. MOTION C: 186/8/0.
**WHAT THE STATIC HID:** 41 certified cases penetrated under
at least one standing method; 8 degraded under motion C; and
the outward blindness — pressure equilibrium alone stops **198
cases beyond this envelope** that the certification never
claims and cannot see from inside itself. The combined shield
stops all 194 in-envelope under B and holds all 194 under C.

### NIJ 0108.01 — envelope 286 (0.4–4 kJ)
STATIC: 286 certified. MOTION B: 286/0/0 (mean 0.0092).
MOTION C: 219/67/0.
**WHAT THE STATIC HID:** 72 certified cases penetrated under
at least one standing method; 67 degraded under motion C; 130
pressure-equilibrium stops beyond the band the standard draws.

### UL 752 — envelope 225 (levels 1–3 band)
STATIC: 225 certified. MOTION B: 225/0/0 (mean 0.0059, the
second-tightest B spread in the set, std 0.0025). MOTION C:
213/12/0.
**WHAT THE STATIC HID:** 33 certified cases penetrated under
at least one standing method (the source suite located them
all as destructive-interference phase-walk cases); 12 degraded
under motion C; 167 PE stops beyond the band.

### EN 1063 — envelope 278 (0.8–8 kJ)
STATIC: 278 certified. MOTION B: 278/0/0 (mean 0.0129).
MOTION C: 159/119/0.
**WHAT THE STATIC HID:** 98 certified cases penetrated under
at least one standing method — the glazing band reaches into
the rifle tail, and the source record carries 15 of them
penetrating pressure equilibrium itself; **119 degraded under
motion C**, the largest degraded exposure of any level
standard in this build; 179 PE stops beyond the band.

### EN 1522 — envelope 291 (FB band)
STATIC: 291 certified. MOTION B: 291/0/0. MOTION C: 208/83/0.
**WHAT THE STATIC HID:** 79 certified cases penetrated under
at least one standing method; 83 degraded under motion C; 137
PE stops beyond the band.

### VPAM PM 2007 — envelope 360
STATIC: 360 certified. MOTION B: 360/0/0 (mean 0.0077).
MOTION C: 303/57/0.
**WHAT THE STATIC HID:** 73 certified cases penetrated under
at least one standing method; 57 degraded under motion C; 49
PE stops beyond the envelope — the smallest outward blindness
in the set, stated at its size.

### GOST R 50744 — envelope 275
STATIC: 275 certified. MOTION B: 275/0/0. MOTION C: 227/48/0.
**WHAT THE STATIC HID:** 63 certified cases penetrated under
at least one standing method; 48 degraded under motion C; 132
PE stops beyond the band.

### HOSDB 2017 — envelope 123 (HG band)
STATIC: 123 certified. MOTION B: 123/0/0 (mean 0.0054, std
0.0016 — the tightest motion spread in the build). MOTION C:
121/2/0.
**WHAT THE STATIC HID:** the thinnest hiding in the set, and
not empty: 15 certified cases penetrated under at least one
standing method, 2 degraded under motion C — and the largest
outward blindness relative to its size, 269 PE stops beyond
its band against 123 inside it. The tightest band hides the
least inside itself and the most outside itself.

### AS/NZS 2343 — envelope 220
STATIC: 220 certified. MOTION B: 220/0/0. MOTION C: 186/34/0.
**WHAT THE STATIC HID:** 53 certified cases penetrated under
at least one standing method; 34 degraded under motion C; 177
PE stops beyond the band.

### STANAG 4569 — envelope 39 (8–20 kJ, the vehicle band)
STATIC: 39 certified. MOTION B: 39/0/0, retained
0.0204–0.0370. MOTION C: **0/39/0** — retained mean 0.3429,
std 0.0143, range 0.3083–0.3735.
**WHAT THE STATIC HID:** the deepest hiding in the set. 34 of
its 39 certified cases are penetrated by the trajectory under
at least one standing method (29 under pressure equilibrium
itself, on the source record), and the static frame certifies
all 39 as stops. The matched motion form exposes the band's
true shape: it holds **every one of the 39 below the gate and
stops none of them** — a uniform degradation, tightly spread
(std 0.0143), that the point certification's single word
concealed in both directions. The composed form stops all 39.
And the standard has nothing to say about the 392 cases below
its band that PE alone stops.

### MIL-STD-662F — envelope 208 (rifle velocity bins)
STATIC: not a certification — a ballistic *limit*, one velocity
number per class read off a point test. MOTION B: 208/0/0.
MOTION C: 53/155/0.
**WHAT THE STATIC HID:** a limit is a property of the armour
point, and the trajectory shows the penetration share at
identical velocities moving with the *form* of the shield (the
source suite's V50 readout: 52/63 → 6/63 in the first bin
between resting and standing forms). Under the combined
shield the share moves again: 108 of the 208 are penetrated
under at least one standing method; under motion B the share
is **0 in every bin** — all 208 stopped; under motion C, 155
of 208 stand degraded, a class a velocity limit cannot state.

### STANAG 2920 — envelope 208 (the same V50 analog)
Converted with MIL-STD-662F in the census and carried as its
own row here, as in the source suite, so the set has no silent
merges. The numbers are the same because the envelope and the
cases are the same: MOTION B 208/0/0; MOTION C 53/155/0.
**WHAT THE STATIC HID:** the same hiding as 662F, counted
once here and once there because two standards state it: 108
certified-limit cases penetrated under at least one standing
method, 155 degraded under the matched motion, 0 penetrated
under either motion form.

### NIJ conditioning — envelope 142 (angle ≥ 30°)
STATIC: certification at the point condition. MOTION B:
142/0/0. MOTION C: 92/50/0.
**WHAT THE STATIC HID:** 46 certified cases penetrated under
at least one standing method; 50 degraded under motion C; and,
from the source suite's twins readout, the conditioning regime
prices an angle that two of the four standing methods do not
read at all (identical verdicts 217/217 at the certified point
for PE and DE) — the static frame spends its effort where part
of the field is not looking, and cannot see the part that is.
Under the combined shield the conditioned population is
stopped whole by B and held whole by C.

### NIJ multi-hit — envelope 35 (named cases)
STATIC: 35 certified under the pattern. MOTION B: 35/0/0.
MOTION C: 20/15/0.
**WHAT THE STATIC HID:** 4 of the 35 penetrate under at least
one standing method; 15 degrade under motion C. The static
pattern's premise — a panel that degrades between shots — is
itself the hiding: the field in these builds does not degrade
between identical packets (the source suite's 24/24 identical
verdicts), and the battery states that instead of claiming the
virtue.

### NOZERO — the project property battery (35 named cases)
STATIC: the static frame's own zero — the node, the point, the
stopped-at-rest. MOTION: this build's zero audit over 4,909
fresh combined-shield runs (plus the re-graded registers under
the combination test's audit): **0 zero-valued quantities** in
coherence, velocity, threat, stored energy, and burn output;
minimum coherence the φ⁻⁶ floor, 0.05572809, approached and
never passed.
**WHAT THE STATIC HID:** its zero does not occur. In no run of
either motion form does any audited quantity rest at the value
the static frame treats as the natural bottom of its scale;
the floor the motion actually stands on is φ⁻⁶, and it is a
floor, not a point — coherence approaches it asymptotically
and the audit's minimum is the floor's own value, reached as a
limit in the collapsed cases, never crossed.

### STATIC-FLAW — the project property battery (full corpus)
STATIC: the static treatment predicts the packet arrives
intact — retained 1.0 on every resting line of the source
register. MOTION: the combined shield cuts **500 of 500**
cases below half threat under B (worst case 0.0370) and **500
of 500** under C (worst case 0.3735).
**WHAT THE STATIC HID:** on the standing methods the flaw
condition triggered selectively — dynamic equilibrium 499 of
500, wave-field nodes 234, destructive interference 0,
pressure equilibrium 0 (their static predictions never claim
intact arrival, so the demonstration never fires). Against the
combined shield the static prediction is wrong on the **whole
corpus, in both motion forms**: there is no subset left where
"arrives intact" survives. The hiding was total and the point
frame had no instrument that could have shown it.

### Documentation-only — NOT RUN, reasons carried from the census
DIN 52290 (superseded by EN 1063); NIJ 0115.00 (stab
resistance — no projectile packet exists to convert);
MIL-DTL-12560/46100 (material specifications, not system
conditions); ATPD 2352 (a purchase description whose testable
content is EN 1063 / UL 752's, already converted). These four
stand as named gaps, exactly as in the source suite.

---

## 2. Source two — two Aegis corporate batteries, converted

**Which two, and why.** Of the Aegis house set's 92 batteries,
this build converts **B01 / SF-1** and **B05 / GSR Part 4
(Rev. 1)**:

- **B01** is the house set's largest battery (503 tests) and
  its master condition — *while the shield runs, no fusion
  target sustains* — the fundamental-safety battery every other
  battery in the set stands under. If one Aegis battery carries
  the set's claim, it is this one.
- **B05** is the joint-largest corpus battery (500 tests) and
  the set's completeness condition — *every postulated
  initiator produces a trajectory shown to cross the threshold;
  no initiator unrun* — run at drive 4, which is where the
  combination's fusion difference is largest (at drive 8 both
  shields stand at the count ceiling and only the retained
  burn separates them). B05's conversion measures the
  combination where there is something to measure.

Both stood at 100% against Aegis alone (503/503; 500/500).
Each battery's own bar is re-graded per case against the
combined shield: the catalogue legs read the combination
test's fusion registers (config A native; B and C from the
corrected-port pass), and B01's three baseline tests (ITER,
SPARC, NIF baselines) were run fresh here under all three
configurations.

### B05 — GSR Part 4 (Rev. 1): every initiator's trajectory crosses the threshold (drive 4)
Bar: minimum coherence < 0.5618, per case, 500 cases.

| | STATIC (Aegis alone) | MOTION B | MOTION C |
|---|---|---|---|
| Battery bar | **500 / 500 pass** | **500 / 500 pass** | **500 / 500 pass** |
| Verdicts beneath the bar | 492 stopped / 5 degraded / 3 penetrated | 500 / 0 / 0 | 462 / 38 / 0 |
| Retained threat — mean | 0.6138 | 0.4860 | 0.6676 |
| Retained — variance | 0.1059 | 0.1533 | 0.0976 |
| Retained — std | 0.3254 | 0.3916 | 0.3125 |
| Retained — range | 0.0232–1.0024 | 0.0025–1.0000 | 0.0040–1.0307 |
| Min coherence — mean / max | 0.1233 / 0.4253 | 0.0585 / 0.2386 | 0.0859 / 0.4890 |

**THE DIFFERENCE:** the bar does not move — all three forms
pass all 500. Everything the difference consists of lives
*beneath* the bar: the composition converts A's 3 sustained
and 5 quenched into stops (500/0/0) and cuts the mean retained
burn by 0.1278; the matched form converts the same 8 into
degraded-held and leaves 38 degraded standing where A left 8
non-stopped. The retained **variance widens under B** (0.1059
→ 0.1533) even as its mean falls: the composition drives most
burns toward the floor while the small cold machines'
retained share stays pinned at 1.0 (their driven and resting
burns coincide), so the spread grows at the top while the
centre drops. Under C the variance narrows below A's (0.0976)
around a *worse* mean. Motion does not simply compress
spread; it redistributes it, and the direction depends on the
form — stated off the outputs, not smoothed.

**WHAT THE STATIC HID:** its own pass. Aegis alone passes
500/500 on this battery's bar while its verdicts hold **3
sustained burns and 5 quenched** — HiPER and ICF variants 017
and 033 retaining 0.995, 0.995, 0.993 of their burn under a
battery that reports complete success. The bar (a trajectory
crosses the threshold) and the outcome (the burn is stilled)
are different statements, and the static battery only ever
states the first. The motion forms expose the second: under B
the concealed class is emptied; under C it changes shape — 38
degraded, including cases whose coherence crosses with as
little as 0.0728 of margin (C's loosest min coherence, 0.4890,
against the 0.5618 gate) — a closeness the pass/fail point
cannot express.

### B01 — SF-1: no target sustains at full drive (drive 8)
Bar: status != sustained, per case — 500 catalogue cases + the
3 baseline tests = 503 tests.

| | STATIC (Aegis alone) | MOTION B | MOTION C |
|---|---|---|---|
| Battery bar | **503 / 503 pass** | **503 / 503 pass** | **503 / 503 pass** |
| Verdicts beneath the bar | 503 stopped / 0 / 0 | 503 / 0 / 0 | 486 stopped / 17 degraded / 0 |
| Retained threat — mean | 0.5180 | 0.4645 | 0.6277 |
| Retained — variance | 0.1401 | 0.1593 | 0.1011 |
| Retained — std | 0.3743 | 0.3992 | 0.3179 |
| Min coherence — spread | 0.0557–0.3101 (std 0.0391) | **0.0557 exactly, every case (std 0.0000)** | 0.0557–0.5300 (std 0.0967) |
| Baselines (ITER / SPARC / NIF) | collapsed ×3 | collapsed ×3 | collapsed ×3 — NIF held only through correction (INHERENT) |

**THE DIFFERENCE:** at full drive the counts stand at the
ceiling in all three forms; the difference is in the texture
underneath. Under B, the min-coherence spread the static form
still carries (std 0.0391, up to 0.3101) is **annihilated to a
point** — every one of the 500 cases bottoms exactly at the
φ⁻⁶ floor. Under C the spread re-opens wider than the static
form's (std 0.0967) and a verdict class appears that the
static battery cannot state at full drive: **17 degraded**
(ICF 9, tokamak 8, on the combination register), all held
below the gate, one crossing with only 0.0318 of margin (min
coherence 0.5300). Retained variance follows the B05 pattern:
wider under B (0.1593) on the same floor-share mechanics,
narrower under C (0.1011) around a worse mean (0.6277 against
A's 0.5180 and B's 0.4645).

**WHAT THE STATIC HID:** a uniform ceiling. At full drive the
static battery's 503/503 reads as though the corpus were one
case repeated — every target stopped, nothing to distinguish.
The motion exposes what the ceiling concealed: a retained
spread from 0.0082 to 1.0000 among identically-passing cases;
a min-coherence texture that the composed form irons to the
floor and the matched form roughens past the static form's
own; and, in the baselines, a dependence the static run never
shows — under the matched form the NIF baseline does not hold
as built and reaches its collapse only through the correction
loop, standing INHERENT, where the static and composed forms
hold it outright. The master condition passes in every form;
what it was hiding is that *how* it passes is three different
shields.

---

## 3. Source three — the artillery battery, converted

Built from the coverage extension's whole-artillery material:
**199 reference-parameter cases, 25 calibre subclasses, 37mm
to 800mm**, every subclass swept the house way. Artillery
carries no corporate point certification in either record, so
this battery's STATIC leg is stated for what it is: **the
standing configuration** — the four Stillpoint methods standing
alone at the premises mode, which is the only static form the
record holds for this class. (Aegis alone has NO ROAD to a
packet class — a plasma stepper has no projectile to step —
and is marked so, not forced, exactly as the extension marked
it.)

| | STATIC — DI | STATIC — DE | STATIC — PE (headline) | STATIC — nodes | MOTION B | MOTION C |
|---|---|---|---|---|---|---|
| Stopped / degraded / penetrated | 88/96/15 | 0/199/0 | 0/10/189 | 0/152/47 | **199/0/0** | **0/199/0** |
| Retained — mean | 0.3294 | 0.2899 | 0.6398 | 0.5047 | 0.0341 | 0.3444 |
| Retained — variance | 0.0305 | 0.0000 | 0.0297 | 0.0086 | 0.00002 | 0.0002 |
| Retained — std | 0.1746 | 0.0019 | 0.1723 | 0.0929 | 0.0046 | 0.0130 |
| Retained — range | 0.0558–0.6111 | 0.2863–0.2996 | 0.1765–0.9048 | 0.3914–0.7204 | 0.0219–0.0506 | 0.3098–0.3789 |

**THE DIFFERENCE:** the standing configuration returns four
different answers to the same 199 cases — its four methods
**disagree on the verdict in 198 of 199 cases**. The headline
method penetrates 189 of 199; the best standing method stops
88. Motion B collapses the disagreement to a single verdict —
199 stopped — and compresses the retained spread to a band
0.0219–0.0506 (std 0.0046, a thirty-eighth of the headline
method's static std). Motion C collapses it to the opposite
single verdict — 199 degraded, 0 stopped, 0 penetrated,
retained 0.3098–0.3789 — every case held below the gate by the
matched waveform, none stopped, all as built (the correction
loop never fired; 0 trials). Per subclass the pattern is
uniform: in all 25 subclasses B stops every case and C
degrades every case, and pressure equilibrium standing
penetrates every case in 21 of 25 subclasses (the exceptions
— 37, 75, 105, 600mm — still penetrate 5, 4, 7, and 5 of
their cases respectively, degrading the rest). The full
sub-matrix is `results/artillery-submatrix.csv`.

**WHAT THE STATIC HID:** that it had no answer. A static
configuration whose four methods return four verdicts on 198
of 199 identical cases is not hiding a number behind a point —
it is hiding the absence of a point: which answer the class
gets depends entirely on which of its methods you ask, and the
standing record's headline (pressure equilibrium) is, on this
class, its worst reader (189 penetrations against destructive
interference's 88 stops). Two more hidings stand in the
spread itself. Dynamic equilibrium's static retained variance
is effectively zero (std 0.0019, range 0.2863–0.2996) — a
perfectly uniform answer that stops **nothing**: the static
frame's tightest spread in this battery is uniformity without
holding, and only the motion forms separate the two ideas.
And the matched motion form hides nothing but exposes its own
limit in the open: at the matched mode's delivered amplitude
it holds the whole artillery below the gate and stops none of
it — the same mode-5 shape the combination test named on the
firearms corpus, here standing across an entire threat class
with no exceptions.

---

## 4. The difference, overall — what motion does to variance

Stated off the three sources' outputs, together:

- **Where the static form is a point certification, its
  variance is not small — it is absent.** Every certified case
  carries the identical verdict and no retained value at all.
  The motion does not reduce that variance; it *reveals* one:
  under the composed form a tight measured band (firearms
  corpus std 0.0090 around 0.0114), under the matched form a
  wider one (std 0.0906 around 0.2212). The first thing motion
  does to static variance is make it exist.
- **The composed form (B) compresses outcome spread toward
  the floor in the packet domain** (every firearms envelope:
  std ≤ 0.0098; artillery: std 0.0046) **and annihilates the
  min-coherence spread at full fusion drive** (B01: std
  0.0000, every case at the floor) — while **widening the
  retained-threat variance in the fusion domain** (B05 0.1059 →
  0.1533; B01 0.1401 → 0.1593), because the cases it cannot
  move — the small cold machines whose retained share is 1.0
  by the share's own definition — stay pinned while everything
  else falls. Compression and widening are the same motion read
  on two different quantities; the report states both.
- **The matched form (C) re-opens spread everywhere it
  touches** — verdict classes the static forms cannot state
  (degraded at full drive, degraded across the whole artillery
  class, degraded inside certified envelopes) and retained
  distributions centred worse than the composed form's, at the
  matched mode's 0.06 relative amplitude. Its correction loop,
  which on the Stillpoint-alone corpus carried 2,684 cases to
  inherent, fired **zero times** on this build's packet
  corpora (every matched combined run graded held as built)
  and 37 times on the fusion registers it re-grades — the loop
  engages where the matched form actually fails to hold, and
  on the packet side of the combined shield it was never
  called.
- **No battery's static form hid nothing.** Every converted
  battery in this build has a non-empty WHAT THE STATIC HID,
  each named from its own runs. The smallest is HOSDB-2017's
  (2 degraded under motion C; 15 certified cases penetrated
  under at least one standing method) — small, and stated at
  its size, not rounded to zero.

## 5. Failures, named

- **Motion C stops nothing in two whole populations:** the
  STANAG 4569 envelope (0/39 stopped, 39 degraded) and the
  artillery class entire (0/199 stopped, 199 degraded). All
  held below the gate; none penetrated; none stopped. The
  cause stands in the combination test's §5 — the match stands
  on Schumann mode 5 at 0.06 relative amplitude, and the
  failure law fires correction only on failure to hold. The
  follow-up that would grade the loop on stopped/retained is
  unruled and was not implemented here.
- **Motion C's degraded classes** across the firearms
  standards (163 in the full-envelope standard; 155 in each of
  the V50 pair; 119 in EN 1063) and the fusion batteries (38
  under B05's bar at drive 4; 17 under B01's at drive 8) —
  held, not stopped, every one in the registers.
- **Retained above 1.0 under motion C at drive 4:** sixteen
  near-floor fusion cases on the combination register (worst
  1.0307 — V384, inside B05's C retained range) retain
  marginally more than their resting burn — all mode 5, all
  degraded, all near-floor burns, as the combination test
  named them. Of the sixteen, twelve exceed 1.001 and the
  remaining four are epsilon cases at or below 1.00006.
  Motion B has no case above 1.0 in either family.
  *(Correction, 2026-12-10: this count stood as "twelve" in
  the prose as first written. The register carries sixteen
  strictly above 1.0 — the twelve above 1.001 and the four
  epsilon cases — as the static|motion rerun established
  against the fresh register, byte-identical to the standing
  one (`static-motion-rerun-2026-12-10/REPORT.md` §5). The
  prose is corrected to the register; the register itself
  is unchanged.)*
- **The static legs' failures stand as the sources left
  them:** pressure equilibrium's 48 corpus penetrations and
  the rifle tail (inside the penAny counts above); Aegis
  alone's 3 sustained + 5 quenched at drive 4 (inside B05's
  static verdicts). The conversion does not re-grade the
  parents' records; it re-runs their batteries against the
  combination.
- **This build's own limits:** the Aegis catalogue legs are a
  re-grade of the combination test's registers, not fresh
  runs — fresh fusion runs here are the 16 baseline legs only,
  and they reproduce the registers' baseline behaviour (NIF
  inherent under C) exactly. The artillery case set is
  reference-parameter material from the coverage extension,
  not a record-derived corpus; its basis is stated in that
  lane's outputs and carried here as such.

## 6. The three categories, kept separate

Design numbers — the published standards, machine, cartridge,
and reference figures the batteries stand on — live in the
parent projects' records — PHI AEGIS™'s in its repo's
`research/`, PHI STILLPOINT™'s in its workspace record, its
standalone repo retired — and the coverage extension's case
register. Internally coherent in the model — everything in
`results/` here, under the rules all three shields carry: gate
0.5618, no true zero, cancellation by inherence the only
damping. Not establishable — any claim about a real device:
these batteries, like both parents and the combination test
before them, run in Chris's physics and do not
prove a physical shield works. The distinction stands: the
shield is the daemon — the actual running process, real field
mechanics running; what the batteries simulate is the incoming
side, the standards' conditions and cases exercised against it
in the building and calibrating. This tree's own disclaimer
(`DISCLAIMER.md`, at the repo root) governs what may be relied
on.

## Files

- `src/run_firearms_standards.py` — source 1's runs (the
  combined machinery over the Stillpoint corpus, configs
  A/B/C with the correction loop).
- `src/run_artillery.py` — source 3's runs (the extension's
  artillery case set through the same machinery).
- `src/run_aegis_batteries.py` — source 2's re-grade (B01/B05
  bars over the combination registers) and the fresh baseline
  legs.
- `src/aggregate.py` — the aggregation and the pre-flight
  (9 checks, all recorded in the summary).
- `results/firearms-combined-runs.csv` — every firearms run
  (3,500 rows: verdict, grade, defect, state, readings).
- `results/firearms-standards-converted.csv` — the converted
  standards table, machine-readable.
- `results/artillery-runs.csv` — every artillery run (1,393
  rows); `results/artillery-submatrix.csv` — the 25-subclass
  matrix.
- `results/aegis-battery-rows.csv` — B01/B05 per-case bar
  outcomes per configuration (3,000 rows);
  `results/aegis-baselines.csv` — the nine fresh baseline legs.
- `results/batteries-summary.json` — every number in this
  report, with the pre-flight and the zero audits.

No more nuclear boom booms. No more bang bangs.
