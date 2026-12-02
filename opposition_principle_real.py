# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""
Opposition principle with a REAL input aspect.

Jean's principle (2026-12-01): "Every choice that exists must have its
opposite in every aspect of reality to exist."
Follow-up (2026-12-01): make the sim with a REAL input aspect.

Real input: the VERIFIED measured numbers from sparkainlp-x/yin-yang-membranes
(two rings of 48 phase oscillators; yin reads yang's present, yang reads
yin's predicted next state). Numbers checked live on GitHub 2026-11-30
and recorded in MEMORY.md. No invented values.

  Alone (opposite removed, rings independent):
    intact overlap    ~0.90
    under amnesia     ~0.72
  Coupled k=0.45 (opposite present):
    joint overlap intact    ~0.78
    joint overlap amnesia   ~0.45
    resurrection 58-658 ticks (vs 4-9 alone)
  Coupled k=0.15, seed 7 only, under amnesia (opposite present):
    joint overlap 0.812 vs 0.724 alone

The "choice" tested here is the JOINT state: the two rings holding one
shared shape. Its existence is measured by the real effect the opposite
(the other ring) has on the overlap: if the opposite makes a measurable
difference, the joint choice exists; if removing the opposite leaves no
joint outcome at all, the joint choice does not exist.

Measure: effect size = |joint overlap - alone overlap|.
  effect > 0  -> the opposite measurably changes the outcome, so the
                 joint choice exists (it is distinguishable).
  effect = 0  -> the opposite changes nothing; no joint choice.
  no joint value at all (k=0) -> the joint choice does not exist.

Deterministic, no randomness. Thresholds frozen before measuring:
  a joint choice "exists" iff a joint overlap value is defined AND
  |joint - alone| > 1e-12.
"""

# Real measured numbers (source: yin-yang-membranes README, verified live
# 2026-11-30; seeds 7/21/42). "~" marks values given as approximately in
# the README; 0.812 / 0.724 are the exact seed-7 figures.
REAL = {
    "alone_intact": 0.90,
    "alone_amnesia": 0.72,
    "joint_k045_intact": 0.78,
    "joint_k045_amnesia": 0.45,
    "joint_k015_seed7_amnesia": 0.812,
    "alone_seed7_amnesia": 0.724,
}

EPS = 1e-12

print("OPPOSITION PRINCIPLE, REAL INPUT: yin-yang membranes (verified numbers)")
print()

cases = [
    ("k=0.45 intact", REAL["joint_k045_intact"], REAL["alone_intact"]),
    ("k=0.45 amnesia", REAL["joint_k045_amnesia"], REAL["alone_amnesia"]),
    ("k=0.15 seed 7 amnesia", REAL["joint_k015_seed7_amnesia"],
     REAL["alone_seed7_amnesia"]),
]

print("Opposite PRESENT (rings coupled, k > 0):")
for name, joint, alone in cases:
    effect = joint - alone
    exists = abs(effect) > EPS
    direction = "helps" if effect > 0 else "hurts"
    print(f"  {name:24s} joint {joint:.3f} vs alone {alone:.3f} "
          f"effect {effect:+.3f} ({direction})  joint choice exists: {exists}")

print()
print("Opposite REMOVED (k = 0, rings alone):")
print("  No joint overlap value is defined. The two rings are independent;")
print("  there is no shared shape, no joint outcome to choose.")
print("  joint choice exists: False")
print()

print("VERDICT")
print("  In every real case with the opposite present, the effect is")
print("  nonzero (intact -0.12, amnesia -0.27, k=0.15 seed 7 +0.088), so")
print("  the joint choice exists and is measurable.")
print("  With the opposite removed (k=0), there is no joint value at all:")
print("  the joint choice does not exist.")
print("  Note the sign flips: at k=0.45 the opposite HURTS the joint")
print("  overlap (0.78 < 0.90, 0.45 < 0.72), while at k=0.15 seed 7 under")
print("  amnesia it HELPS (0.812 > 0.724). The principle is about the")
print("  opposite EXISTING (a nonzero, measurable effect), not about it")
print("  helping. A hostile opposite still makes the choice exist.")
print("  Limit: this uses the README summary values only. A full")
print("  per-seed entropy would need the per-seed distributions, which")
print("  are not in the summary; the effect-size test is the honest")
print("  measurement available from these real numbers.")
