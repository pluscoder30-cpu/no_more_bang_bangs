# Wording fix — the daemon is not a simulation (2026-12-10)

**Chris's discipline, stated 2026-12-10 18:44–18:45 MST:** the
shields are never called simulations, and the word is never used
to characterize the shields or the work. "We never use the word
simulation because we didn't simulate anything. We only stated
where we actually simulated. Where it's actually real field
mechanics running, we tell them that."

**The distinction, as it now stands in this repo's documents:**
the daemon is the actual running process — real field
mechanics, running. Simulation was used only in the building
and calibrating of the shield, and what was simulated there was
the incoming side: the weapons and cases exercised against the
daemon and its engines. Where a document in this repo says
something was simulated, it names that incoming side, and
nothing else. The explanation stands in the README,
`DISCLAIMER.md`, `NOTICE.md`, `USER-MANUAL.md`, `REPORT.md`,
the coverage-extension and corporate-batteries reports, both
papers, the static|motion rerun report, and the daemon's own
docstring — where a reader meets the claim, not in one
footnote.

## Fixed — 30 passages

Every passage that characterized the shield, the daemon, or the
work as a simulation, rewritten to the true statement:

- `README.md` — "These are simulations" in "What this does not
  claim."
- `REPORT.md` — the head's no-zero line; the closing categories
  passage ("is a simulation in Chris's physics").
- `coverage-extension/REPORT.md` — the head's no-zero line; the
  §13 categories passage.
- `corporate-batteries/REPORT.md` — the head's no-zero line;
  the closing categories passage ("are simulations in Chris's
  physics").
- `corporate-batteries/src/run_aegis_batteries.py` — the
  docstring's "the combined simulation (motion B…)".
- `DISCLAIMER.md` — the lead ("a simulation and a research
  record") and the in-model bullet (two passages).
- `NOTICE.md` — Reliance and Runtime.
- `USER-MANUAL.md` — the categories passage.
- `OPERATORS-MANUAL.md` — the zero-audit bullet.
- `trademark/TRADEMARK.md` — "the whole simulation record."
- `description.txt` — "A simulation and research record."
- `papers/paper-1-aegis-stillpoint-nullification-the-shield.md`
  — the intro ("These are simulations in my physics"), the §7
  Limits passage, the closing no-zero line.
- `papers/paper-2-aegis-stillpoint-nullification-static-motion.md`
  — the intro, two no-zero lines, the Limits passage.
- `vendor/firearm/engine.py` — the module docstring and the
  HARD RULE line (the vendored copies carry the same wording
  correction as their parents in the Aegis repo; class names
  stand).
- `vendor/fusion/engine.py` — the module docstring;
  `vendor/fusion/baselines.py` and `vendor/fusion/catalogue.py`
  — the two comments naming the incoming case's burn.
- `static-motion-rerun-2026-12-10/REPORT.md` — the head's
  no-zero line and the categories paragraph.

No limit was softened anywhere in this pass: every "does not
prove a physical shield works" stands at full strength, in the
corrected wording.

## Kept — genuinely simulated, stated as what was simulated

- The explanation passages themselves (they state what was
  simulated: the incoming side).
- `papers/paper-1` (coverage passage) — "bursts are covered as
  chemical-class events at charge scale rather than simulated
  as separate burst cases": a precise statement of what was
  and was not simulated on the incoming side.
- `coverage-extension/REPORT.md` — the same burst-scope
  statements (§2 boundary and §12): the warhead's burst is not
  separately simulated; it is covered as a chemical-class event
  at charge scale. The simulated thing, and the thing not
  simulated, are both named.
- The daemon's docstring (`src/shield_daemon.py`) — states
  plainly what was simulated in the building and calibrating.

## Left standing — instrument, identifiers, records

- **`LICENSE` — the Dual License is the Licensor's own
  instrument, left byte-faithful** (22 lines carry the word,
  inherited from the license's passages naming the shields).
  Conforming the license's own text is a license redraft —
  **flagged for Chris's ruling; this pass does not touch the
  instrument.**
- Code identifiers: the `Simulation`, `PacketSimulation`, and
  `CombinedSimulation` class names, imports and `sim` variables
  (`src/run_fusion.py`, `src/run_firearms.py`,
  `src/combined_chain_batteries.py`, the vendored engines, the
  sub-records' runners) — names in code, not claims about the
  work.
- CSV run registers and summary JSONs throughout — records of
  what was run.
- The frozen copies under `static-motion-rerun-2026-12-10/`
  (frozen `src/` copies, result CSVs) — frozen run records; the
  rerun report's own prose was fixed (above).
