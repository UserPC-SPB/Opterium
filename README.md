# Opterium — Number ontology and AI software for development

Opterium is a repository with two halves: a **number ontology and theory** equipped with machine-checkable witnesses (`Theory/`), and **AI software for development** (`software/`) — the exact data parser `any_txt_parser` and the MCP gateway `toolfmt` that formats tool outputs to save tokens and gives the agent exact project navigation. How an agent composes these tools into task-specific methods is described in [`ADAPTIVE_METHOD.md`](ADAPTIVE_METHOD.md). The repository is structured for AI consumption first, featuring a reading protocol, claims index, and per-folder AI sections. Correctness is enforced by verification and audit rather than trust.

## Repository map

| Path | What it is | Entry point |
|---|---|---|
| `Theory/ontology_of_number/` | The number ontology: theory, reading guide, claims index | [`README.md`](Theory/ontology_of_number/README.md) — compact reading guide (start here) |
| `Theory/agent-data-circuit/` | Agent Data Circuit (ADC): publisher-side protocol proposal — manifest, schemas, reference server, MCP bridge | [`AI-ENTRY.md`](Theory/agent-data-circuit/AI-ENTRY.md) — cold entry; [`README.md`](Theory/agent-data-circuit/README.md) |
| `software/parsers_for_AI/` | Unified parser `any_txt_parser.exe` (CLI + MCP server) | [`README.md`](software/parsers_for_AI/README.md) — usage; [`software/README.md`](software/README.md) |
| `software/witness_prover/benchmark/CUBE_V6_COMPLETE_BENCHMARK.md` | 423 | ~8 900 |
| `software/witness_prover/` | Self-contained cube_v6 exact-math engine (`cube_v6.exe`, 150 MCP tools, local stdio) | [`README.md`](software/witness_prover/README.md) — product overview; [`CUBE_V6_REFERENCE.md`](software/witness_prover/CUBE_V6_REFERENCE.md) — full reference (structure-only); [`software/README.md`](software/README.md) |
| `software/toolfmt/` | MCP gateway that formats tool outputs and fronts all of an agent's MCP servers (`toolfmt` v3.1.3; Windows x64 binary + Linux x86_64 build — [release asset](https://github.com/UserPC-SPB/Opterium/releases/download/v3.1.3/toolfmt-3.1.3-linux-x86_64.tar.gz)) | [`crates/toolfmt/README.md`](software/toolfmt/crates/toolfmt/README.md) — gateway usage; [`crates/toolfmt/SPEC.md`](software/toolfmt/crates/toolfmt/SPEC.md) — authoritative spec; [`README.md`](software/toolfmt/README.md) — bundled parser docs; [`software/README.md`](software/README.md) |
| `ADAPTIVE_METHOD.md` | Adaptive method architecture: how the agent builds task-specific methods from the available capabilities (toolfmt gateway + any_txt_parser) | — |
| `MANIFEST.md` / `MANIFEST.json` | Cost map for visiting agents: every file's lines/bytes/~tokens and reading mode (safe / structure-only / skip) — consult BEFORE reading anything | [`MANIFEST.md`](MANIFEST.md) (machine-readable: `MANIFEST.json`) |
| `README.md` | This router | — |

## How to read (AI agents)

1. This file — repository map and context budget.
2. [`ADAPTIVE_METHOD.md`](ADAPTIVE_METHOD.md) — adaptive method architecture: how the agent composes the tools into task-specific methods (read this when your task is about tooling or methods).
3. [`Theory/ontology_of_number/README.md`](Theory/ontology_of_number/README.md) — compact reading guide: surface path (one file) or deep path (protocol order).
4. [`Theory/ontology_of_number/nav_index.md`](Theory/ontology_of_number/nav_index.md) — claims index: every claim with witness and closure.
5. [`Theory/agent-data-circuit/AI-ENTRY.md`](Theory/agent-data-circuit/AI-ENTRY.md) — ADC protocol cold entry (only if your task is about data circuits).
6. The documents themselves, chosen by the context budget below.

Convention: **every section folder has its own README with a `For AI agents` section — read it before the folder's content.** Nested snapshot and test-fixture folders are exempt. No surprises by design.

## Verification

Internally audited 2026-10-21 (structure, links, token budgets, artifact/reference claims, AI metadata — all findings fixed) and 2026-12-03 (geometric audit: retired claims removed, independence overstatements corrected, CHSH/S=16 status corrected, residual δ stated consistently, 4/π lens fixed, audit reports in `Theory/ontology_of_number/audit/`). `software/toolfmt/` was added 2026-11-05 (v3.1.2 at the time; the gateway is now v3.1.3) and follows the same conventions. On 2026-12-12 `software/witness_prover/` was replaced: cube_v5 (`cube.exe`, 87 MCP tools) -> cube_v6 (`cube_v6.exe`, 150 MCP tools, stateless: no runtime table).

## For AI agents

### Context budget

| path | lines | ~tokens |
|---|---|---|
| `ADAPTIVE_METHOD.md` | 273 | ~4 300 |
| `Theory/agent-data-circuit/AI-ENTRY.md` | 254 | ~2 700 |
| `Theory/agent-data-circuit/README.md` | 288 | ~3 400 |
| `Theory/agent-data-circuit/SPEC.md` | 1182 | ~12 900 |
| `Theory/ontology_of_number/APPENDIX_MATH.md` | 30 | ~400 |
| `Theory/ontology_of_number/AnchorFile_SuperTable_v1.0.json` | 98 | ~2 600 |
| `Theory/ontology_of_number/Borisov_K_theory.md` | 1845 | ~30 000 |
| `Theory/ontology_of_number/CRITIQUE.md` | 42 | ~1 100 |
| `Theory/ontology_of_number/New_Peano.md` | 361 | ~7 000 |
| `Theory/ontology_of_number/README.md` | 81 | ~1 400 |
| `Theory/ontology_of_number/helpdoc.py` | 1486 | ~17 000 |
| `Theory/ontology_of_number/independent_verify.py` | 521 | ~7 000 |
| `Theory/ontology_of_number/nav_index.md` | 358 | ~5 000 |
| `Theory/ontology_of_number/opterium_v1.0_spec.txt` | 828 | ~13 000 |
| `Theory/ontology_of_number/outside_AI_opinion.md` | 1274 | ~20 000 |
| `Theory/ontology_of_number/readme_supplement.md` | 285 | ~3 900 |
| `software/README.md` | 83 | ~1 400 |
| `software/parsers_for_AI/README.md` | 143 | ~2 100 |
| `software/toolfmt/README.md` | 165 | ~2 400 |
| `software/toolfmt/crates/toolfmt/README.md` | 153 | ~1 700 |
| `software/toolfmt/crates/toolfmt/SPEC.md` | 711 | ~8 800 |
| `software/witness_prover/README.md` | 423 | ~6 100 |
| `software/witness_prover/cube_v6.exe` | — | — |
| `software/witness_prover/CUBE_V6_REFERENCE.md` | 2531 | ~29 400 |

Parser reference docs are budgeted in `software/README.md` (`HELP.md` ~5 050, `FULL_GUIDE.md` ~7 950). The parser binary (6.4 MB) and `software/witness_prover/cube_v6.exe` (1.6 MB) are not text reading targets and are excluded from the token budget.

### Entry points

- Theory: `Theory/ontology_of_number/README.md` → surface (`outside_AI_opinion.md`) or deep path → `nav_index.md` → docs.
- Tools: `software/README.md` → parser, witness, or toolfmt gateway README (`software/toolfmt/crates/toolfmt/README.md`).

### Task routing (mandatory)

| User request | Default source | Escalation |
|---|---|---|
| “What is Opterium?” / general theory overview | Read **all** of `Theory/ontology_of_number/outside_AI_opinion.md` | Open deeper sources only for a specific unresolved detail |
| Explain a named concept/formula | `nav_index.md` + targeted source section | Inspect implementation/tests if implementation is part of the question |
| Verify a mathematical claim | Full dependency chain + definitions/proofs | Independent calculations or formal verification |
| Check what Cube/MCP actually does | Discover the live MCP tool, read canonical help, run the call, preserve raw output | Compare against code/docs; record discrepancies |
| Full cube_v6 tool benchmark / value vs my own arsenal | `software/witness_prover/benchmark/CUBE_V6_COMPLETE_BENCHMARK.md` — self-contained: all 150 tools latency + accuracy + live call→return samples + stress limits + verdict | Raw phase JSONs beside it (archive); untruncated per-tool answers: `CUBE_V6_REFERENCE.md` §9 |
| Full repository audit/repair | The full audit specification | No sampling or shortcuts |

For a general introduction, read `outside_AI_opinion.md` completely. It is the prepared, integrated overview and is the preferred low-cost source for introductory questions. Do not reconstruct the theory from the entire repository unless the user asks for a deep audit or a specific claim requires deeper evidence.

### No surprises

- `Theory/agent-data-circuit/` is a snapshot of github.com/UserPC-SPB/agent-data-circuit (master `ab939aa`) with local link/reference fixes in `rfcs/`, `CONTRIBUTING.md`, and `AGENT-RUNTIME.md`, plus an added `For AI agents` section; its own `LICENSE-CODE` / `LICENSE-DOCS` apply inside. No nested `.git`.
- `_relay/` at repo root is a local agent workspace, gitignored; it may be absent.
- Text files are UTF-8 (many with BOM). Branch: `v3.1-clean`.
- The parser is one unified executable: `software/parsers_for_AI/any_txt_parser.exe` (CLI + MCP); navguard is compiled into it, so there is no separate `navguard.exe`.
- `software/toolfmt/` bundles the parser source as its workspace root crate, so it builds standalone; the shipped `toolfmt.exe` hash is in `software/toolfmt/SHA256SUMS.txt`.


## Resilient batch protocol for AI tool-calls

- Problem: in a packet of N tool calls the first error aborts the whole run; in-memory results die with the process; blind retries hammer permanent errors and mask real ones.
- Method (per item): isolate -> deterministic id (`index:tool`) -> append result to JSONL journal immediately -> single verdict classifier by machine-readable error class -> health-probe respawn of the session -> repair ledger (retry cap=1): only `-32602` / `[ERROR] ... expected arguments|missing` are auto-rebuilt from reference examples; garbage/unknown/domain rejects -> `PERMANENT`, no retry.
- Proof (2026-12-15, live cube_v6): 8-call packet with planted failures -> ledger {OK:5, PERMANENT:3}, journal 10 lines, respawns 0, repaired calls re-verified against reference answers.
- Files: `software/witness_prover/benchmark/{BATCH_PROTOCOL.md, resilient_batch.py, demo_journal.jsonl, demo_ledger.json}`.

## Complete self-contained benchmark of cube_v6 (all 150 tools)

Read `software/witness_prover/benchmark/CUBE_V6_COMPLETE_BENCHMARK.md` for the full picture in one file: identity, environment, methodology, per-tool latency + accuracy table (150/150 verified), stress limits, and an explicit verdict on whether this binary adds value over a model's native arithmetic arsenal. Raw `phase*.json` files next to it are the measurement archive (reproducibility), not required reading — call and return samples for all 150 tools are inside the benchmark file.
