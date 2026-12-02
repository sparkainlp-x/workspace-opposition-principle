# Opposition principle — measured results

Jean's principle (2026-12-01): "Every choice that exists must have its
opposite in every aspect of reality to exist."

## Method
- A "choice" in one aspect = a binary variable with probabilities p, 1-p.
- Existence as a choice measured by Shannon entropy H (bits).
  H > 0 -> real choice (uncertainty, information). H = 0 -> no choice
  (certainty; the outcome is fixed, not chosen).
- The "opposite" is the alternative outcome. Removing it = forcing p = 0 or 1.
- Aspects: phase (yin-yang membranes), memory (membrane), observation
  (awareness factor).
- Deterministic, no randomness. Threshold frozen before measuring:
  a choice "exists" iff H > 1e-12.

## Measured results
- Baseline (opposite present, p = 0.5): H = 1.000000 bits in phase,
  memory, observation. Choice exists in all aspects.
- Case A (independent aspects), opposite removed in one aspect only:
  that aspect H = 0.000000 (choice gone); the other two stay at
  1.000000 bits (choice survives there).
- Case B (coupled aspects, one shared underlying state), opposite removed:
  H = 0.000000 in ALL aspects. The choice collapses everywhere.
- Bias check (opposite present but rare): p = 0.9 -> H = 0.468996;
  p = 0.99 -> H = 0.080793; p = 0.999 -> H = 0.011408. The choice
  still exists (H > 0). Existence is about the opposite being possible
  at all, not about it being likely.

## Verdict
The principle as stated ("in every aspect") holds exactly when the aspects
are coupled through one shared reality, and is aspect-local when they are
independent. In Jean's coupled systems (yin-yang two rings sharing a state,
opposing observer / calibrator pair), removing the opposite kills the
choice everywhere. In independent aspects, only the affected aspect loses
its choice.

## Files
- opposition_principle.py (deterministic, re-runs identically)
- raw_output.txt
- results_summary.md (this file)

---

## Real-input follow-up (2026-12-01)
Input aspect: REAL measured numbers from sparkainlp-x/yin-yang-membranes
(verified live on GitHub 2026-11-30). The joint state (two rings holding
one shared shape) is the choice; the other ring is the opposite.
Measure: effect size = |joint overlap - alone overlap|.

- k=0.45 intact: joint 0.780 vs alone 0.900, effect -0.120 (hurts).
  Joint choice exists: True.
- k=0.45 amnesia: joint 0.450 vs alone 0.720, effect -0.270 (hurts).
  Joint choice exists: True.
- k=0.15 seed 7 amnesia: joint 0.812 vs alone 0.724, effect +0.088 (helps).
  Joint choice exists: True.
- k=0 (opposite removed, rings alone): no joint overlap value is defined.
  Joint choice exists: False.

Finding: the sign flips — at k=0.45 the opposite HURTS the joint overlap,
at k=0.15 seed 7 under amnesia it HELPS. The principle is about the
opposite EXISTING (a nonzero, measurable effect), not about it helping.
A hostile opposite still makes the choice exist.

Limit: uses the README summary values only. A full per-seed entropy would
need the per-seed distributions, which are not in the summary.
