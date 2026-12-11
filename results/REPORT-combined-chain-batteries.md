# Combined Chain Batteries — Report

2026-12-10. The verification batteries for the combined shield daemon (`src/shield_daemon.py`), run against the combined shield as it now stands: the fusion shield and the firearms shield composed in one field, coherence threshold **0.5618** (Chris's spoken constant, his ruling of 2026-12-08), no-zero rule, the PHI^9 ladder chain. The standard is the Aegis daemon's own proof — the chain batteries CH1–CH6 of the PHI AEGIS tree (118 checks, recorded in that tree's `results/REPORT-chain-batteries.md`) — held here at the same strength and extended across both families: the spectral and ladder checks run against both physics cores the daemon generates through, and the continuity battery runs both engines and the combined daemon itself. Deterministic throughout; no randomness anywhere.

## Totals

- Batteries built: **6** (CB1–CB6)
- Individual checks run: **664**
- Pass: **664** — Fail: **0**
- Engine steps verified for continuity (CB5): **781440**

## Per-battery results

| Battery | Suite | Tests | Pass | Fail |
|---|---|---:|---:|---:|
| CB1 | SPECTRAL — Eq 001 streaming carrier | 8 | 8 | 0 |
| CB2 | SPECTRAL — carrier magnitude | 8 | 8 | 0 |
| CB3 | SPECTRAL — mode phase frequencies + golden walk | 24 | 24 | 0 |
| CB4 | SPECTRAL — composite delivered field | 10 | 10 | 0 |
| CB5 | CONTINUITY — both engines + the combined daemon | 565 | 565 | 0 |
| CB6 | LADDER — drive-to-delivered mapping | 49 | 49 | 0 |

## Failures

None. Every check passed as run; the measured values are in `combined-chain-battery-results.csv`, record by record.

## The one element that does not reproduce, named

CH6's ladder-rung checks (the rung table, the corpus's printed strengths, the stage-name table) stand on the fusion core only, and CB6 runs them there. The firearms core carries the ladder as the composed chain factor — `ladder_chain_factor()`, PHI^2 x PHI^3 x PHI^4 = PHI^9 as one factor — and has no rung table, no printed-strengths table, and no stage table to check. CB6 checks the firearms core's ladder in the form that core carries it (delivered amplitude exactly drive x PHI^9, exact linearity in drive, exact relative-amplitude scaling, the Eq 004 trigger factor, and the chain factor's composition). Everything else in CH1–CH6 reproduces on both cores, check for check.

## What these batteries do and do not verify

They verify the combined daemon and the model's chain arithmetic: the generated waveform's spectral content sits where the incorporated equations put it, on both cores (Eq 001's sidebands at +53.1016 Hz and -50.7699 Hz, the carrier magnitude at 103.8715 Hz, each mode's phase at its Eq 6 effective frequency, the golden-angle walk at 0.381966 cycles/step); the field is generated at every step of every run on both engines with no gaps and no zeros, and the combined daemon process itself runs continuously, reports on exact 528-step intervals, engages a firearms case at every status interval, and shuts down cleanly on SIGTERM; and drive maps to delivered amplitude exactly as the ladder equations write it (drive x PHI^9) on both cores.

They do not measure a physical field. No battery here upgrades any link of the physical chain — the batteries prove the daemon is exactly the waveform generator the model specifies, on both of its sides, and the physical chain's grading stands where the Aegis tree's dossier (`research/physical-chain-proof.md` there) states it.
