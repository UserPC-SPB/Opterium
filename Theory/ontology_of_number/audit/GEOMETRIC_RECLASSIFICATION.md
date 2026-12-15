# GEOMETRIC RECLASSIFICATION — Cube-First Correction (2026-12-03)

Governing principle (critical methodological correction): **Cube is the geometric
instrument.** Its geometric structures, addresses, relations and witnesses are the
primary basis for investigating the geometry. Python arithmetic must not independently
reconstruct, establish, validate, or confirm geometric facts. Numerical agreement between
Python calculations and Cube outputs establishes only a match between numerical
representations — it does NOT establish geometric identity, geometric validity, or an
ontological transition.

## 1. Reclassification of the invalid verification method

The following work from the previous reports (GEOMETRIC_RECONSTRUCTION.md,
GEOMETRIC_FACT_AUDIT.md, CORRECTION_REPORT.md, helpdoc.py, independent_verify.py,
nav_index.md, Borisov_K_theory.md, opterium_v1.0_spec.txt) must NOT be presented as
independent geometric verification:

| # | Previous claim | Reclassification |
|---|---|---|
| 1 | Independently calculated E8 root counts and partitions (112 D8 + 128 spinor = 240, from generate_e8_roots) | Descriptive arithmetic check. The geometric authority: Cube's live witnesses (e8_get_root, e8_spectrum_check) and the external source §7.1/§7.3. |
| 2 | Independently calculated dot-product spectra (prove_e8 ROUTE B, from generated roots) | Descriptive arithmetic check. The geometric authority: Cube's live witnesses (e8_dot_spectrum, e8_spectrum_check — identical for any root, sum 240, is_uniform true). |
| 3 | Independently enumerated root pairs and triangles (13440 ordered pairs, 2240 tunnels, from Python) | Descriptive arithmetic check. The geometric authority: Cube's live witnesses (e8_triangle_geometry, e8_duality_check, e8_root_dot) and the external source §7.6 [E]. |
| 4 | Independently calculated triangle incidence counts (28 per root, 2240 total) | Descriptive arithmetic check. The geometric authority: Cube's canonical statement ("Total 2240, 28 per root") and e8_partners/e8_partners_split live witnesses (56 partners = 24 D8 + 32 spinor for root 0; 28 D8 + 28 spinor for root 112). |
| 5 | Independently calculated Weyl graph properties (depth 0/1/2, diameter 2, from Python) | Descriptive arithmetic check. The geometric authority: Cube's live witness e8_weyl_depth (depth0:1, depth1:112, depth2:127, diameter:2, weyl_order:696729600 — identical for roots 0, 112, 229). |
| 6 | Arithmetic verification of halving and residual relations (H(S), floor(S²/4), D=−1 residual) | Descriptive arithmetic check. The geometric authority: Cube's live witnesses (tension_verify cell facts: (5,5) → S=10, P=25, D=0; (4,5) → S=9, P=20, \|D\|=1, verified true) and the external source §22. |
| 7 | Arithmetic verification of coordinate identities (4P=S²−D², tau=0) | Descriptive arithmetic check. The geometric authority: Cube's live witnesses (symbolic_invariants → tau_invariant; tension_verify → verified true, max_tau 0) and the external source §2.3 [I]. |

The underlying geometric questions are NOT discarded — they are reinvestigated via Cube.

## 2. Live Cube witnesses recorded (fresh probes, 2026-12-03)

All retrieved through the MCP stdio protocol (cube.exe, v5.0.0), persistent process:

- e8_get_root(0) → [2, 2, 0, 0, 0, 0, 0, 0] (D8)
- e8_get_root(1) → [2, -2, 0, 0, 0, 0, 0, 0] (D8)
- e8_get_root(6) → [-2, 0, 2, 0, 0, 0, 0, 0] (D8)
- e8_get_root(31) → [0, -2, -2, 0, 0, 0, 0, 0] (D8)
- e8_get_root(112) → [1, 1, 1, 1, 1, 1, 1, 1] (spinor)
- e8_get_root(121) → [1, -1, 1, -1, 1, 1, 1, 1] (spinor, 2 minus signs, even)
- e8_get_root(229) → [-1, 1, -1, -1, 1, -1, -1, -1] (spinor, 6 minus signs, even)
- e8_get_root(239) → [-1, -1, -1, -1, -1, -1, -1, -1] (spinor, 8 minus signs, even)
- e8_root_dot(0,6) → -4; e8_root_dot(0,31) → -4; e8_root_dot(0,112) → 4; e8_root_dot(0,229) → 0; e8_root_dot(229,0) → 0; e8_root_dot(121,112) → 4
- e8_dot_spectrum → {-8: 1, -4: 56, 0: 126, 4: 56, 8: 1} (sum 240)
- e8_spectrum_check → sum 240, is_uniform true, sample_size 240
- e8_weyl_depth(0) → {depth0: 1, depth1: 112, depth2: 127, diameter: 2, weyl_order: 696729600}
- e8_weyl_depth(112) → identical; e8_weyl_depth(229) → identical
- e8_duality_check(0) → checked 56, all_ok true
- e8_triangle_geometry(0,6,31) → dots -4/-4/-4, side2 24, median2 18, ratio_x1000 750, closure_ok true
- e8_triangle_geometry(0,31,6) → identical (symmetric)
- e8_distance_matrix([0,6]) → [[0, 24], [24, 0]]
- e8_partners(0) → 56 roots (24 D8 + 32 spinor)
- e8_aligned(0) → 56 roots (24 D8 + 32 spinor)
- e8_antipode(0) → 3
- e8_partners_split(0) → D8: 24 (6,7,10,...,50,51), spinor: 32 (113,141...155,211...225,239)
- e8_partners_split(112) → D8: 28 (3,7,11,...,111), spinor: 28 (211...238)
- tension_verify(5,5) → verified true; cell S=10, P=25, D=0 (even halving, bilateral balance)
- tension_verify(4,5) → verified true; cell S=9, P=20, |D|=1 (odd halving, irreducible residual)
- tension_verify(7,3) → verified true; cell S=10, P=21, D=4
- symbolic_invariants → coord_symmetry, tau_invariant, e8_self_dot (8)
- cubint_witness(420) → {mantissa: 42, debt: 1, orientation: 0, value: "42e1"}

## 3. Discrepancy found and corrected

**Weyl graph depth distribution.** The repo (Borisov_K_theory.md §8.2) claimed
"Depth 0: 1 root; Depth 1: 57 roots; Depth 2: 182 roots" — inconsistent with the live
Cube witness (depth1: 112, depth2: 127) and with the external source §16.2 (degree 112).
Corrected to depth1: 112 (56 partners + 56 aligned), depth2: 127 (126 neutral + 1 antipode),
diameter 2. The 57/182 distribution is withdrawn.

## 4. Corrections made to the repository (2026-12-03)

- **Borisov_K_theory.md §8.2**: Weyl graph depth fixed; "Verified for all 2,240 triangles"
  and "Verified for all 240 roots" reclassified as descriptive arithmetic checks; Cube
  witnesses cited; 28-per-root incidence marked as Cube/canonical-stated.
- **nav_index.md**: L2-1 (root count), L2-2 (dot spectrum), L2-3 (triangle invariants)
  reclassified — Cube witnesses cited, arithmetic marked as descriptive check.
- **helpdoc.py**: docstring, prove_e8 docstring, prove_tau docstring + consequence line,
  run_full_proof header — reclassified as descriptive arithmetic checks; geometric
  authority pointed to Cube's live witnesses. Compiles OK; run output verified.
- **opterium_v1.0_spec.txt**: E8 generation claims (2 occurrences) reclassified as
  descriptive arithmetic check; triangle verification claims (2 occurrences) reclassified
  with Cube witness cited.
- ** independent_verify.py**: no root-generation or arithmetic-verification of geometric
  facts in this file; the docstring is unchanged (it computes physical constants, not
  geometric structures).

## 5. What remains undone / limitations

- The reports (GEOMETRIC_RECONSTRUCTION.md, GEOMETRIC_FACT_AUDIT.md) present [E]
  exhaustive-enumeration facts (2240 tunnels, 1120 planes, 626640 plane-pair classifications,
  13440 ordered pairs, E8 root counts, plane map) as [E] — these are Cube/canonical-stated
  and external-source [E] claims, not independent Python enumerations. They should be read
  as stated-by-Cube/source facts, not as Python-verified enumerations. This report is the
  reclassification record.
- Borisov_K_theory.md §8.2 still contains "Verified for Pt3(−5,2,−3)" (line ~502) and
  "All numerical claims in this document have been verified computationally" (line ~100) —
  these are descriptive-arithmetic framings; the geometric authority is Cube.
- No new commit, push, or publish was made. The 20 pre-existing uncommitted modifications
  (toolfmt cargo-fmt changes etc.) are preserved.
