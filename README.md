No more bang bangs

# PHI STILLPOINT™ — a Field Shield Against Firearms

**No More Bang Bangs™** — the project's public name. Repository
name: `firearm_shield` (workspace record, 2026-12-10 — naming only;
no repository has been created or pushed). The system:
**PHI STILLPOINT™**, the field firearms shield (the marks:
`trademark/TRADEMARK.md`). Before relying on anything here, read
`DISCLAIMER.md`. For who built this and when: `PROVENANCE.md`. For
running it: `OPERATORS-MANUAL.md`.

This is the second shield in the family. The first — **PHI
AEGIS™** (No More Nuclear Boom Booms™) — stills a fusion burn by
taking its coherence below the gate. This one takes a projectile's
coherence below the same gate: a bullet is a packet that holds
together as one directed slug only while its coherence holds, and
a packet that arrives broken does not arrive as a bullet.

## The commission

Chris brought four mechanism labels from a ChatGPT conversation —
destructive interference, dynamic equilibrium, pressure
equilibrium, wave-field nodes — and directed: ignore the static
definitions, implement each method **in my physics**, test them
against firearms, follow the AEGIS standard, and let the record
say which works best. That is what this project does. The
conversion of each label into the field physics is
`research/conversion-to-field-physics.md`, written before the code.

## The result (threshold 0.5618, drive 8, 500 cases)

| Method | Stopped | Degraded | Penetrated | Mean retained threat |
|---|---|---|---|---|
| **Pressure equilibrium** | **392** | 60 | 48 | **0.107** |
| Destructive interference | 287 | 167 | 46 | 0.420 |
| Dynamic equilibrium | 0 | 500 | 0 | 0.346 |
| Wave-field nodes | 103 | 305 | 92 | 0.549 |

**Pressure equilibrium works best in Chris's physics** — it takes
the packet's motion itself down toward its floor, and the
coherence follows the velocity. Dynamic equilibrium is the
strangest result in the set: it degrades **every one of the 500**
packets below the gate and disperses **none** — its balance point
sits between the gate and the husk band by construction. Full
record: `results/REPORT-500.md`; the static-vs-field paired
readout: `results/REPORT.md`; failures named, per test, in
`results/REPORT-batteries.md` (468 battery tests: 420 pass,
48 fail).

## The hard rules (the shield family's, standing)

1. **Zero does not exist.** No simulated quantity is ever exactly
   0.0. A wave-field "node" in this physics is a coherence minimum
   with width, at the phi-ground — never a zeroed amplitude. A
   stopped packet creeps at its velocity floor (v0 × phi^-6); a
   dispersed packet oscillates at its coherence floor.
2. **The gate is 0.5618** — Chris's spoken constant (his ruling of
   2026-12-08 on the AEGIS build, carried here). The mathematics'
   constant 0.563263 stays defined and was run alongside: the two
   thresholds differ in exactly one of 6,000 classifications.
3. **The three categories are kept separate, everywhere:** design
   numbers (published muzzle figures) / internally coherent in the
   model (the runs) / not establishable (any claim about a real
   device — **this simulation does not prove a physical shield
   works**, and the DISCLAIMER governs).

## Layout

```
PLAN.md                         the plan, written before the code
README.md                       this file
DISCLAIMER.md                   what may be relied on — read it
PROVENANCE.md                   authorship, sequence, the counts
NOTICE.md                       license / marks / what's used inside
OPERATORS-MANUAL.md             running the system, reading results
LICENSE                         the Dual License, accompanying copy
REPORT.md                       the deliverable report (root)
trademark/TRADEMARK.md          the marks — names and rules
research/
  conversion-to-field-physics.md  the four methods, in Chris's physics
  ballistic-standards-census.md   the static yardsticks, converted
  catalogue-500-notes.md          the catalogue's rules and sources
src/
  field_physics.py              the carried physics core (Eq 1, Eq 2,
                                the Operator, the ladder, Eq 001, Eq 6)
  methods.py                    the four candidate methods + the
                                static predictions (yardstick column)
  engine.py                     the packet stepper
  catalogue.py                  the 500-case catalogue generator
  run500.py                     the 500-case batch runner
  batteries.py                  one battery per convertible standard
  run_batteries.py              the battery runner
  shield_daemon.py              the daemon — the deliverable program
data/cases-500.csv              35 named + 465 variants
results/                        the runs, the batteries, the reports
papers/paper-1-the-static-flaw-firearms.md
                                the static flaw, second domain
tests/test_firearm_shield.py    the unit suite (13/13)
```

No more bang bangs
