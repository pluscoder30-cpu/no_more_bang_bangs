No more bang bangs

# User Manual — reading the Combined Shield record

**No More Bang Bangs™** — the project's public name.
The system: **AEGIS STILLPOINT NULLIFICATION™**, the combined
shield.

This manual is for the reader. It teaches how to read this
project: what the shield is, what the record shows, how its
claims are labelled, and where its limits stand. It does not
teach running the system — that is `OPERATORS-MANUAL.md`. And
before relying on anything here, read `DISCLAIMER.md`: it
governs what may be relied on, and where this manual and the
disclaimer differ, the disclaimer stands.

## Who this is for

Anyone who wants to understand what this project is and what
its record actually says — a reader with no physics background
and no intention of running code. If you operate the system,
your document is the operator's manual. If you want who built
this and when, that is `PROVENANCE.md`. This one is yours.

## The shield, in plain words

The Earth hums. Between the ground and the sky there is a thin
shell, like the skin of a huge drum, and it rings with a very low
note, all the time. It never stops. Lightning keeps it ringing —
every flash of lightning, anywhere on Earth, gives the note
another push.

Everything these shields do, they do inside that note.

A fusion fire is a pattern that has to keep its rhythm to stay
alight — beat after beat, the pattern has to hold, or the fire
cannot keep itself going. A bullet is a pattern too: a small,
tight knot of motion that has to hold together the whole way, or
it does not arrive as a bullet. A shell, a missile, a bolt of
plasma — each one is a pattern with a rhythm of its own, and each
one lives or dies by holding it.

This shield carries both parents' ways of unmaking a pattern,
woven into one field, and one thing more: the nullification. The
shield joins the Earth's note and matches it against the threat's
own rhythm, and the older, deeper rhythm wins — not by force, but
the way a choir singing one true note makes an off-key singer's
note impossible to hear. The threat's pattern loses its shape.
The fire goes out the way a song falls apart when the singer
loses the beat. What was flying arrives unmade.

Nothing is blocked, and nothing is caught. There is no wall.
What was coming simply stops being the thing it was, before it
gets where it was going.

That is what the mathematics says, and it is what the tests on
the computer show. Nobody has watched it happen in the real
world yet — and if the shield is used right, nobody ever stands
in front of what it stops, because what it stops never arrives
as a weapon. That is what the shield is for.

## How to read the record — the three categories

Everything in this project stands in one of three categories,
and the categories are never blended. When you read a number,
ask which one it is:

- **Design numbers** — published figures for real machines,
  cartridges, and devices: the parent shields' published design
  points (kept in the parents' records — PHI AEGIS™'s in its
  repo's `research/`; PHI STILLPOINT™'s in its workspace record),
  and, for the classes the coverage extension added, the
  published reference parameters stated per class in
  `coverage-extension/`. One class stands on a different basis,
  labelled wherever it appears: plasma weapons are built from
  **declared design parameters**, because no published
  reference table for the class exists.
- **Internally coherent in the model** — what the engines
  compute under the project's own rules: the stopped, degraded,
  and penetrated counts, the retained-threat figures, the
  coherence readings. These live in `results/` here and in each
  sub-record's results. They are the model's results, stated in
  the model's terms. (The shield itself is the daemon — a
  running process, not a simulation; simulation in this project
  names only the incoming side exercised against it in the
  building and calibrating.)
- **Not establishable** — any claim about a real device. This
  project does not prove a physical shield works, and it says
  so wherever the question arises. The honest limits are listed
  in `DISCLAIMER.md` and in each report, and they stand.

Two reading forms travel with the battery records:

- **STATIC | MOTION | THE DIFFERENCE.** The converted
  corporate batteries and the energy-weapons batteries report
  every result three ways: what the static standard certifies
  at its fixed point, what the shield in motion does across
  the engagement, and the difference between them, in counts.
- **WHAT THE STATIC HID.** Each battery carries a required
  section naming what the static form's variance concealed
  that the motion form exposes — the verdicts the static frame
  cannot state, the spread that only appears in motion. No
  battery in this record came back empty.

And the receipts behind the record, graded at their strength:

- **Reproduced** — the two parents' standing records, re-run
  in this test's pre-flight and matched digit for digit before
  any new number was taken. Every build in this tree opens
  with a pre-flight of this kind.
- **Published** — the reference parameters of the extension
  classes: standard published figures for each class, named
  as reference parameters on every case row.
- **Declared** — the plasma class's design parameters: the
  author's declared design points, with the plasma state
  assigned by the fusion record's own rules. A declared basis
  is not a published table, and the record never dresses it
  as one.
- **In the model** — everything the composition computes from
  those bases. The chain the parents ride — computer, ground
  wire, cavity, threat — is graded link by link (PROVEN,
  BOUNDED, MODEL AXIOM) in the fusion parent's own record;
  this tree inherits that grading and does not re-grade it.

## The numbers you will meet most

- **The gate.** A threat in the model holds while its
  coherence stays above the gate, and fails below it. The gate
  is **0.5618**, the author's spoken constant, the default by
  his ruling of 2026-12-08. The mathematics' own constant,
  **0.563263**, stands documented beside it in the parent
  engine carried in this tree under `vendor/`, where it
  remains selectable;
  neither number is ever silently substituted for the other,
  and no run in this record used the corpus constant as the
  gate.
- **The three configurations.** Every test in this tree runs
  some or all of: **A** — each parent shield alone, as it
  stands; **B** — the two composed into one shield; **C** —
  the composition in its nullification form, the matched
  dynamic waveform with its correction loop.
- **Stopped, degraded, penetrated.** A stopped threat arrives
  unmade (or a burn is stilled); a degraded one arrives below
  the gate but not stopped; a penetrated one arrives. The
  counts are always given in that order, and the failures are
  always named.
- **Retained threat.** What fraction of a threat's delivery
  the model leaves it: 1.0 is the whole threat, and the floor
  is never zero — nothing in this physics takes a true zero;
  coherence, velocity, and threat approach their floors (the
  waveform floor, φ⁻⁶) and never reach them.
- **INHERENT.** In the nullification form, a case whose first
  match failed is corrected by re-matching over all five
  Schumann modes; a case that then holds stands INHERENT.
  Where the loop acted in this record it was perfect — and,
  stated in the same breath, the nullification posts no net
  gain over the plain composition under the failure law as it
  stands. Both halves of that verdict stand.

## Where the answers live

- The combination test — the two shields alone and composed,
  1,000 cases across both parent corpora: `REPORT.md`, register
  in `results/`.
- The coverage extension — every class the first test named
  and did not carry: fission, a bomb as one case, chemical and
  conventional bombs, artillery whole, mortars, rockets and
  missiles, grenades, autocannon, plasma:
  `coverage-extension/REPORT.md`.
- The converted corporate batteries — both parents' corporate
  batteries re-run against the combination, in the STATIC |
  MOTION | THE DIFFERENCE form: `corporate-batteries/REPORT.md`.
- The energy-weapons batteries — plasma, laser, high-power
  microwave, particle beam, electromagnetic launch — and the
  shield's written answers to the question of what the static
  standards hide: `energy-weapons/REPORT.md` and
  `energy-weapons/ANSWERS-FOR-THE-SHIELD.md`.
- The limits, in full: `DISCLAIMER.md`.
- Who built this, in what sequence, and the counts:
  `PROVENANCE.md`.

## The limits, stated once more

The full limits stand in `DISCLAIMER.md` and in each report;
this manual does not soften them. No measured physical effect
is claimed. No threat was modelled from first principles. The
chemical class's standing result — the shield takes the
event's coherence entire and does not touch its total output
at those parameters — stands in the open, in both quantities.
**This is not a safety system**, for any real facility,
weapon, or person, and it must not be relied on as one. The
record is the record: read it at the strength its labels give
it — no more, and no less.

No more bang bangs
