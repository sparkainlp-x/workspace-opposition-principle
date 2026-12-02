<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
<!-- SPDX-License-Identifier: AGPL-3.0-only -->

# Opposition Principle

**Jean-François Brisson (Spark AI NLP), 2026-12-01.**

> "Every choice that exists must have its opposite in every aspect of
> reality to exist."

## The principle

A choice exists only if its opposite exists. Remove the opposite, and the
choice collapses into a certainty — no distinction, no information, no
choice. The "in every aspect" part holds exactly when the aspects are
coupled through one shared reality; when aspects are independent, only
the affected aspect loses its choice.

## Play the game

**Opposition** — keep the choice alive across 10 rounds. Feed the losing
side to keep the opposite possible, in Coupled mode (one shared state; one
collapse kills Phase, Memory and Observation at once) and Independent mode
(aspects die one by one). Built on the measured numbers above.

Play it here: https://muse.ai/s/opposition-xmf6xgxqdxl1rxrxm/jZD4USEirrOinXpLf556Igvfe3f7viU2QC-JNOooZvE

The standalone game file is `opposition.html` in this repo.

## What is measured here

Two deterministic simulations (classical, no quantum hardware, no
consciousness claimed):

1. **`opposition_principle.py`** — the abstract test. A choice in one
   aspect is a binary variable; its existence is measured by Shannon
   entropy H (bits). Opposite present (p = 0.5): H = 1.000000 in phase,
   memory, and observation. Opposite removed (p = 0 or 1): H = 0 exactly.
   Opposite present but rare (p = 0.999): H = 0.011408 > 0 — existence
   needs the opposite to be possible, not likely. Coupled aspects (one
   shared state): removing the opposite collapses the choice in ALL
   aspects. Independent aspects: only the affected aspect collapses.

2. **`opposition_principle_real.py`** — the same principle with a real
   input aspect: the verified measured numbers from
   [yin-yang-membranes](https://github.com/sparkainlp-x/yin-yang-membranes)
   (two rings of 48 phase oscillators). The joint state of the two rings
   is the choice; the other ring is the opposite. Effect = |joint − alone|:
   κ=0.45 intact −0.120, κ=0.45 amnesia −0.270, κ=0.15 seed 7 amnesia
   +0.088. The joint choice exists in all three real cases. At κ=0
   (opposite removed) no joint value is defined — the joint choice does
   not exist. Note the sign flips: at κ=0.45 the opposite *hurts* the
   joint overlap, at κ=0.15 seed 7 it *helps*. The principle is about the
   opposite *existing* (a nonzero, measurable effect), not about it
   helping. A hostile opposite still makes the choice exist.

## Files

| File | What it is |
|---|---|
| `opposition.html` | The standalone Opposition game (playable in a browser) |
| `opposition_principle.py` | Abstract test (entropy, coupled vs independent aspects) |
| `opposition_principle_real.py` | Real-input test (yin-yang membrane numbers) |
| `results_summary.md` | Measured results for both tests |
| `raw_output.txt` | Raw output of the abstract test |
| `raw_output_real.txt` | Raw output of the real-input test |
| `LICENSE` | GNU Affero General Public License v3.0 |

## Honest limits

- These are classical toy simulations. They measure the *structure* of
  choice and opposition, not consciousness, not experience, and not
  quantum mechanics.
- The real-input test uses the README summary values from
  yin-yang-membranes only. A full per-seed entropy would need the
  per-seed distributions, which are not in the summary; the effect-size
  test is the honest measurement available from those real numbers.
- Thresholds were frozen before measuring: a choice "exists" iff
  H > 1e-12 (abstract test) or the effect is nonzero (real-input test).
- Both scripts are deterministic and re-run identically.

## Licence

GNU Affero General Public License v3.0 only. See `LICENSE`.

Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP).
