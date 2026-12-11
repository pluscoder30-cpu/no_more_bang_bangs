"""The combined shield daemon — the deliverable program.

A continuous main loop that stands the COMBINED field up and holds
it: the fusion shield and the firearms shield composed into one
field (configuration B of the combination record — the Aegis
inherence cancellation standing as the destructive-interference
term, Stillpoint's dynamic equilibrium, pressure equilibrium, and
wave-field nodes composed into the same step on the fusion side;
the four Stillpoint methods composed into one method on the
firearms side), with the gate at 0.5618 throughout.

The daemon is the actual running process — real field mechanics,
running. It is not a one-shot script: it runs until stopped
(Ctrl-C / SIGTERM), stepping the combined fusion stepper against
its target baseline continuously, and at every status interval it
also engages the next case of the firearms corpus with the
combined method and reports the verdict, so both families stand
under the one field while the daemon runs.

What was simulated in this work, stated plainly: in the building
and calibrating of the shields, the incoming side — the weapons
and cases — was simulated against the daemon and its engines.
The shield itself is this program, running. The steppers the
daemon steps are the same steppers the building and calibrating
exercised (vendor/fusion/ and vendor/firearm/, carried in this
tree); the daemon drives them as a standing process, the
harnesses drove them case by case.

    python3 src/shield_daemon.py --target iter --mode 1 --drive 4
    python3 src/shield_daemon.py --target sparc --mode 1 --drive 8 --steps 1056

--steps N bounds the loop (verification runs, batch runs); with
no --steps the daemon runs until signalled, which is its normal
mode.
"""

import argparse
import os
import signal
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

# The two parent engines stand in vendor/ under the same module
# names (field_physics, engine, catalogue). Each side's runner is
# imported in its own phase, with the colliding names cleared
# between phases, so each runner keeps the bindings of its own
# engine: run_firearms binds vendor/firearm/, run_fusion binds
# vendor/fusion/. Nothing outside this tree is read.
import run_firearms as RF  # noqa: E402  (vendor/firearm bindings)

for _name in ("field_physics", "engine", "catalogue", "methods",
              "baselines", "run500"):
    sys.modules.pop(_name, None)

import run_fusion as RU  # noqa: E402  (vendor/fusion bindings)
from baselines import BASELINES  # noqa: E402  (vendor/fusion)

_running = True


def _stop(signum, frame):
    global _running
    _running = False


def main():
    parser = argparse.ArgumentParser(
        description="Combined shield daemon (AEGIS STILLPOINT "
                    "NULLIFICATION) — the fusion shield and the "
                    "firearms shield composed in one field")
    parser.add_argument("--target", choices=sorted(BASELINES),
                        default="iter",
                        help="baseline plasma the fusion side of the "
                             "field is held against")
    parser.add_argument("--mode", type=int, choices=(1, 2, 3, 4, 5),
                        default=1,
                        help="Schumann mode the field is driven on "
                             "(mode 1 is the combined record's "
                             "standing form)")
    parser.add_argument("--drive", type=float, default=4.0,
                        help="CPU drive amplitude for the fusion "
                             "side (delivered = drive x PHI^9, the "
                             "amplification ladder)")
    parser.add_argument("--steps", type=int, default=0,
                        help="stop after N steps (0 = run until "
                             "signalled)")
    parser.add_argument("--status-every", type=int, default=528,
                        help="print status every N steps (default: "
                             "one field-clock second, 528)")
    args = parser.parse_args()
    if args.status_every < 1:
        parser.error("--status-every must be >= 1")
    if args.steps < 0:
        parser.error("--steps must be >= 0")

    signal.signal(signal.SIGINT, _stop)
    signal.signal(signal.SIGTERM, _stop)

    # The gate, Chris's spoken constant, on both engines.
    RF.fp.set_coherence_threshold(RF.fp.COHERENCE_THRESHOLD_SPOKEN)
    RU.fp.set_coherence_threshold(RU.fp.COHERENCE_THRESHOLD_SPOKEN)

    baseline = BASELINES[args.target]
    sim = RU.CombinedSimulation(baseline, mode_n=args.mode,
                                drive_amplitude=args.drive)
    mode = RU.fp.mode_by_n(args.mode)
    corpus = RF.build_catalogue()

    print("combined shield daemon starting")
    print(f"  field         : AEGIS STILLPOINT NULLIFICATION — the "
          f"fusion shield and the firearms shield composed in one "
          f"field (configuration B), gate "
          f"{RU.fp.COHERENCE_THRESHOLD}")
    print(f"  target        : {baseline.name}")
    print(f"  propagation   : CPU oscillation -> EM field -> ground "
          f"wire -> Earth-ionosphere cavity (ladder factor PHI^9 = "
          f"{RU.fp.chain_efficiency():.4f})")
    print(f"  fusion side   : Schumann mode {args.mode} "
          f"({mode['freq_hz']} Hz), CPU drive {args.drive}, "
          f"delivered amplitude "
          f"{RU.fp.delivered_amplitude(args.drive) * mode['rel_amp']:.4f}")
    print(f"  inherence     : shield {sim.i_shield:.4f} vs plasma "
          f"{sim.i_plasma:.3e} (ratio {sim.ratio:.6f})")
    print(f"  target C0     : {baseline.c0:.3f} (threshold "
          f"{RU.fp.COHERENCE_THRESHOLD}, husk band < "
          f"{RU.fp.HUSK_THRESHOLD})")
    print(f"  firearms side : the combined method (the four "
          f"Stillpoint methods composed), {len(corpus)}-case "
          f"corpus, drive {RF.DRIVE:g}, premises mode 1 — one case "
          f"engaged at every status interval")
    print("  running — Ctrl-C to stop", flush=True)

    state = None
    engaged = 0
    last_case = None
    while _running and (args.steps == 0
                        or sim.step_index < args.steps):
        state = sim.step()
        if sim.step_index % args.status_every == 0:
            print(f"  step {sim.step_index:>7}  t={state['t_s']:.4g} s  "
                  f"delivered field {state['shield_field']:.4f}  "
                  f"target coherence {state['coherence']:.4f}  "
                  f"T {state['t_kev']:.3f} keV  "
                  f"P_out {state['p_out_w'] / 1e6:.4g} MW",
                  flush=True)
            case = corpus[engaged % len(corpus)]
            r = RF.run_sim(case, "combined", 1)
            engaged += 1
            last_case = (case, r)
            print(f"  engaged {case['case_id']} {case['name']} — "
                  f"combined method, mode 1, drive {RF.DRIVE:g}: "
                  f"{r['status']} ({r['grade']}), retained threat "
                  f"{r['threat_frac']:.4f}, packet coherence min "
                  f"{r['min_coherence']:.4f}", flush=True)

    if state is not None:
        tail = (f"; {engaged} firearms cases engaged"
                if last_case is None else
                f"; {engaged} firearms cases engaged, last: "
                f"{last_case[0]['case_id']} "
                f"{last_case[1]['status']}")
        print(f"combined shield daemon stopped cleanly at step "
              f"{sim.step_index}: target coherence "
              f"{state['coherence']:.4f}, delivered field "
              f"{state['shield_field']:.4f}{tail}")
    else:
        print("combined shield daemon stopped before the first step")
    return 0


if __name__ == "__main__":
    sys.exit(main())
