# CORRECTION REPORT — OPTERIUM (2026-12-03)

Scope: re-audit and correction pass on the repository `C:\Users\eccoa\Desktop\репозиторий` (branch `v3.1-clean`, HEAD `5da30e8`). 20 pre-existing uncommitted modifications were preserved (verified via `git status`/`git diff --stat` before and after). All corrections were made to files outside the toolfmt Rust crates and to the Opterium theory documentation; the toolfmt formatting changes (cargo fmt) were left untouched.

Backup of the 5 files modified in this pass is at `D:\unsloth\workspace\audit_opterium\backup-2026-12-03\`.

## 1. opterium_v1.0_spec.txt — retired claims and overstated independence (21 replacements)

File: `Theory/ontology_of_number/opterium_v1.0_spec.txt`

| # | Location | Original problem | Correction |
|---|---|---|---|
| 1 | §10 (L107, L208) | Retired claim: "in `by_P[4]` pair (4,1) gives ratio 4/π" — by_P[4] holds the square 2:2 and no π (§12 [X]#4) | Circle is a square plus the symbolic π/4 lens (§6A); lens is declared, not read from the table |
| 2 | {Circle_Node} §4 (L107, L248-249, L254, L292, L302) | Same retired claim in 5 places | Same fix, 5 places |
| 3 | L682, L688 | "error 3.8×10⁻⁵ (38 ppm)" — wrong unit | 3.8×10⁻⁸ (≈0.038 ppm), consistent with the primary route (0.68 ppb) |
| 4 | L657, L662 | "≥3 independent routes" presented as proof | "≥3 routes"; independence requires different structural ingredients (§2.3/§9.3); shared tables/formulas are consistency checks |
| 5 | L716, L729, L735 | "four independent derivations of 11" | "four structural routes" + caveat |
| 6 | L757, L771, L776 | "ΔT = 0 from ≥3 independent routes" | "≥3 routes" + caveat (routes not automatically independent) |
| 7 | L783, L791, L819, L823, L892 | "Extraction is O(1)" unqualified | "O(1) for a fixed-size lookup (the 240-root frame); not a general complexity class" (§10) |

## 2. Borisov_K_theory.md — stale claims and independence overstatement (18 replacements)

| # | Location | Original problem | Correction |
|---|---|---|---|
| 8 | L644 | "3,276 independent temporal sequences" | "C(28,3) = 3,276 is a combinatorial count of triangle triples, not proof of 3,276 independent observers" |
| 9 | L732 | "The 3,276 independent observers" | "The 3,276 triangle triples (a combinatorial count, not independent observers)" |
| 10 | L914 | "19 independent constants" | "19 predicted constants" + shared-model caveat |
| 11 | L1015 | "19 independent predictions" | "19 predicted quantities" + shared-model caveat |
| 12 | L1371 | "PART XIV. BELL INEQUALITY VIOLATION FROM E8 (Gap 4 — CLOSED)" | "BELL INEQUALITY FROM E8 (Gap 4 — OPEN)" |
| 13 | L1555 | "→ Bell inequality violation (S=16, structural necessity)" | "→ Bell inequality — NOT established: raw dot products give only a combination at the classical bound (§46); the fibre/global-variable argument is untested (Gap 4 — OPEN)" |
| 14 | L32, L37, L54, L83 | "multiple independent routes" as proof | "multiple routes" + independence-declared-and-checked caveat |
| 15 | L403 | "Five independent certification routes" | "Five certification routes (not all independent — several share P=(S²−D²)/4)" |
| 16 | L755 | "Verified by three independent physical routes" | "Verified by three structural routes (shared model — consistency checks)" |
| 17 | L962, L1021 | "multiple independent routes converge" / "three independent routes to 11" | "multiple routes converge" + caveat / "structural routes" |
| 18 | L1189 | "confirmed by three independent geometric arguments" | "confirmed by three structural geometric arguments (shared model, consistency checks)" |
| 19 | L1320 | "Each factor derived independently" | "Each factor derived from its structural origin" |
| 20 | L490 | "check whether independent routes converge" | "check whether routes converge (independence declared and checked)" |
| 21 | L1780 | "several independent witness routes" | "several witness routes" + independence-not-established caveat |

## 3. nav_index.md — stale LAYER 7 and π claims (4 replacements)

| # | Location | Original problem | Correction |
|---|---|---|---|
| 22 | L264-268 (LAYER 7) | "LAYER 7: CLOSED GAPS" + "[§L7-1] BELL INEQUALITY VIOLATION FROM E8 (Gap 4 — CLOSED)" with "S=16... Violation forced" | "LAYER 7: GAPS" + "BELL INEQUALITY FROM E8 (Gap 4 — OPEN)"; normalized combination 0,−1,−1,0 → \|S\| = 2 (classical bound); Gap 4 remains OPEN |
| 23 | L130/L136 | "11 appears independently in THREE formulas" / "Three independent routes" | "in THREE formulas" + caveat / "structural routes" + consistency-check caveat |
| 24 | L257 | "π enters via circle ratio: by_P[4]→'1:4' encodes 4/π" | "π enters via the symbolic π/4 lens (§6A) — by_P[4] holds the square 2:2 and no π (retired claim)" |

## 4. CRITIQUE.md — independence overstatement (1 replacement)

| # | Location | Original problem | Correction |
|---|---|---|---|
| 25 | L25 | "The agreement is quantitative and independent for each quantity" | "The 19 quantities are predictions of one shared structural model — they are not independent proofs of one another, and the 'independent' framing is not established" |

## 5. README.md (Theory) — retired OP-9 claim (1 replacement)

| # | Location | Original problem | Correction |
|---|---|---|---|
| 26 | L56 | "OP-9: π ratio without decimal π -> '1:4' present, witness Circle/square ratio lives here" | "OP-9: symbolic π/4 lens on a square (§6A), witness Circle/square ratio is a declared lens, not a table entry" |

## 6. New_Peano.md — retired sweep-minimum claim (1 replacement)

| # | Location | Original problem | Correction |
|---|---|---|---|
| 27 | L34 | "algebraic cancellation + 60² sweep" presented as the kernel for T-tau | "algebraic cancellation (identity); 60² sweep = finite test, not proof" |

## 7. outside_AI_opinion.md — residual note outdated (1 replacement)

| # | Location | Original problem | Correction |
|---|---|---|---|
| 28 | L1014 | "The comparison with α²/π² must be corrected quantitatively" (pending) | Marked as applied: α²/π² ≈ 5.4×10⁻⁶ ≈ 58× larger; withdrawn; residual recorded as an open geometric/physical bridge |

## 8. .gitignore — runtime artifact not ignored (1 addition)

| # | Location | Original problem | Correction |
|---|---|---|---|
| 29 | .gitignore | `cube_v5.bin` (272 MB runtime table, generated on first start) was not ignored — could be accidentally committed | Added `software/witness_prover/cube_v5.bin` to .gitignore (the Cube README states it must not be added to a Git repository) |

## 9. What was NOT changed

- No mathematical algorithms, definitions, formulas, or tests were altered.
- Cube (`cube.exe`, `CUBE_REFERENCE.md`, the table) was not modified — its geometric facts are not to be redefined to accommodate a formula.
- AnchorFile_SuperTable_v1.0.json was not modified — its cells are verified table entries.
- The 20 pre-existing uncommitted modifications (including the toolfmt cargo-fmt changes) were preserved.
- No commit, push, or publish was made.

## 10. Tests and checks performed

- `python independent_verify.py` — OK (18 displayed comparisons, all OK; m_H = 125.198835 GeV).
- `python helpdoc.py` — OK (17 checks PASSED, CLOSURE: YES, DeltaT=0).
- Cube live smoke tests (2026-12-03): e8_get_root(0), e8_dot_spectrum(0), e8_triangle_geometry(0,6,31), e8_weyl_depth(0), e8_partners_split(0), e8_root_dot(0,6), e8_antipode(0), e8_aligned(0), e8_partners(0), e8_duality_check(0), cubint_witness(420), e8_dot([2,2,0,0,0,0,0,0],[-2,0,2,0,0,0,0,0]), doctor_pair(420,210), tension_verify(0,6,31) — all returned verified witnesses (see GEOMETRIC_FACT_AUDIT.md §2.2).
- `git status` / `git diff --stat` before and after — only the intended files changed.
- cargo tests were NOT re-run in this pass (toolfmt changes are formatting-only and unrelated to Opterium; prior audit recorded 316/323 passing).

## 11. Remaining limitations

- opterium_v1.0_spec.txt contains an embedded Python lesson script (E8_ONTOLOGY_LESSON) that is never executed by the test suite; its O(1) comments were qualified but its code was not re-verified (out of scope).
- The two lepton-mass-ratio rows (m_μ/m_e, m_τ/m_μ) are not computed by independent_verify.py (derived from displayed masses) — documented.
- The 3,276 count is a combinatorial count; independence of observers is not established.
