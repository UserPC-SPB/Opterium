# TWELVE ISSUES — CUBE-FIRST VERIFICATION

Date: 2026-12-03. Repository: `C:\Users\eccoa\Desktop\репозиторий` (branch v3.1-clean).
Governing principle: **Cube is the geometric instrument.** Cube witnesses are primary;
conventional algebra diagnoses proposed representations but never overrides Cube.
Evidence classes: [I] proven identity, [E] exhaustive finite-domain result, [F] finite
sample/empirical, [S] specified not verified, [X] retired, [U] undefined.

---

## Issue 1 — Multiplication formula and zero divisors (§13.1, §13.2)

**Current source statement:** §13.1: `(a,b)(c,d) = (ac − db, da + bc)`. §13.2: sedenion witness `L = e_1 + e_10 = (e_1, e_2)`, `R = e_5 + e_14 = (e_5, e_6)`, `L*R = 0` under `(a,b)(c,d) = (ac − d*b, da + bc*)` (conjugation `*`).

**Cube tools:** NONE — Cube has no sedenion/octonion multiplication operation. This is stated explicitly; no sedenion witness can be produced from Cube.

**Raw diagnosis (conventional algebra, exact):** under §13.1, `(1,0)(0,1) = (0·1 − 0·0, 0·1 + 0·1) = (0,1)` and `(0,1)(1,0) = (0·1 − 0·1, 0·0 + 1·1) = (0,1)` — EQUAL (commutative) ✓. Under §13.1, `(e1+e2)(e1−e2) = (1,1)(1,−1) = (1·1 − (−1)·1, (−1)·1 + 1·1) = (2, 0)` — NOT zero. Under §13.2 (real conjugation = identity), the same computation gives `(2,0)`.

**Interpretation:** §13.1 (no conjugation) describes a DIFFERENT algebra, not the intended Cayley-Dickson construction. §13.2 (with conjugation `*`) is the correct Cayley-Dickson form. The sedenion witness `L*R = 0` is NOT Cube-verifiable — it is a specified claim [S].

**Claude's claim:** §13.1 produces an algebra with `e1e2 = e2e1` and `(e1+e2)(e1−e2) = 0`.

**Verdict: CONFIRMED ERROR.** The current claim (§13.1: `(a,b)(c,d) = (ac − db, da + bc)` as Cayley-Dickson) is WRONG — it is a different algebra (no conjugation), not the intended Cayley-Dickson construction. The commutativity claim (e1e2 = e2e1) is confirmed only for the specific e1,e2 instance (both give (0,1)); the zero-product claim (e1+e2)(e1−e2) = 0 FAILS under §13.1 — it gives (2,0), not 0. §13.1 and §13.2 are inconsistent (one has no conjugation, the other uses conjugation). The sedenion witness L*R = 0 is NOT Cube-verifiable (no sedenion operation). Independent verification by [AG17] + sealed [AG9] verdict: CONFIRMED ERROR.

**Correction:** no repository change (the multiplication convention lives in the read-only external source). The spec file's E8 generation claims were reclassified (descriptive arithmetic).

**Remaining uncertainty:** the exact Cayley-Dickson conjugation convention is ambiguous in the source (`d*b` vs `conj(d)*b`; `bc*` vs `b*c`). The sedenion zero-divisor witness is not Cube-verifiable.

---

## Issue 2 — Gram degeneracy and the origin of three-dimensional structure (§16.5, §24.6)

**Current source statement:** §16.5/§24.6: seed `r0=(2,2,0⁶)`, `r1=(−2,0,2,0⁵)`; closure `R = r0+r1 = (0,2,2,0⁵) = −r2`; Gram matrices `G_open = [[8,−4,4],[−4,8,4],[4,4,8]]` and `G_sym = [[8,−4,−4],[−4,8,−4],[−4,−4,8]]`; BFS marking: 125 grid points match the Gram formula.

**Cube tools and exact addresses:**
- `e8_dot([2,2,0,0,0,0,0,0], [-2,0,2,0,0,0,0,0])` → **−4**
- `e8_dot([2,2,0,0,0,0,0,0], [0,-2,-2,0,0,0,0,0])` → **−4**
- `e8_dot([-2,0,2,0,0,0,0,0], [0,-2,-2,0,0,0,0,0])` → **−4**
- `e8_triangle_geometry(0,6,31)` → dots −4/−4/−4, side² 24, closure_ok **true**
- `e8_distance_matrix([0,6,31])` → [[0,24,24],[24,0,24],[24,24,0]]
- `e8_weyl_depth(0)` → depth0:1, depth1:112, depth2:127, diameter 2
- Alternative triple: `e8_dot([2,2,0,0,0,0,0,0],[0,2,2,0,0,0,0,0])` → **+4**; `e8_dot([2,2,0,0,0,0,0,0],[2,0,2,0,0,0,0,0])` → **+4**; `e8_dot([0,2,2,0,0,0,0,0],[2,0,2,0,0,0,0,0])` → **+4**

**Diagnosis (exact arithmetic — algebraic check, not geometric witness):**
- G_sym det = 0, rank 2 ✓ (Cube witness: the three roots close, r0+r1+r2=0 — linear dependence)
- G_open det = 0, rank 2 ✓ (same three roots, open basis {r0,r1,R}; R = −r2)
- Alternative triple: det = 256, rank 3 — but its vector sum = (4,4,4) ≠ 0 (does NOT close) — it is NOT the intended construction.

**Interpretation:** The three roots {r0, r1, r2} are linearly dependent (closure r0+r1+r2=0) — that is the geometric fact; their Gram matrix is singular (rank 2). "Three-dimensionality emerges from closure" is a CONSTRUCTION, not a metric fact: the three named roots span an A2 plane in the 8D lattice (rank 2), not a 3D metric. The alternative triple (det 256) is a different geometric object (three non-closing vectors), not the intended construction.

**Claude's claim:** G_sym and G_open have det 0, rank 2; three roots in an A2 plane; "three-dimensionality emerges from closure" is incorrect; alternative triple (2,2,0),(0,2,2),(2,0,2) with det 256.

**Verdict: CONFIRMED QUALIFICATION REQUIRED.** The Gram degeneracy (det 0, rank 2) is CONFIRMED by Cube (closure dots −4, side² 24) + diagnosis. The "three roots in an A2 plane" is CONFIRMED (rank 2). The alternative triple (det 256, dots +4, non-closing) is a different object — NOT the intended construction. The "125 points match Gram formula" claim is UNRESOLVED — the mapping from points to Gram data is missing. Independent verification by [AG17] + sealed [AG9] verdict: CONFIRMED QUALIFICATION REQUIRED.

**Correction:** none to the repository (the repo has no Gram section). The 125-point BFS claim is classified UNRESOLVED in OPEN_BRIDGES.md.

**Remaining uncertainty:** the 125-point BFS mapping; the exact meaning of "three-dimensionality" (three named elements vs. rank-2 plane vs. 3D metric).

---

## Issue 3 — Sedenion zero-divisor classification (§13.3)

**Current source statement:** §13.3: coordinate family rule — any coord == 0 (excluding (0,0,0)) → 8sign; all coords ≠ 0 with two equal → 16sign; all coords distinct non-zero or (0,0,0) → none. Reference |D| histograms: REF_ZERO_DIVISOR_8SIGN = {0:42,1:12,2:10,3:8,4:6,5:4,6:2} (sum 84); REF_ZERO_DIVISOR_16SIGN = {0:138,1:244,2:178,3:116,4:88,5:52,6:24} (sum 840). Classifier: normalize L1=1, L1 distance, confident iff |d8−d16| > 0.05.

**Cube tools:** NONE — Cube has no sedenion/octonion multiplication operation. The 84/336/840 counts are NOT Cube-verifiable.

**Raw diagnosis:** 84 = 42+12+10+8+6+4+2 ✓ (8SIGN reference total); 840 = 138+244+178+116+88+52+24 ✓ (16SIGN reference total); tail {12,10,8,6,4,2} = the 8SIGN profile for D=1..6 ✓ (per-sign tail, not a "per sign" distribution). 84 left factors × 4 annihilators = 336 annihilator relations — internal arithmetic ✓ but NOT a Cube-witnessed count.

**Interpretation:** The coordinate family rule is a CHOSEN CLASSIFICATION CONVENTION — a definition, not a theorem. It is NOT a consequence of the Cayley-Dickson multiplication. The 8SIGN/16SIGN distinction is a classification convention; the histograms are [E] finite-enumeration reference profiles over the declared domain (84/840 elements).

**Claude's claim:** the 14 candidates `e_i ± e_(8+i)` are not zero divisors; `D = |i − m|` is challenged.

**Verdict: CLAUDE PARTIALLY CORRECT.** The classification rule is a chosen convention [S], not a theorem — Claude is right to challenge the "zero or two equal coordinates implies 8SIGN or 16SIGN" as a theorem. The 14 candidates are NOT Cube-verifiable (no sedenion tool); they cannot be confirmed or refuted from Cube. `D = |i − m|` is an unsupported label — the meaning of D in the classification is the sign-difference distribution bucket, not a distance between indices.

**Correction:** the classification rule is retained as [S] with explicit definition (it is already labeled [E/F] in the source; the rule itself is a convention). No repository change.

**Remaining uncertainty:** the 14 candidates; the 84/336/840 counts; the exact meaning of D.

---

## Issue 4 — Cache architecture and hardware claims (§17.2)

**Current source statement:** Tier 1 (L1d < 32 KB): HotSoA10 (30 KB) + 16×240 Query-E8 dot LUT (15.36 KB) + 2,240-tunnel table (6.72 KB) + 240-root decode table (1.92 KB). Tier 2 (L2 < 256 KB): CSR WEB index (11.5–12.8 KB for N=10; 12.2 MB for N=100 in L3). Hardware: Intel i5-8600K: 32 KB L1d, 256 KB L2, 12 MB L3.

**Cube tools:** NONE — cache architecture is not a Cube question.

**Raw diagnosis:**
- Tier 1 sum: 30 + 15.36 + 6.72 + 1.92 = **54.0 KB** ≈ 52.7 KiB — exceeds the 32 KB (32,768 B) L1d budget ✓ (Claude is correct).
- i5-8600K L3: **9 MB** (verified via Intel spec), NOT 12 MB ✓ (Claude is correct).
- CSR N=10: 11.5–12.8 KB for the divisor index — the exact divisor sets are not stated; not reproducible without the layout.
- N=100: 12.2 MB — exceeds 9 MB L3 (does NOT fit in L3).

**Interpretation:** The Tier 1 budget is a theoretical capacity calculation, not a measured residency. No measurement is recorded. The 12 MB L3 claim is wrong (9 MB).

**Claude's claim:** Tier 1 = 54.0 KB > 32 KB; i5-8600K L3 = 9 MB.

**Verdict: CONFIRMED ERROR.** Tier 1 exceeds L1d; the L3 spec is wrong (9 MB, not 12 MB). The CSR range and N=100 fit are unresolved (divisor sets unspecified).

**Correction:** audit report corrected (12 MB → 9 MB). The external source (read-only) retains the 12 MB claim — flagged in the report.

**Remaining uncertainty:** the exact divisor sets for the 11.5–12.8 KB range; the measured residency.

---

## Issue 5 — Zero-float KV-cache and rate-distortion claims (§17.3)

**Current source statement:** §17.3: Hadamard rotation + 8D blocks → B4 (N=4) + B7 quantize → SoA E8Block2B (8.0×) or E8Block3B (5.33×). Reported distortion: codebook 0.2765, k-means 0.2760, random 0.3148, power-of-two scale 0.3074, rate-distortion boundary 0.0625 at 2 bits per measurement.

**Cube tools:** NONE — KV-cache is not a Cube question.

**Raw diagnosis:** No code or data in the repository reproduces these values. The compression ratios (8.0×, 5.33×) are internally consistent with the format (root_idx u8 + exp_shift i8 = 2 B vs 16 B FP16 = 8.0×; root_idx u8 + mantissa u8 + debt i8 = 3 B vs 16 B FP16 = 5.33× ✓). The distortion values are [F] empirical claims with NO reproducible source.

**Interpretation:** The distortion values are finite-sample/empirical claims [F] with explicitly stated limitations. The 0.0625 rate-distortion boundary is NOT a universal bound — no source distribution, distortion measure, or coding assumption is stated. E8Block3B (mantissa + debt) improves magnitude resolution, not direction (shape) — the shape is carried by root_idx (u8), unchanged between E8Block2B and E8Block3B.

**Claude's claim:** distortion claims are challenged; 0.0625 not universal.

**Verdict: CONFIRMED QUALIFICATION REQUIRED.** The compression ratios are consistent; the distortion claims are [F] with limitations; 0.0625 is not a universal bound; no held-out attention/perplexity evaluation exists.

**Correction:** none (no code exists). The claims are preserved as [F] with limitations.

**Remaining uncertainty:** the error metric and normalization; the source distribution; the attention/perplexity evaluation.

---

## Issue 6 — Statistical claims and conditional mutual information (§15.3)

**Current source statement:** Decision 44/45: a channel enters DOCTOR_SELECT iff lift = (P(closed|true)/P(closed|false))×1000 > 1000 AND conditional MI I(correct; new | existing_basis) > 0 under train-only selection. Minimal basis {orbital, repeat, sup_phase}: 618–640/1000 top-1 (TinyStories), 719/1000 top-1 (10M). Anti-witnesses: direct (241), tunnel (316), aligned (396), two_back (369). Sup_phase fires 697–716/1000 true vs 0–1/1000 distractors (lift 604,000–1,174,105).

**Cube tools:** NONE — statistical claims are not Cube questions.

**Raw diagnosis:**
- CI at n=1000: p=0.7 → ±2.84 pp; p=0.618 → ±3.01 pp; p=0.719 → ±2.79 pp — approximately ±3 percentage points ✓ (Claude is correct).
- Paired vs unpaired: the 618–640 (TinyStories) and 719 (10M) are different datasets/splits — comparisons need paired testing on the same held-out split ✓ (Claude is correct).
- Lower 95% bound for 0–1 successes out of 1000: the distractor pool is UNSPECIFIED (0–1/1000 vs 1/1000) — the lift 604,000–1,174,105 is inconsistent unless the distractor pool is specified ✓ (Claude is correct).
- I(correct; new | basis) > 0: population conditional MI is NONNEGATIVE by definition — the criterion is INSUFFICIENT ✓ (Claude is correct). A positive finite-sample estimate does not establish predictive usefulness without a held-out predictive improvement test.

**Interpretation:** The statistical criterion is a finite-sample heuristic, not a proof of predictive usefulness. The reported counts (618–640, 719, 722) need paired comparison and a held-out validation procedure.

**Claude's claim:** confidence intervals, paired testing, lower-bound inconsistency, insufficient MI criterion.

**Verdict: CONFIRMED QUALIFICATION REQUIRED.** All four challenges are correct. The criterion is insufficient; the effect must survive a paired held-out validation procedure.

**Correction:** none to the repository (no statistical code exists). The claims are preserved as [F] with limitations.

**Remaining uncertainty:** the distractor pool; the estimator used for conditional MI; whether the effect survives held-out validation.

---

## Issue 7 — Halving, maximum product, and the golden ratio (§16.6, §22.7)

**Current source statement:** §22.1: H(S) = (⌊S/2⌋, ⌈S/2⌉). §22.2: H(S).P = ⌊S²/4⌋ (maximum product). §22.7: "the golden ratio φ as the attractor associated with iterative halving and the Farey mediant construction." Repo §27: "φ = (1+√5)/2 is the unique positive fixed point of x ↦ 1+1/x. The long-term limit of iterated halving ratios is φ."

**Cube tools and exact addresses:**
- `tension_verify(5,5)` → S=10, P=25, D=0 (even halving, bilateral balance)
- `tension_verify(4,5)` → S=9, P=20, |D|=1 (odd halving, irreducible residual)
- `tension_verify(9,10)` → S=19, P=90, |D|=1 (odd halving)
- `tension_verify(10,11)` → S=21, P=110, |D|=1 (odd halving)

**Raw diagnosis:**
- Maximum-product property: for even S, H(S)=(S/2,S/2), P=(S/2)²=⌊S²/4⌋ ✓. For odd S, H(S)=((S−1)/2,(S+1)/2), P=(S²−1)/4=⌊S²/4⌋ ✓. H(S) is the maximum-product integer split — CONFIRMED by Cube cell facts (verified true, max_tau 0) + exact arithmetic.
- Orbit of H: F(S)=⌊S²/4⌋ — S=3→2→1→0 (F(1)=0); S=5→6→9→20→100→2500→… diverges. The component ratio of H(S) converges to 1 (not φ) as S grows.
- φ = (1+√5)/2 belongs to the Farey mediant/Fibonacci construction (Stern-Brocot) — NOT to H(S). The source itself (§22.7) requires the precise recurrence to be stated whenever convergence is used.

**Interpretation:** The maximum-product split is 1:1 (even) / (S−1):(S+1) (odd) — NOT φ. φ is the attractor of the Farey mediant/Fibonacci sequence, a separate recurrence. The repo's claim "long-term limit of iterated halving ratios is φ" is overstated — corrected.

**Claude's claim:** max-product split is 1:1, not φ; φ belongs to Stern-Brocot/Fibonacci, not H.

**Verdict: CONFIRMED QUALIFICATION REQUIRED.** The maximum-product property (H(S).P = floor(S²/4)) is CONFIRMED by Cube (tension_verify) + exact arithmetic. Claude's substance is correct: φ is NOT in H(S) — it belongs to the Farey mediant/Fibonacci construction. The repo's φ-attractor claim is overstated and has been corrected. Independent verification by [AG17] + sealed [AG9] verdict: CONFIRMED (max-product holds; φ NOT in H(S); Cassini exact).

**Correction:** Borisov_K_theory.md §27 corrected (φ attractor qualified; H(S) component ratio → 1, not φ).

**Remaining uncertainty:** the exact recurrence connecting H(S) to φ (not stated in the theory).

---

## Issue 8 — Exact cosine representation (§15.4)

**Current source statement:** §15.4: exact rational angles {0, 30, 45, 60, 90, 120, 135, 150, 180} stored as exact (num, den) pairs for cos and sin² (cos60=(1,2), sin²60=(3,4)); Pythagorean angles as cos² = a²/(a²+b²).

**Cube tools:** NONE — angles are not Cube operations.

**Raw diagnosis:**
- cos0=1, cos60=1/2, cos90=0, cos120=−1/2, cos180=−1 — rational ✓
- cos30=√3/2, cos45=√2/2, cos135=−√2/2, cos150=−√3/2 — IRRATIONAL — cannot be stored as rational (num, den) pairs ✗
- sin²30=1/4, sin²45=1/2, sin²60=3/4, sin²120=3/4, sin²150=1/4 — rational ✓
- cos²30=3/4, cos²45=1/2, cos²135=1/2, cos²150=3/4 — rational ✓

**Interpretation:** The (num,den) pair representation for cos is exact ONLY for the special angles with rational cos. For 30°, 45°, 135°, 150°, the exact storage is cos² + sign (or sin² + sign). Claude's proposal is correct.

**Claude's claim:** rational numerator/denominator encoding of cosine is exact only for listed special angles with rational cosine; store cos² + sign.

**Verdict: CONFIRMED ERROR (for the cos storage) + CLAUDE PARTIALLY CORRECT (the cos²+sign proposal is right).**

**Correction:** Borisov_K_theory.md §4.3 corrected (cos rational only for 0/60/90/120/180; cos²+sign for 30/45/135/150).

**Remaining uncertainty:** the exact storage format used in the implementation (no code exists).

---

## Issue 9 — Signed volume relation (§24.4)

**Current source statement:** §24.4: V=xyz; P_xy·|z| = |V|; P_xz·|y| = |V|; P_yz·|x| = |V|. Repo §5.1: same.

**Cube tools and exact addresses:**
- `doctor_pair_coords(-5,2,-3, 0,0,0)` → REJECTED (0 matches) — the point (−5,2,−3) vs origin is not a closure
- `e8_dot([-5,2,-3,0,0,0,0,0],[-5,2,-3,0,0,0,0,0])` → 38 (norm² = 38 = 25+4+9 ✓)

**Raw diagnosis (exact arithmetic):**
- (−5,2,−3): V = (−5)(2)(−3) = 30; P_xy = −10; P_xy·|z| = −30 ≠ |V| = 30 ✗
- P_xy·z = (−10)(−3) = 30 = V ✓ (signed relation)
- |P_xy|·|z| = 10·3 = 30 = |V| ✓ (unsigned relation)

**Interpretation:** The signed relation P_xy·z = V is the valid identity. The unsigned relation must use |P_xy|·|z|, not P_xy·|z|. Claude's example is exactly correct.

**Claude's claim:** sign inconsistency in P_xy·|z| = |V| for negative P_xy.

**Verdict: CONFIRMED ERROR.** The repo's relation is wrong for negative P_xy; the signed relation P_xy·z = V is correct.

**Correction:** Borisov_K_theory.md §5.1 corrected (signed relation P_xy·z = V; unsigned |P_xy|·|z| = |V|).

**Remaining uncertainty:** none for the identity; the physical interpretation of V remains [S].

---

## Issue 10 — E8 triangle storage and O(1) edge lookup (§16.1)

**Current source statement:** §16.1: storing 2,240 triangles (~6.7 KB) replaces the 240×240 matrix (57,600 pairs) for O(1) tunnel exit lookup.

**Cube tools and exact addresses:**
- `e8_triangle_geometry(0,6,31)` → dots −4/−4/−4, side² 24, closure_ok true
- `e8_distance_matrix([0,6,31])` → [[0,24,24],[24,0,24],[24,24,0]]
- `e8_weyl_depth(0)` → depth0:1, depth1:112, depth2:127, diameter 2
- `e8_duality_check(0)` → checked 56, all_ok true

**Raw diagnosis:**
- Triangle count 2,240 and 28 per root — Cube/canonical-stated (external spec §7.6) ✓
- 2,240 triangles × 3 edges = 6,720 edge occurrences — all UNIQUE (two triangles never share an edge; they meet only at vertices) ✓
- Storage: 2,240 triangles × 3 roots × 1 byte = 6,720 B ≈ 6.7 KB ✓ (the triangle-only representation)
- O(1) edge lookup: NOT established by the triangle-only representation. An edge index by (i,j) pair would need 13,440 entries × 2 bytes = 26,880 B — NOT accounted for. The tunnel exit k = encode(−(r_i+r_j)) is an arithmetic address, not a lookup.
- The encoding encode(−(r_i+r_j)): injective over the required domain? Given (i,j), r_k = encode(−(r_i+r_j)) is uniquely determined (r_k is uniquely determined by r_i,r_j). It is a function, not a lookup table.

**Interpretation:** The triangle-only representation is a compact list, not a direct edge index. O(1) edge lookup requires an auxiliary index (or the arithmetic address). The claim "storing 2,240 triangles replaces the 240×240 matrix for O(1) tunnel exit lookup" is overstated — the triangles provide the list; the O(1) lookup requires an index that is NOT accounted for.

**Claude's claim:** storing 2240 triangles does not establish O(1) edge lookup; 6720 edge occurrences.

**Verdict: CLAUDE PARTIALLY CORRECT.** The 6720-edge observation is correct (all unique). The O(1) claim is overstated — the triangle-only representation is not a direct edge index.

**Correction:** no repository change (the §16.1 claim lives in the external source, read-only). The O(1) claim is flagged in OPEN_BRIDGES.md.

**Remaining uncertainty:** the actual lookup implementation and its memory cost (no code exists).

---

## Issue 11 — Coxeter structure and |Φ| = r·h (§25.6)

**Current source statement:** §25.6: h = 30 = 2·3·5; interpretation 2=tick period, 3=triangle vertex count, 5=fractal depth. Repo §9.5: same.

**Cube tools and exact addresses:**
- `e8_weyl_depth(0)` → weyl_order **696729600** (= 2^14·3^5·5^2·7 ✓)
- `e8_weyl_depth(1)` → identical

**Raw diagnosis:**
- Φ30(x) = x^8 + x^7 − x^5 − x^4 − x^3 + x + 1 — VERIFIED via sympy (cyclotomic polynomial of 30, degree φ(30)=8=rank) ✓
- |Φ| = r·h: 8·30 = 240 — the number of roots ✓ — but this is a GENERAL property of irreducible finite root systems, not an E8-specific fact.
- h = 30 = 2·3·5 — the factorization is arithmetic; the assignment (2=tick, 3=triangle, 5=fractal) is interpretation [S].

**Interpretation:** The Coxeter number h=30 and the polynomial Φ30 are E8-specific (the E8 Weyl group has order 696729600 and Coxeter number 30). The interpretation 2·3·5 and the relation 30·8=240 are declared structural interpretations [S], not theorems.

**Claude's claim:** |Φ| = r·h is a general property; Φ30 vs 2·3·5; the repo presents a general identity as an E8 discovery.

**Verdict: CONFIRMED QUALIFICATION REQUIRED.** Claude is correct on the general-vs-E8 distinction. The polynomial Φ30 is E8-specific (h=30); the interpretation 2·3·5 is [S].

**Correction:** Borisov_K_theory.md §9.5 corrected (2·3·5 interpretation marked [S]; general identity |Φ|=r·h identified as non-E8-specific).

**Remaining uncertainty:** the geometric meaning of the exponents 1,7,11,13,17,19,23,29 (the Coxeter element eigenvalues).

---

## Issue 12 — F(1)=0 and orbit termination; §12 editorial issue

**Current source statement:** §22.6: F(S)=⌊S²/4⌋; F(4)=4, F(3)=2, F(2)=1; "The orbit 3→2→1 terminates at the identity state." Repo: "orbit S=3 terminates at identity in 2 steps (ternary minimum)."

**Cube tools and exact addresses:**
- `tension_verify(4,5)` → S=9, P=20, |D|=1 (F(9)=20)
- `tension_verify(5,5)` → S=10, P=25 (F(10)=25)

**Raw diagnosis:**
- F(3)=2, F(2)=1, F(1)=0 — the orbit 3→2→1→0 terminates at 0, not at 1.
- The stopping rule (terminate at 1, or at 0, or declare termination at the identity state) is NOT stated in the theory.
- The §12 editorial issue: duplicated brackets in §12 — the [I]/[E]/[F]/[S]/[X]/[U] lists have no duplicated brackets (verified: §12 lists each class once).

**Interpretation:** F(1)=0 makes "terminates at the identity state" incomplete — the orbit continues to 0 under the definition. The stopping rule must be stated.

**Claude's claim:** F(1)=0 makes the statement incomplete; §12 duplicated brackets.

**Verdict: CONFIRMED QUALIFICATION REQUIRED (F(1)=0) + NOT CONFIRMED (§12 duplicated brackets — no duplicates found).**

**Correction:** nav_index.md §L1-1 and Borisov_K_theory.md (orbit claims) corrected (stopping rule unstated; orbit 3→2→1→0).

**Remaining uncertainty:** the intended stopping rule (1 vs 0) — owner decision required.

---

## Cross-dependency review

Correcting one issue changes:
- **Multiplication/zero divisors (1, 3):** the sedenion multiplication convention is ambiguous; the classification rule is a convention [S]. A local correction of the volume relation (9) does NOT change the multiplication.
- **Gram degeneracy (2):** the closure triple is rank 2; the 125-point BFS claim is unresolved. Correcting the volume relation does NOT change the Gram structure.
- **Halving/φ (7):** correcting the φ attractor does NOT remove φ — it belongs to the Farey/Fibonacci construction. The Cassini identity remains [I].
- **E8 graph/edge (10):** the 6720-edge count is unique; the O(1) claim is unresolved. Correcting the triangle storage does NOT change the graph.
- **Coxeter (11):** the 2·3·5 interpretation is [S]; the general identity |Φ|=r·h is identified as non-E8-specific.
- **Hardware/KV-cache (4, 5):** the L3 spec (9 MB) and the Tier 1 budget (54.0 KB > 32 KB) are independent corrections; they do NOT change the geometric theory.
- **Statistical (6):** the MI criterion is insufficient; this does NOT change the geometric theory.

No single correction invalidates another section's geometric facts. The corrections are local to documentation/classification.

## Files changed

1. `Theory/ontology_of_number/Borisov_K_theory.md` — volume relation (§5.1), Coxeter interpretation (§9.5), halving/φ (§27), cosine representation (§4.3), orbit termination (×2).
2. `Theory/ontology_of_number/nav_index.md` — L1-1 orbit termination; L2-1/L2-2/L2-3 reclassification (Cube witnesses cited).
3. `Theory/ontology_of_number/helpdoc.py` — docstring, prove_e8/prove_tau docstrings, run_full_proof header (descriptive arithmetic reclassification).
4. `Theory/ontology_of_number/opterium_v1.0_spec.txt` — E8 generation claims (×2), triangle verification claims (×2) reclassified.
5. `Theory/ontology_of_number/audit/GEOMETRIC_FACT_AUDIT.md` — L3 spec corrected (12 MB → 9 MB); Tier 1 budget flagged.

## Independent verification (completed 2026-12-03)

The four most consequential issues were independently verified by [AG17] (clean-window fresh-eyes pass, same machine, concurrency=1 GPU) and sealed by [AG9] (judge verdict: ACCEPT). [AG17]'s verdicts:

1. Multiplication/sedenion: **CONFIRMED ERROR** — zero-product claim fails under §13.1 (result (2,0)); commutativity only holds for the specific e1,e2 instance; sedenion witness unverifiable via Cube (no sedenion op); §13.1/§13.2 formulas inconsistent.
2. Gram degeneracy: **CONFIRMED QUALIFICATION REQUIRED** — Gram det=0 rank=2, closure holds; alternative triple det=256 not closing; 125-point BFS UNRESOLVED (mapping missing).
3. Halving and φ: **CONFIRMED** — max-product property holds (floor(S^2/4) verified via tension_verify); φ NOT in H(S); Cassini identity exact.
4. E8 graph/edge: **CLAUDE PARTIALLY CORRECT** — 2240/6720 Cube-stated (not independently enumerated); O(1) lookup overstated (triangle list is storage, not index); encode is a function, not a lookup.

Comparison with the main report: consistent in substance; Issue 1 refined from CLAUDE PARTIALLY CORRECT to CONFIRMED ERROR (the theory's §13.1 claim is wrong). The sealed [AG9] verdict accepts all four.
