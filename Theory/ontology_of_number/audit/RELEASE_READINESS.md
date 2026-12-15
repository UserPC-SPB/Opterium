# RELEASE READINESS — OPTERIUM (updated 2026-12-03, deep-geometric pass)

Status: 2026-12-03. Prepared for owner-reviewed GitHub upload. NO commit, push, publish or overwrite of GitHub history was made.

## 1. Git baseline

- Repository root: `C:\Users\eccoa\Desktop\репозиторий`
- Branch: `v3.1-clean` (remote `origin` = https://github.com/UserPC-SPB/Opterium.git, fetch + push)
- HEAD: `5da30e8` ("docs: sync manifest/README budgets with expanded outside_AI_opinion.md")
- Tags: `v3.1.3`
- Working tree: 23 modified files + untracked audit/ folder. Pre-existing changes preserved; no destructive git commands run.
- Pre-existing modifications (preserved): MANIFEST.json, MANIFEST.md, README.md, Borisov_K_theory.md, CRITIQUE.md, New_Peano.md, Theory README.md, helpdoc.py, independent_verify.py, nav_index.md, outside_AI_opinion.md, readme_supplement.md, opterium_v1.0_spec.txt (this pass), 8 toolfmt Rust files (cargo fmt, formatting-only, from the prior session).

## 2. Changed files in this pass (deep-geometric, 2026-12-03)

| File | Change |
|---|---|
| Theory/ontology_of_number/Borisov_K_theory.md | [S]/[I] status markers on foundational premises (zero, observer, ternary minimum, immanence, self-reference, S⁷, E8 completion, tick/irreversibility, golden ratio, halving arrow-of-time); ABSTRACT reframed as structural proposal; irreversibility qualified; 70.1°/S⁷/S⁷→E8 caveats |
| Theory/ontology_of_number/helpdoc.py | DOCTOR_ANGLES comment strengthened (3 distinct angle statements; canonical help self-contradiction cited); route labels 'independent' → 'structural (multi-route; shared model)' (4 functions); docstring caveat |
| Theory/ontology_of_number/independent_verify.py | 'three independent routes' → 'structural routes' (6 places); 'nine independent quantities' → 'nine quantities'; 'each independent prediction' → 'each prediction' |
| Theory/ontology_of_number/nav_index.md | L5-1 'THREE INDEPENDENT ROUTES' → 'THREE STRUCTURAL ROUTES'; L5-2 fermion n unresolved gap note added |
| Theory/ontology_of_number/CRITIQUE.md | §1 full chain [S]; §3 unique chain [S]; §5 shared-model caveat (earlier pass) |
| Theory/ontology_of_number/readme_supplement.md | Tick irreversibility qualified [S]; route independence caveats (Doctor, Closure, OPT_G) |
| Theory/ontology_of_number/New_Peano.md | Certificate architecture [S] (descriptive only); routes independence caveat; 60² sweep = finite test (earlier pass) |
| Theory/ontology_of_number/APPENDIX_MATH.md | A.3 'three independent routes' → 'three structural routes (shared model)' |
| Theory/ontology_of_number/opterium_v1.0_spec.txt | Embedded Python lesson executed and verified; typo fixed (LESSSON→LESSON); O(1) comment qualified (earlier pass) |
| Theory/ontology_of_number/README.md | '3 independent geometric paths' → '3 geometric paths' + caveat; audit pointer added (earlier pass) |
| Theory/ontology_of_number/outside_AI_opinion.md | Residual α²/π² note → applied (earlier pass) |
| README.md (root) | Verification section updated (earlier pass) |
| .gitignore | cube_v5.bin runtime artifact: v5-era entry no longer needed (cube_v6 is stateless; the file is absent and was never committed) |

New deliverable files: `audit/THEORY_CORRECTION_REPORT.md`, `audit/OPEN_BRIDGES.md` (updated), `audit/RELEASE_READINESS.md` (updated).

Backup of the 5 pre-modified theory files: `D:\unsloth\workspace\audit_opterium\backup-2026-12-03\`.

## 3. Tests and checks

| Check | Result |
|---|---|
| `python independent_verify.py` | OK — 18 displayed comparisons, all OK (m_H = 125.198835 GeV) |
| `python helpdoc.py` | OK — 17 checks PASSED, CLOSURE: YES, DeltaT=0 |
| Embedded Python lesson (opterium_v1.0_spec.txt, lines 781–908) | OK — 240 roots (112 D8 + 128 spinor), global sum zero, norm²=8, axis exists, TENSION=0, CLOSED and STABLE |
| Independent re-derivation (fresh Python, no Cube) | OK — 240 roots; spectrum {8:1,4:56,0:126,−4:56,−8:1}; 13440 ordered pairs (dot=−4); 2240 closed equilateral triangles; 28 per root; C(28,3)=3276; H(S).P=floor(S²/4) with D=−1 for odd S; 4P=S²−D²; Weyl graph degree 112, diameter 2 |
| Cube live witnesses (2026-12-03) | OK — e8_get_root, e8_dot_spectrum, e8_root_dot, e8_triangle_geometry, e8_weyl_depth, e8_partners_split, e8_antipode, e8_aligned, e8_duality_check, cubint_witness, e8_dot, tension_verify, doctor_pair |
| `git status` / `git diff --stat` | Only intended files changed |
| cargo tests (parsers_for_AI, toolfmt) | NOT re-run in this pass (toolfmt changes are formatting-only and unrelated to Opterium). Prior audit recorded: parsers_for_AI 316 passed; toolfmt 323 passed |
| Control-character scan (all tracked files) | 0 flagged (prior audit, BEL removed) |

## 4. Documentation checks

- Terminology and evidence labels consistent across the repository ([I]/[E]/[F]/[S]/[X]/[U]).
- 70.1° documented as undocumented/unverified (helpdoc.py, outside_AI_opinion.md POINT 6, canonical help self-contradiction cited).
- 3,276, 19 constants, CHSH/S=16, 60² sweep, 4/π-in-by_P[4] — all retired claims removed or marked as retired.
- Residual δ = 9.3×10⁻⁸ (0.68 ppb) — stated consistently; α²/π² comparison withdrawn.
- E8 index conventions (one-based vs zero-based) documented in independent_verify.py, nav_index.md, helpdoc.py, outside_AI_opinion.md.
- Cube27 signed projection (351 pairs, not 378) documented in helpdoc.py docstring.
- Verification coverage: 18 of 19 displayed comparisons; the two lepton-mass-ratio rows derived from displayed masses (nav_index.md note).
- Certificate architecture: descriptive only; no certificates/kernel shipped (New_Peano.md, Borisov_K_theory.md §10).
- Independent review: no subagent available in this session (no subagent tool); an independent re-derivation was performed instead (fresh Python, no Cube, no repository formulas) — see §3.

## 5. Security and configuration checks

- No secrets or credentials in the repository tree (.git/config contains only the origin URL; no tokens). Note: the user-level `.git-credentials` (in the user home, not the repo) has 3 entries, one malformed (BOM + missing username) — owner decision required, NOT modified.
- cube_v5.bin (v5-era 272 MB runtime artifact): absent from the tree and never committed; no .gitignore entry is needed because cube_v6 is stateless (it builds its values in CPU logic and writes nothing to disk).
- No local absolute paths in public documentation (examples presented as examples).
- No temporary investigation artifacts in the repository (lesson.py and probe scripts were removed; probe scripts live in the sandbox working directory, not the repository).

## 6. Repository structure

```
README.md                       — router (repository map, task routing, context budget)
ADAPTIVE_METHOD.md              — adaptive method architecture
MANIFEST.json / MANIFEST.md     — cost map (649 files, ~1,016,348 tokens, generated 2026-12-03)
Theory/ontology_of_number/      — the Opterium theory (11 files + AnchorFile + audit/)
Theory/ontology_of_number/audit/ — audit reports (this pass + previous passes)
Theory/agent-data-circuit/      — ADC protocol proposal (snapshot, local fixes)
software/parsers_for_AI/        — any_txt_parser.exe (CLI + MCP)
software/witness_prover/        — cube_v6.exe (150 MCP tools) + CUBE_V6_REFERENCE.md
software/toolfmt/               — toolfmt MCP gateway (v3.1.3)
```

## 7. Known limitations

- The repository is NOT peer-reviewed mathematics; Cube outputs are experimental framework facts, not independent proofs.
- 19 predicted constants are predictions of one shared structural model — not independent confirmations.
- 3,276 is a combinatorial count — not proof of independent observers.
- CHSH: normalized combination = 2 (classical bound); GAP 4 OPEN; the fibre/global-variable argument is untested.
- Fermion n definition unresolved (owner decision).
- Residual δ = 9.3×10⁻⁸ physical interpretation unresolved (owner decision).
- 70.1° undocumented (owner decision).
- Universal assembly grammar, universal closure engine, global OPT_G claims — [S], not established.
- Universal exact irrational address, universal continuous Fourier address — [U].
- No shipped certificates/kernel — certificate architecture is descriptive.
- No subagent available in this session (independent review performed via fresh re-derivation instead).

## 8. Release blockers (owner decisions required)

1. **Old Desktop clone** (`Desktop\Opterium`): corrupt index (empty), stale HEAD fcb8112, illegal trailing-dot filename in its tree. Content preserved in git history (verified byte-identical in the prior audit). Decision: fix/reset/delete. Do NOT delete without owner approval.
2. **Redundant remote branches** `main` and `toolfmt-3.1.3` (identical, stale): decision — fast-forward, delete, or keep.
3. **`.git-credentials`** (user home): 3 entries, one malformed (BOM + missing username): decision — which is canonical.
4. **Fermion n definition**: replace the definition or keep the mass formula as group-theoretic construction.
5. **Residual δ physical interpretation**: coefficient or derived quantity.
6. **70.1°**: derivation or removal.
7. **CHSH/GAP 4**: justified measurement map (or accept OPEN).
8. **Certificate architecture**: certificate format is descriptive; no shipped certificates/kernel. Owner decision on whether to ship or mark as proposal.
9. **doctor_pair discrepancy**: canonical help PERFECT/14/285 vs live QUARANTINE/4 — owner decision on which witness is canonical.

## 9. Owner-reviewed upload checklist

- [ ] Review the 23 modified files + audit/ folder (git diff)
- [ ] Confirm no secrets (none found)
- [x] cube_v5.bin: absent from the tree, never committed (v5-era artifact; cube_v6 is stateless)
- [ ] Decide on the old clone / redundant branches / .git-credentials
- [ ] Decide on the open owner questions (fermion n, residual δ, 70.1°, CHSH, doctor_pair)
- [ ] Upload (owner-performed, not by this agent)
