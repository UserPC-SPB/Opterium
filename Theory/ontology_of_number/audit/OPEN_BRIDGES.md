# OPEN BRIDGES — OPTERIUM (updated 2026-12-03, deep-geometric pass)

Register of unresolved transitions and constructions. Each item states its source, missing rule/witness, dependencies, current evidence class, and what would resolve it. Per the external source (§26.4), every transition A→B must preserve SOURCE_TYPE, SOURCE_DOMAIN, TRANSITION_RULE, TARGET_TYPE, TARGET_DOMAIN, PRESERVED_RELATIONS, DISCARDED_RELATIONS, SCALE, ORIENTATION, WITNESS, CLOSURE_TEST, UNRESOLVED_DEPENDENCIES. Where no rule is supplied, the transition is UNVERIFIED — never inferred from the final numerical result.

## Open bridges (genuinely unresolved)

| # | Transition | Source | Missing rule / witness | Dependencies | Evidence class | What would resolve it |
|---|---|---|---|---|---|---|
| 1 | ZERO → self-reference → first distinction | external §19.1–19.2, §26.1 | explicit transition rule; the arrow is a specified premise, not a theorem | §19–§20 | [S] | A stated TRANSITION_RULE with a witness; until then, UNVERIFIED |
| 2 | triad → triangle closure | external §20.4–§21.1, §21.5 | explicit embedding; a closed triangle is not three linearly independent Euclidean axes | §20–§21 | [S] | An explicit embedding + coordinate labels + metric; until then, UNVERIFIED |
| 3 | triangle → E8 completion | external §26.1, §26.3 | uniqueness of E8 (GAP 1); the claim that the ontological chain uniquely forces E8 is a separate structural claim | §26 | [S] | A uniqueness proof (GAP 1) vs all alternative root systems; currently OPEN |
| 4 | halving residual D=−1 → arrow of time | external §22.5, §25.4–25.5 | explicit causal rule; irreversibility is tied to the observation rule and tension comparison, not to T→T_minus alone | §22, §25 | [S] | A stated irreversibility condition + observation rule; currently OPEN |
| 5 | GF(2)³ → Fano → octonions | external §26.2–26.3 | uniqueness of the induced composition law (XOR); "why the three axes are independent in the required sense" | §26 | [S] | An explicit mapping + proof that the composition law is XOR; the combinatorial result is straightforward once specified — the ontological necessity is the deeper claim |
| 6 | octonions → S⁷ → E8 | external §21.3, §26.1 | explicit construction and metric; the correspondence between the relational balance rule and the S⁷ embedding is a structural bridge | §21, §26 | [S] | An explicit construction + metric; do not infer the full embedding from the triangle count alone |
| 7 | E8 structure → inner/outer triangle structure | external §25.2–25.3 | explicit transition rule (T_minus = (−r1,−r2,−r3) is a construction, but the temporal interpretation is [S]) | §25 | [I/E] for the construction; [S] for the temporal claim | A stated rule + observation/tension-comparison witness |
| 8 | inner/outer → Tick → temporal orientation | external §25.3–25.5 | irreversibility condition (untested); period-2 sign reversal does not establish irreversible time | §25 | [S] | The observation rule + tension comparison + a justified irreversibility condition; currently OPEN |
| 9 | E8 structure → physical constants | external §1.3–1.5; repository §15 | explicit map; the constants are downstream consequences, not independent ingredients; the mass formula uses group-theoretic construction values, not coordinate projections | §15 | [F]/[S] | An explicit bridge (which structural quantity maps to which physical observable); each constant's necessity unproven |
| 10 | residual δ=9.3×10⁻⁸ → physical interpretation | repository §9.3, CRITIQUE.md §4 | physical meaning; the α²/π² comparison is withdrawn (58× larger) | §9 | [S] | A coefficient or a derived quantity establishing the residual's physical meaning; currently OPEN |
| 11 | CHSH fibre/global-variable argument | repository §46–47, external §12 [X]#7 | tested against Bell's theorem assumptions; the fibre argument is a distinct proposal, not a consequence of the four dot products | §46–47 | [S] | A justified measurement map (outcomes, probability model, scale); currently OPEN |
| 12 | fermion n definition | repository §15.8, independent_verify.py, nav_index.md, readme_supplement.md | the intended definition is undetermined; L1 norm of a root projection is bounded by √24≈4.899 (never exceeds 4) while the used n-values are group-theoretic construction values | §15.8 | [S] | Owner decision: replace the definition or keep the mass formula as group-theoretic construction; currently OPEN |
| 13 | 70.1° | helpdoc.py, external §12 [X]#6, outside_AI_opinion.md POINT 6 | undocumented; the exact value is arccos(1/3)=70.5288° (plane-to-plane, not an E8 root angle); the Cube canonical help presents it as a "global energy minimum" that the external source explicitly retires | §12 | [S] | An explicit optimization problem + constraints + output precision; currently OPEN |
| 14 | Cube27 axis penetration ratio (1/9) → cosmological constant | repository §XII | explicit map from 1/9 to Λ; the Cube27 ratio 1/9 must not be equated with E8's 126/240=0.525 | §XII | [S] | An explicit bridge; currently OPEN |
| 15 | speed of light → SI units | repository §XV | calibration: dimensionless ratio π/2 vs SI number; the expression in m/s follows from calibrating absolute units against derived atomic scales | §XV | [S] | A calibration bridge (dimensionless invariant → SI); currently OPEN |
| 16 | Decimal Debt → physical scale | repository §2.2/§6.5, external §15.4 | explicit bridge; the debt cursor is a computational representation, not a QFT energy scale | §6.5 | [S] | An explicit bridge; currently OPEN |
| 17 | Universal assembly grammar / universal closure engine / independence certification / global OPT_G claims | external §12 [S] | universal construction + proof required for universal claims; finite successes establish finite verification | §12 | [S] | A universal construction and a proof; currently OPEN |
| 18 | Universal exact irrational address | external §12 [U] | undefined — no construction exists | §12 | [U] | A construction; currently UNDEFINED |
| 19 | Universal continuous Fourier address | external §12 [U] | undefined — no domain/reconstruction rules established | §12 | [U] | A domain + reconstruction rules; currently UNDEFINED |
| 20 | Peano representation → prime genesis from ZERO | external §23.4, §19.6 | No rule in the stated web criterion alone generates the natural-number sequence or derives all primes from ZERO_ONTIC | §23 | [S] | A derivation; the representation isomorphism is [I], the genesis claim is [S] |
| 21 | Certificate architecture (per-route SHA-256 certificates, kernel re-derivation) | repository New_Peano.md, Borisov_K_theory.md §10 | the architecture is descriptive only; no certificate files or kernel routine ship; independence of routes not established | §10 | [S] | A shipped certificate format + kernel + a reproducible witness; currently OPEN |
| 22 | doctor_pair(420,210) canonical help PERFECT/14/285 vs live QUARANTINE/4 | CUBE_V6_REFERENCE.md §9.7 (v5-era CUBE_REFERENCE.md §14.4) | cause unestablished (domain, classification rules, address interpretation, version — not established by the manual); no result altered to match the other source | §9.7 | [S] | A documented reconciliation or an owner decision on which witness is canonical; currently UNRESOLVED |
| 23 | 70.1° (Cube canonical help) — self-contradiction: "optimal tunnel-transition angle... global energy minimum" vs its own "internet traps" note ("70.1deg = arccos(1/3) — wrong label") | Cube canonical help; helpdoc.py | the 70.1° and arccos(1/3)=70.5288° are distinct objects; the "global energy minimum" claim is retired by the external source | §12 | [S] | An explicit derivation of 70.1° or removal; currently OPEN |
| 24 | 125-point BFS marking == Gram formula (§16.5/§24.6) | external §16.5, §24.6 | the mapping from the 125 grid points to the Gram data is NOT stated; three coefficients of a rank-two matrix cannot uniquely label 125 points | §16.5, §24.6 | [S] | An explicit mapping; currently UNRESOLVED |
| 25 | O(1) tunnel exit lookup from storing 2,240 triangles (§16.1) | external §16.1 | the triangle-only representation (~6.7 KB) is a compact list, not a direct edge index; 6,720 edge occurrences (all unique) are not indexed; the 240×240 matrix is not replaced without an auxiliary edge index | §16.1 | [S] | An explicit edge index or a stated arithmetic address; currently UNRESOLVED |
| 26 | H(S) → φ recurrence (§22.7) | external §22.7; repository §27 | the precise recurrence connecting the integer-pair operator H(S) to the limiting ratio φ is NOT stated; the φ attractor belongs to the Farey mediant/Fibonacci construction, not to H(S) | §22.7 | [S] | An explicit recurrence; currently UNRESOLVED |
| 27 | F(1)=0 and orbit termination (§22.6) | external §22.6; repository nav_index.md L1-1 | F(1)=0 makes "terminates at the identity state" incomplete; the stopping rule (terminate at 1 or at 0) is NOT stated | §22.6 | [S] | An explicit stopping rule; currently UNRESOLVED |
| 28 | Sedenion multiplication and zero-divisor witness (§13.1–13.3) | external §13.1, §13.2, §13.3 | the Cayley-Dickson formula (ac − db, da + bc) vs (ac − d*b, da + bc*) is ambiguous; Cube has no sedenion multiplication operation; L*R = 0 is not Cube-verifiable; the 14 candidates e_i ± e_(8+i) are not verifiable; D = |i − m| is an unsupported label | §13 | [S] | An explicit Cayley-Dickson convention + a Cube witness; currently UNRESOLVED |
| 29 | Cache Tier 1 budget and i5-8600K spec (§17.2) | external §17.2 | Tier 1 sum (30 + 15.36 + 6.72 + 1.92 = 54.0 KB) exceeds the 32 KB L1d budget; L3 = 9 MB (not 12 MB); the exact divisor sets and measured residency are NOT stated | §17.2 | [F] | An explicit layout budget + measurement; currently UNRESOLVED |
| 30 | KV-cache distortion claims (§17.3) | external §17.3 | codebook 0.2765, k-means 0.2760, random 0.3148, power-of-two 0.3074, R-D 0.0625 — no code/data in the repository reproduces these; 0.0625 is not a universal bound | §17.3 | [F] | Reproducible code + held-out evaluation; currently UNRESOLVED |
| 31 | Conditional MI criterion (§15.3) | external §15.3 | I(correct; new given basis) > 0 is insufficient (population conditional MI is nonnegative); the distractor pool is unspecified; comparisons are unpaired | §15.3 | [F] | A held-out predictive improvement test; currently UNRESOLVED |

## Resolved this pass (2026-12-03)

- Embedded Python lesson (E8_ONTOLOGY_LESSON in opterium_v1.0_spec.txt) — **executed and verified**: 240 roots (112 D8 + 128 spinor), global sum zero, norm²=8, axis exists, TENSION=0, CLOSED and STABLE. A typo in the printed banner (LESSSON → LESSON) was fixed.
- 3,276 observers — resolved as a combinatorial count (C(28,3)=3276), not independent observers.
- 19 constants — resolved as predictions of one shared structural model, not independent confirmations.
- CHSH S=16 — resolved as not a violation (normalized |S|=2, classical bound); Gap 4 OPEN.
- 4/π-in-by_P[4] — resolved as retired (§12 [X]#4); circle = square + symbolic π/4 lens (§6A).
- 70.1° — resolved as undocumented (arccos(1/3)=70.5288° is the exact tetrahedral angle; the "global energy minimum" claim is retired).
- 38 ppm / 3.8×10⁻⁵ — resolved as 0.038 ppm (0.68 ppb primary route).

## Notes on reconciliation

- Items 1–8 are the causal/temporal bridges of the emergence chain (§26.1). The external source states that each arrow is a separate dependency with its own rule; numerical agreement at a later node does not prove an unspecified earlier bridge.
- Items 9–11 are the physical bridges. The 19 constants are predictions of one shared structural model — they are not independent proofs of one another (external spec §9.3).
- Item 12 is an owner-level open question (the fermion n definition); it must not be resolved by an invented definition.
- Items 13–16 are retired/undocumented claims that remain explicitly open.
- Items 17–19 are [S]/[U] claims the repository must not present as proven.
- Item 20: the Peano representation is an isomorphism of the standard structure, not a construction of the carrier from ontological zero.
- Items 21–23 are this-pass findings; items 24–31 are the twelve-issues-verification pass findings (2026-12-03).

## Explicitly not open (established)

- DNA2 round trip over [−30,30]² [E]
- E8 recognizer, decode/encode bijection over 0..239 [E]
- 13440 ordered pairs, 2240 tunnels, 1120 planes, 626640 plane-pair classifications [E]
- Dot spectrum {−8:1,−4:56,0:126,+4:56,+8:1} [E]
- Weyl graph degree 112, diameter 2, weyl_order 696729600 [E]
- Inner/outer triangle dot products (−8 diagonal, +4 off-diagonal) [I/E]
- H(S), floor(S²/4), D=−1 residual [I]
- 4P=S²−D² [I]
- Stack-count formulas (k=2..8) [I/E]
- Cayley-Dickson chain, G2=Aut(O) [I]
- Lens constants, ball-volume recurrence, Archimedes ratios, Pappus revolve [I]
- 8SIGN/16SIGN reference histograms [E/F]
- Hardware cache benchmarks (i5-8600K) [F]
- Decision 45 3-channel information basis [F]
- Embedded lesson: 240 roots, sum zero, norm²=8, TENSION=0 [I/E, verified live 2026-12-03]
