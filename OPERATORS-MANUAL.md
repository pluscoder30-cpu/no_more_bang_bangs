# Operator's Manual — the Combined Shield

**No More Bang Bangs™** — the project's public name.
The system: **AEGIS STILLPOINT NULLIFICATION™**, the combined
shield.

This manual is for the operator. It teaches running the
system: the engines, the configurations, the four builds and
their runners, how the results are verified, and how to read
what they write. It does not teach reading the record for its
meaning — that is `USER-MANUAL.md`. Before relying on anything
here, read `DISCLAIMER.md`: it governs what may be relied on.

Python 3, numpy. Every command below is run from the project
root unless it names its own folder. Both parent engines are
carried unchanged inside this tree, under `vendor/`; the
runners resolve them there, nothing outside this tree is
read, and a clone of this tree runs as it stands.

## 1. The daemon and the engines

**The daemon — `src/shield_daemon.py` — is the combined
shield's running process, and the deliverable program of this
tree.** It stands the combined field up (the fusion road in
its combined form, configuration B) and steps it continuously;
at every status interval (default every 528 steps) it prints
the field's state and engages the next case from the firearms
corpus through the combined method, cycling the corpus in
order. Run it from the tree root:

```bash
python3 src/shield_daemon.py                      # stands until stopped
python3 src/shield_daemon.py --steps 2112 --status-every 528
python3 src/shield_daemon.py --target sparc --drive 8
```

`--target` takes any fusion baseline key (`iter`, `sparc`,
`nif`); `--mode` and `--drive` set the field's Schumann mode
and drive; `--steps 0` (the default) runs until stopped.
Ctrl-C and SIGTERM both stop it clean — it prints its stop line
with the engagement tally and exits 0. Its proof is the
combined chain battery (§6).

The composition the daemon stands is this project's own work,
in `src/`:

- `src/run_firearms.py` — the firearms road. The four
  Stillpoint methods (destructive interference, dynamic
  equilibrium, pressure equilibrium, wave-field nodes) are
  evaluated per step on the same engine context; in the
  composition their field terms are composed and their
  velocity factors multiplied.
- `src/run_fusion.py` — the fusion road. The Aegis stepper
  runs with its field term composed: its inherence
  cancellation *is* Stillpoint's destructive interference,
  counted once, not twice, with the other three methods
  entering as deltas on the same per-step quantities. It
  takes the drive as its argument (`python3 src/run_fusion.py 4`,
  `... 8`; append `BC` to run configurations B and C only —
  those runs write the `-v2` files the combination report's
  numbers rest on).

Every run in every build is made in three configurations:

- **A — each alone.** Each parent shield on its own family,
  as it stands.
- **B — combined.** Both method sets composed in one shield,
  one gate.
- **C — combined, with the nullification amplification.** The
  matched dynamic-waveform form plus the correction loop
  (§2).

## 2. Choosing configurations, drives, and the matched form

- **The gate is 0.5618** everywhere — Chris's spoken constant,
  the default in the parent engine carried in this tree under
  `vendor/`. The mathematics'
  constant 0.563263 stands documented and selectable in that
  engine; no runner in this tree selects it, and an operator
  does not change the gate for a run in this record.
- **Drives.** The fusion road runs at drives 4 and 8 (the
  parent's CPU drive amplitude; delivered amplitude is the
  ladder's affair, in the parent's record). The firearms and
  packet roads run at drive 8, premises mode.
- **The matched form (configuration C).** Per case, the
  shield takes the Schumann mode nearest the threat's
  characteristic frequency (modes 1–5: 7.83 / 14.3 / 20.8 /
  27.3 / 33.8 Hz). A failed match is read as a located
  coherence or alignment defect and corrected by re-match
  over all five modes; a case that reaches matched-and-held
  through correction stands **INHERENT**. The failure law
  stands as it stands: the loop fires only on a failure to
  *hold*. Grading the loop on stopped and retained threat
  instead is a named follow-up **for Chris's ruling — unruled,
  and not implemented in any runner in this tree**. An
  operator does not implement it locally.

## 3. The combination test

```bash
# Firearms family — 500 cases, configurations A / B / C;
# writes results/firearms-runs.csv, firearms-summary.json
python3 src/run_firearms.py

# Fusion family — 500 cases at the drive given
python3 src/run_fusion.py 4
python3 src/run_fusion.py 8

# Fusion family — configurations B and C only; these runs
# write the -v2 records the report's numbers rest on
python3 src/run_fusion.py 4 BC
python3 src/run_fusion.py 8 BC
```

**Warning, where the command stands:** a plain fusion re-run
(the two commands without `BC`) overwrites the non-v2 fusion
files in your copy — and those files stand as the record of
the first pass's defect (REPORT.md §6). The re-run writes the
corrected values in their place. Run the `BC` form to
reproduce the `-v2` records without touching them.

The test opens with its **pre-flight**: configuration A is a
full re-run of each shield alone and must reproduce both
standing records exactly before any composed number is taken.
The report is `REPORT.md`; the register is `results/` —
per-case runs, the summaries (`results/combined-summary.json`
is the headline table), and `results/failures-register.csv`,
every failure named. Two fusion passes stand in the register
(v1 and the corrected v2): the first pass found a defect in
this test's own port, named in the report's §6; the v2 files
carry every reported number, and the v1 files stand as the
defect's record. Do not delete them.

## 4. The coverage extension

```bash
# Packet road — artillery whole, mortars, rockets & missiles,
# grenades, autocannon (an optional argument limits the run
# to the first N cases, for smoke tests)
python3 coverage-extension/src/run_packets.py

# Energy-release road — fission, a bomb as one case,
# chemical / conventional explosive bombs
python3 coverage-extension/src/run_energy.py

# Plasma weapons — the packet road
python3 coverage-extension/src/run_plasma.py
```

Cases are built by the `cases_*.py` modules beside the
runners, from the bases stated per class in
`coverage-extension/REPORT.md`: published reference parameters
for every class except plasma, which stands on declared
design parameters. The two bases are labelled on every case
row and are never blended. Outputs land in
`coverage-extension/results/` — case files, run registers,
the three summaries, and the extension's own
`failures-register.csv`.

## 5. The batteries

```bash
# The converted corporate batteries — three sources, then
# the aggregation that prints the report's tables
python3 corporate-batteries/src/run_firearms_standards.py
python3 corporate-batteries/src/run_aegis_batteries.py
python3 corporate-batteries/src/run_artillery.py
python3 corporate-batteries/src/aggregate.py

# The energy-weapons batteries — five classes against the
# combined shield; writes energy-weapons/results/
python3 energy-weapons/src/run_energy_weapons.py
```

The converted batteries re-run both parents' corporate
batteries against the combination. The energy-weapons runner
opens with its own pre-flight (its B and C legs over the
extension's plasma corpus must reproduce that lane's summary
exactly) before any new number is taken. Every battery
report is produced in the house form — **STATIC | MOTION |
THE DIFFERENCE**, with a required **WHAT THE STATIC HID**
section per battery — from the registers the runners write;
the prose is read off the outputs, never written ahead of
them.

## 6. Verification — the chain batteries, and what stands beside them

**The daemon's proof is a test suite: the combined chain
batteries** (`src/combined_chain_batteries.py`, runner
`src/run_combined_chain_batteries.py`, unittest wrapper
`tests/test_combined_chain_batteries.py`) — the Aegis daemon's
chain batteries held to the same standard and extended across
both shield families: **664 checks, 664 pass, 781,440 engine
steps verified**, the record in
`results/REPORT-combined-chain-batteries.md`. Run them:

```bash
python3 src/run_combined_chain_batteries.py     # full battery + report
python3 -m unittest tests.test_combined_chain_batteries -v   # subset
```

Beside the suite, what stands here, and what an
operator relies on:

- **The pre-flights.** Each build reproduces a standing
  record exactly before it takes a number of its own (the
  combination test: both parents' records; the converted
  batteries: nine checks against the parents' and the
  extension's registers; the energy-weapons build: the
  extension's plasma tallies). A pre-flight that does not
  reproduce its record stops the build; the mismatch is the
  finding.
- **The zero audits.** Every runner audits its own runs: no
  quantity at a true zero, the minimum coherence
  the φ⁻⁶ floor. The audit blocks stand in each build's
  summaries and registers.
- **The registers themselves.** Every headline figure
  recomputes from the run CSVs beside the report that prints
  it. That recomputation stands beside the chain batteries as
  this tree's verification, and the reviews of 2026-12-10
  performed it in full.

## 7. Reading results

- **Combination test:** `results/` — `firearms-runs.csv`,
  `fusion-runs-d{4,8}*.csv`, the per-drive summaries,
  `combined-summary.json` (the headline table),
  `failures-register.csv` (1,481 rows).
- **The daemon's proof:** `results/` —
  `combined-chain-battery-results.csv`,
  `combined-chain-battery-summary.json`,
  `REPORT-combined-chain-batteries.md`.
- **Coverage extension:** `coverage-extension/results/` —
  `cases-*.csv` (the corpora, basis labelled per row),
  `packets-runs.csv`, `energy-runs.csv`, `plasma-runs.csv`,
  the three `*-summary.json` files, `failures-register.csv`
  (443 rows).
- **Converted corporate batteries:**
  `corporate-batteries/results/` — the per-source run CSVs,
  `batteries-summary.json`, and the audit JSONs.
- **Energy weapons:** `energy-weapons/results/` —
  `cases-<class>.csv`, `runs-<class>.csv`,
  `trains-<class>.csv`, `batteries-summary.json`.
- Verdicts read stopped / degraded / penetrated, in that
  order; configuration C's cases also carry their state —
  held as built, INHERENT, or open defect. Retained threat is
  the fraction of a threat's delivery the model leaves it;
  the floor is φ⁻⁶, never zero.

## 8. Troubleshooting — the recorded failure modes

- **Configuration C retains more than B, and degrades cases
  B stops.** Recorded, not a malfunction: the match stands on
  Schumann mode 5 (relative amplitude 0.06) for the cases
  whose frequency lands there, and the failure law as it
  stands does not correct a case that holds degraded. The
  named follow-up (grading the loop on stopped/retained) is
  Chris's to rule; until he rules it, C's book stands as run.
- **Chemical cases collapse with retained share exactly
  1.000.** The located engine property: at the class's
  stand-in temperatures the burn integral is a function of
  density and fuel alone. The shield takes the event's
  coherence entire and does not touch its total output at
  those parameters. Stated in the extension report and in
  `DISCLAIMER.md`; do not "fix" the number.
- **The microwave class reads one number.** Saturation on
  the declared parameterisation: every HPM engagement arrives
  at the coherence floor. The basis is the thinnest in the
  energy-weapons build and is named as such; the saturation
  is a property of the record, not a runner fault.
- **Two laser descriptions produce the identical packet.**
  The recorded packet-description degeneracy (arrival-spot
  growth and a dwell cut landing on the same packet). A limit
  of the packet description, named in the energy-weapons
  report; the runner is behaving as built.
- **A pre-flight mismatch.** Stop. The build's graders are
  the standing records; a mismatch means the machinery or an
  input moved. Nothing downstream of a failed pre-flight is
  a result.

## 9. Record-keeping discipline

- Reports stand as authored. A correction lands as a dated
  note or addendum beside the original, never as a silent
  rewrite — the one exception on this record is a sentence
  corrected to match its own register, with the register
  unchanged and the correction itself the kind the reviews
  directed (coverage-extension §11, corrected 2026-12-10).
- Registers are appendages of their reports: never edit a
  register to fit a report, and never delete a defective
  pass (the fusion v1 files stand).
- Every run is made at the standing settings (normalisation
  1e5, node spacing φ³, PE in its standing form, gate
  0.5618). Chris's dynamic-rebuild rulings are a separate
  lane's work; when the rebuild lands, every leg in this
  record joins the re-run list — the re-run is a new record,
  not an edit of this one.
- The naming law stands in `trademark/TRADEMARK.md`: the
  system is AEGIS STILLPOINT NULLIFICATION™; the reports
  written before the ruling carry its working styling in
  their titles, and that stands as the record of when they
  were written.
