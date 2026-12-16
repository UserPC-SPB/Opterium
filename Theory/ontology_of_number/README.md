# Ontology of Number — reading guide

This section defines a relational ontology where arithmetic is navigation through a multiplication table structure. It derives physical constants from geometric invariants rather than Lagrangian parameters.

## What is here

| file | what | ~tokens |
|---|---|---|
| `APPENDIX_MATH.md` | Mathematical appendix supporting derivations and formal proofs. | ~400 |
| `AnchorFile_SuperTable_v1.0.json` | Multiplication table structure serving as the navigational language base. | ~2 600 |
| `Borisov_K_theory.md` | Core theoretical framework detailing the K-theory derivation process. | ~29 100 |
| `CRITIQUE.md` | Critical analysis addressing potential objections to the theory. | ~1 100 |
| `New_Peano.md` | Reformulation of Peano axioms within this relational ontology. | ~7 400 |
| `helpdoc.py` | Pseudocode distillate from a development-era Cube program: algorithmic principles as worked examples (historical aid). | ~15 800 |
| `independent_verify.py` | Python script for independent verification of theoretical claims. | ~6 300 |
| `nav_index.md` | Structural index mapping navigation paths within the relational space. | ~5 100 |
| `opterium_v1.0_spec.txt` | Technical specification document for the Opterium system version 1.0. | ~13 900 |
| `outside_AI_opinion.md` | Pre-entry reading for AI and curious users: entry lens, question-to-chain routing map, boundary markers; conceptual account plus qualified outside reading (reframed 2026-12-16). | ~22 800 |
| `readme_supplement.md` | Supplementary details extending the main README documentation. | ~3 900 |
| `README.md` | Compact reading guide and mandatory onboarding protocol for the repository. | ~1 300 |

Total: ~109 700 tokens for everything (table rows, including this guide).

`~tokens` is `bytes // 4`, an average: measured with cl100k_base these 12 files are ≈119 300 tokens (1.09x; `AnchorFile_SuperTable_v1.0.json` 2.1x, `nav_index.md` 1.5x, `helpdoc.py` 1.2x). A byte-level tokenizer emits at most one token per byte, so the exact byte sizes in `MANIFEST.json` are the hard bound when allocating context.

## Reading paths

- **Surface:** just want to know what this theory is (no audit, no verification)? Read `outside_AI_opinion.md` (~22 800 tokens) — pre-entry reading: how to think about Opterium and assemble an answer without consuming the whole repository. Note it is no longer a cheap surface file (89 KB / 1 372 lines); the deep path is often a better fit for a large budget.
- **Deep (verified):** start here (you are), then:

  1. `AnchorFile_SuperTable_v1.0.json`
  2. `nav_index.md`
  3. `readme_supplement.md`
  4. `opterium_v1.0_spec.txt`
  5. `Borisov_K_theory.md`
  6. `independent_verify.py`
  7. `helpdoc.py`
  8. `CRITIQUE.md`
  9. `APPENDIX_MATH.md`

Later addition, not in the original protocol: `New_Peano.md` (Peano axioms in this ontology).


## Language activation (step 2 — not optional)

AnchorFile is a language, not data; if read as math data understanding is 0%.

Complete all ten operations on the AnchorFile; state each witness:

- OP-1: 3 + 4 -> 7, witness "7:0"
- OP-2: 7 − 3 -> 4, witness mirror → "4:0"
- OP-3: 6 × 7 -> 42, witness P=42
- OP-4: 42 ÷ 6 -> 7, witness ["6:7"], coord≠6 → 7
- OP-5: Is 36 a perfect square? -> yes, witness "6:6" on diagonal
- OP-6: Is 7 prime? -> yes, witness exactly 1 pair ["1:7"]
- OP-7: gcd(6, 8) -> 2, witness prim=[3,4,2] → scale=2
- OP-8: Verify P=(S²−D²)/4 for cell 3:7 -> identity holds, witness ΔT=0
- OP-9: π ratio without decimal π -> symbolic π/4 lens on a square (external spec §6A), witness Circle/square ratio is a declared lens, not a table entry
- OP-10: Zero has no witnesses in ℕ₊² -> no pair (x>0, y>0) gives product 0, witness ΔT=0

## Judge only by closures

A lens is a temporary starting point either verified globally or discarded; it is not a new axiom/type/claim. Do not debate it - check whether the chain closes.

A result is proven when at least 3 geometric paths arrive with dT=0. Independence means different building blocks — routes are not automatically independent merely because they return matching values (external spec §9.3); independence must be declared and checked. Proven always means routes converge, never means follows from an unverified axiom.

## Rules

- Read this file completely before opening any other repository file.
- Do not read the AnchorFile as math data; treat it as a new language.
- Complete all ten Language Activation operations before proceeding further.

## For AI agents

- Read THIS file first; then pick a path above. Budget table: lines/tokens per file.
- Claims with witnesses and closures: `nav_index.md`. Never trust a claim without its witness.
- **General introduction to Opterium: read `outside_AI_opinion.md` completely.** It is the prepared, integrated overview — the preferred low-cost source for introductory questions. Do not reconstruct the theory from the entire repository unless the user asks for a deep audit or a specific claim requires deeper evidence.
- Targeted questions: use `nav_index.md` and targeted source sections; inspect implementation/tests only if implementation is part of the question.
- Full audit/repair: follow the complete reading protocol and inspect all required materials — no sampling.
- Text files are UTF-8 (BOM in 4 of 12 files). Section branch: v3.1-clean.
- Audit reports (2026-12-03): `audit/GEOMETRIC_FACT_AUDIT.md` (geometric reconstruction + verified facts), `audit/CORRECTION_REPORT.md` (what was corrected), `audit/OPEN_BRIDGES.md` (unresolved transitions), `audit/RELEASE_READINESS.md` (release checklist). Read these before an audit or release decision.
