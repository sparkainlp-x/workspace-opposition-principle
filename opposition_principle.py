# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""
Opposition principle test.

Jean's principle (2026-12-01): "Every choice that exists must have its
opposite in every aspect of reality to exist."

Formalization:
- A "choice" in one aspect is a binary variable X in {0, 1} with
  probabilities p and 1-p.
- Its existence as a choice is measured by Shannon entropy
  H(X) = -p*log2(p) - (1-p)*log2(1-p), in bits.
  H > 0  -> a real choice (uncertainty, information, a distinction).
  H = 0  -> no choice (certainty; the outcome is fixed, not chosen).
- The "opposite" of a choice is the alternative outcome (1-p).
  Removing the opposite means forcing p = 0 or p = 1.

Aspects (from Jean's work):
  1. phase       -- yin-yang membranes: two phase states
  2. memory     -- membrane: two stored patterns
  3. observation-- awareness factor: two measurement outcomes

Question tested: does removing the opposite in ONE aspect collapse the
choice in the OTHER aspects too?
  Case A (independent aspects): only the affected aspect collapses.
    -> the principle is aspect-local, NOT "in every aspect".
  Case B (coupled aspects, one shared underlying state): all collapse.
    -> the principle holds as stated: the opposite must exist in
       every aspect for the choice to exist at all.

Deterministic, no randomness. Thresholds frozen before measuring:
  A choice "exists" iff H > 0 (strictly, H > 1e-12 to avoid float noise).
"""

import math

EPS = 1e-12


def entropy(p):
    """Shannon entropy (bits) of a binary variable with P(X=0) = p."""
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p)


def exists(h):
    return h > EPS


def report(tag, hs):
    print(f"--- {tag} ---")
    for name, h in hs.items():
        print(f"  {name:12s} H = {h:.6f} bits  choice exists: {exists(h)}")
    print(f"  all choices exist: {all(exists(h) for h in hs.values())}")
    print()


ASPECTS = ["phase", "memory", "observation"]

# Baseline: opposite present in every aspect (fair binary choice, p = 0.5).
print("PRINCIPLE: a choice exists only if its opposite exists, in every aspect.")
print()
baseline = {a: entropy(0.5) for a in ASPECTS}
report("Baseline: opposite present in all aspects (p = 0.5)", baseline)

# Opposite removed in ONE aspect only (p forced to 1.0 in that aspect).
for victim in ASPECTS:
    hs = {a: (entropy(1.0) if a == victim else entropy(0.5)) for a in ASPECTS}
    report(f"Case A (independent): opposite removed in {victim} only", hs)

# Case B: aspects fully coupled through one shared underlying binary state.
# The shared state S in {0,1} with P(S=0) = q drives every aspect, so each
# aspect's choice is the same choice seen from a different angle.
# Removing the opposite means forcing q = 1.0 (S fixed), which fixes all.
print("Case B (coupled): one shared underlying state S drives all aspects.")
for q, tag in [(0.5, "opposite present (q = 0.5)"),
               (1.0, "opposite removed (q forced to 1.0)")]:
    hs = {a: entropy(q) for a in ASPECTS}
    report(f"Case B: {tag}", hs)

# Asymmetric / biased choice: opposite present but rare (p = 0.99).
# The choice still exists (H > 0), just weakly. Shows existence is about
# the opposite being possible at all, not about it being likely.
print("Bias check: opposite present but rare.")
for p, tag in [(0.9, "p = 0.9"), (0.99, "p = 0.99"), (0.999, "p = 0.999")]:
    hs = {a: entropy(p) for a in ASPECTS}
    report(f"Opposite rare: {tag}", hs)

# Summary verdict
print("VERDICT")
print("  With the opposite present (p in (0,1)), H > 0 in every aspect:")
print("    the choice exists and carries information.")
print("  With the opposite removed (p = 0 or 1), H = 0 exactly:")
print("    the choice does not exist as a choice; it is a certainty.")
print("  Case A (independent aspects): removing the opposite in one aspect")
print("    collapses only that aspect; the choice survives elsewhere.")
print("  Case B (coupled aspects, one shared state): removing the opposite")
print("    in one aspect collapses the choice in ALL aspects.")
print("  So the principle as stated ('in every aspect') holds exactly when")
print("  the aspects are coupled through one shared reality, and is")
print("  aspect-local when they are independent.")
