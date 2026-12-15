# THEORY CORRECTION REPORT — OPTERIUM (2026-12-03, deep-geometric pass)

This report describes the principal conceptual corrections made in the deep geometric audit. It distinguishes: corrections to the theory (ontological/structural claims), corrections to code (helpdoc.py route labels, independent_verify.py comments), corrections to documentation (markdown files), newly established results, results that remain finite-domain only, and questions that remain unresolved.

## 1. Corrections to the theory (conceptual/ontological)

### 1.1 Foundational premises marked [S], not [I]
The foundational section of Borisov_K_theory.md presented ontological premises as theorems. They are now explicitly marked:
- Definition 2 (Zero) — ONTOLOGICAL ZERO is undifferentiated symmetry, not nonexistence: **[S]**.
- Definition 3 (Observer) — functional fixation locus, immanent: **[S]**.
- I.0.3 (Ternary minimum) — the graph-theoretic minimum (CLOSED + NON-BIPARTITE + DIRECTED ⇒ 3) is **[I]**; the universal ontological claim that every observation requires this exact realization is **[S]**.
- I.0.4 (Observer immanence) — specified premise, not proof: **[S]**.
- I.0.5 (Zero basis) — specified premise: **[S]**.
- §6.2 (Self-reference → distinction) — specified transition, not an arithmetic theorem: **[S]**.
- §6.3 (Binary insufficiency) — graph fact [I]; ontological claim [S].
- §6.4 (Ternary minimum) — graph fact [I]; universal claim [S].
- §7.3 (S⁷ embedding) — the relational balance rule → S⁷ correspondence is a structural bridge: **[S]**; the Bott-Milnor/Kervaire theorem (only S⁰,S¹,S³,S⁷ parallelizable) is [I]; the associator-as-topological-knot role is [S].
- §8.1 (E8 completion) — uniqueness of E8 (GAP 1) is **[S]**/OPEN; the 240-root structure is [E].
- §9.4 (Tick irreversibility) — period-2 sign reversal alone does NOT establish irreversibility; irreversibility is tied to the observation/resolution rule and tension comparison: **[S]**.
- §21 (Arrow of time, three components) — specified interpretation, not a proven physical law: **[S]**.
- §13.1 (Derivation chain) — steps 2–5 marked [S] (specified premises/structural claims); the graph/theorem parts are [I]/[E].
- §20.1 (Undifferentiated symmetry) — the formal statement is a claim about symmetry: **[S]** for the transition.
- §20.3 (Why S⁷) — the Hurwitz/Adams theorems are [I]; the claim that the three balanced ternary circuits require this algebra is [S].
- §26/27 (Halving, golden ratio) — H(S), floor(S²/4), D=−1 for odd S are [I]; the arrow-of-time interpretation is [S]; the recurrence connecting H(S) to φ is unspecified — the attractor claim is [S] (external spec §22.7).
- ABSTRACT — the "derive without additional assumptions" claim reframed as a structural proposal; the emergence chain is specified premises and structural claims, not established theorems.

### 1.2 Temporal interpretation separated from formal constructions
- readme_supplement.md (Tick) — irreversibility no longer claimed as forced by the antipodal asymmetry alone; the observation rule and tension comparison are required; remains untested.
- Borisov_K_theory.md §9.1 — "derives it from the irreducible asymmetry" marked [S].
- Borisov_K_theory.md §9.4/§21 — irreversibility marked [S] with the required components.
- Borisov_K_theory.md §I.0.6 — Energy ∝ |State−Zero| and Time = Order(Asymmetry → Zero) marked [S] (specified interpretations, not physical laws).

### 1.3 Abstract/overstated claims corrected
- ABSTRACT — "derive, without additional assumptions" → "structural proposal, not a proven derivation"; the emergence chain explicitly listed as specified premises and structural claims.
- §13.1 step 3 — "minimum stable irreversible structure" → graph fact [I] + interpretation [S].
- §20.2 (Ternary minimum) — CLAIM marked [I] for graph fact / [S] for ontological claim.
- CRITIQUE.md — "each step is uniquely forced" → "intended to be uniquely forced"; full chain GAP 1 open. "Unique maximal chain" → [S].
- New_Peano.md — "trusts no axioms... certificates" marked [S]; certificate architecture descriptive only; routes marked with independence caveat.
- APPENDIX_MATH.md — A.3 "three independent routes" → "three structural routes (shared model)".

## 2. Corrections to code

### 2.1 helpdoc.py
- DOCTOR_ANGLES comment strengthened: three distinct statements (70.1° vs arccos(1/3)=70.5288° vs undocumented 35°/105°/140°) must not be conflated; the Cube canonical help's own "internet traps" note ("70.1deg = arccos(1/3) — wrong label") is cited; the "global energy minimum" claim is retired.
- Route labels changed from 'independent' to 'structural (multi-route; shared model — not independent proofs)' (4 functions); docstring ">=3 independent routes" → ">=3 routes" with independence caveat; "Three independent routes" comments → "structural routes".

### 2.2 independent_verify.py
- Docstring/comments: "three independent routes" → "three structural routes" (6 places); "nine independent quantities" → "nine quantities"; "each independent prediction" → "each prediction".

## 3. Corrections to documentation

### 3.1 opterium_v1.0_spec.txt
- Embedded Python lesson (E8_ONTOLOGY_LESSON) **executed and verified** (240 roots: D8=112, Spinor=128; global sum zero; norm²=8; axis exists; TENSION=0; CLOSED and STABLE). Typo fixed (E8_ONTOLOGY_LESSSON → E8_ONTOLOGY_LESSON). The O(1) extraction comment qualified (fixed-size lookup, not general complexity class).

### 3.2 Borisov_K_theory.md
- §9.6 (3,276) — "independent temporal sequences" → combinatorial count; §14 (3,276 observers) → combinatorial count.
- §16/22.3 (19 constants) — "19 independent constants/predictions" → "19 predicted quantities" + shared-model caveat.
- PART XIV heading — "BELL INEQUALITY VIOLATION FROM E8 (Gap 4 — CLOSED)" → "BELL INEQUALITY FROM E8 (Gap 4 — OPEN)".
- §46/§47 — CHSH: S=16 not a violation; normalized |S|=2; fibre/global-variable argument untested.
- §14 (§9.4, §21) — irreversibility marked [S].
- Foundational premises — [S] markers (see §1.1).
- §9.3/§15.8 — fermion n gap documented (unchanged; already correct).

### 3.3 nav_index.md
- LAYER 7 — "CLOSED GAPS" → "GAPS"; §L7-1 CLOSED → OPEN (normalized CHSH 0,−1,−1,0 → |S|=2).
- L5-1 — "THREE INDEPENDENT ROUTES" → "THREE STRUCTURAL ROUTES".
- L5-2 — fermion n unresolved gap note added.
- L3-4 — "independently" → "structural" + consistency-check caveat.

### 3.4 CRITIQUE.md
- §1 — full chain marked [S]; §3 — unique chain marked [S]; §5 — shared-model caveat.

### 3.5 readme_supplement.md
- Tick — irreversibility qualified [S].
- Doctor/Closure/OPT_G — route independence caveats.

### 3.6 New_Peano.md
- Certificate architecture marked [S] (descriptive only); routes marked with independence caveat; 60² sweep = finite test (previous pass).

### 3.7 README.md (root + Theory)
- Root README — verification section updated (2026-12-03 audit).
- Theory README — "3 independent geometric paths" → "3 geometric paths" + independence caveat; audit pointer added (audit/ folder).

### 3.8 outside_AI_opinion.md
- POINT 4 (residual) — α²/π² correction marked applied.

### 3.9 .gitignore
- cube_v5.bin (runtime artifact) ignored.

## 4. Newly established results (verified this pass)

- Embedded lesson executed: 240 roots, sum zero, norm²=8, axis exists, TENSION=0 (previous pass: not executed).
- Independent re-derivation (fresh Python, no Cube): E8 count 112+128=240; dot spectrum {8:1,4:56,0:126,−4:56,−8:1}; 13440 ordered pairs with dot=−4; 2240 closed equilateral triangles; 28 triangles per root; C(28,3)=3276; H(S).P=floor(S²/4) with D=−1 for odd S; 4P=S²−D²; Weyl graph regular degree 112, diameter 2, all 240 reachable.
- Cube live witnesses (2026-12-03): e8_get_root(0), e8_dot_spectrum(0), e8_root_dot(0,6)→−4, e8_triangle_geometry(0,6,31)→dots −4, side² 24, closure_ok, e8_weyl_depth(0)→depth1:112/depth2:127/diameter 2/weyl_order 696729600, e8_partners_split(0)→D8:24/spinor:32, e8_antipode(0)→3, e8_aligned(0)→56, e8_duality_check(0)→56 all_ok, cubint_witness(420)→mantissa 42/debt 1, e8_dot(r0,r1)→−4, tension_verify(0,6,31)→verified, doctor_pair(420,210)→QUARANTINE/4 (live, unresolved discrepancy).

## 5. Results that remain finite-domain only

- E8 root count, dot spectrum, tunnel/plane counts, Weyl graph — exhaustive over the declared finite domains [E].
- H(S) — identity over positive integers [I] (all S).
- Fano incidence — exhaustive over GF(2)³ [E].
- Lens constants — exact identities [I].
- Hardware cache benchmarks — measured [F] (i5-8600K).
- Decision 45 3-channel basis — empirical [F].
- 18 displayed comparisons in independent_verify.py — finite test [F]; the two lepton-mass-ratio rows are derived from displayed masses, not independently printed.

## 6. Questions that remain unresolved (owner decisions)

- Fermion n definition (§15.8) — L1 norm of a root projection (bounded by √24≈4.899, never exceeds 4) is inconsistent with the n-values used (u=2, d=3, s=7, c=10.5, b=12, t=17); the intended definition is undetermined. Owner decision: replace the definition or keep the mass formula as group-theoretic construction.
- Residual δ = 9.3×10⁻⁸ — physical interpretation unresolved (α²/π² comparison withdrawn).
- CHSH/GAP 4 — normalized |S|=2 (classical bound); fibre/global-variable argument untested.
- 70.1° — undocumented; the Cube canonical help presents it as "optimal tunnel-transition angle" with a "global energy minimum" claim that the external source explicitly retires; the exact tetrahedral angle is arccos(1/3)=70.5288° (plane-to-plane, not an E8 root angle).
- 70.1°/35°/105°/140° (DOCTOR_ANGLES) — no derivation; undocumented.
- 3,276 — combinatorial count, not independent observers.
- 19 constants — predictions of one shared structural model, not independent confirmations.
- Universal assembly grammar, universal closure engine, global OPT_G, independence certification — [S].
- Universal exact irrational address, universal continuous Fourier address — [U].
- Certificate architecture — descriptive only; no certificates/kernel shipped.
- doctor_pair(420,210) — canonical help PERFECT/14/285 vs live QUARANTINE/4; unresolved (CUBE_REFERENCE.md §14.4 documents it neutrally).
- Peano representation → prime genesis — [S].
- Old Desktop clone (`Desktop\Opterium`), redundant branches main/toolfmt-3.1.3, .git-credentials (user home) — owner decisions.
