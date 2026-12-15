# Resilient batch-call protocol (for AI agents running tool packets)

## Why — failure modes observed in practice (cube_v6 150-tool benchmark, 2026-12-15)
- A mid-run script crash destroyed an in-memory results dict; completed sections had to be reassembled from console output.
- Verdict mislabeling: RPC-level errors (`{"error": ...}`) live outside `result.isError`; checking only one field reported "OK=150" while some calls actually failed with -32602.
- Argument mappers broke on variable-arity tools (array params, optional-after-required); blind retries would hammer permanent errors.

## The pattern — six principles
1. **Per-item isolation.** Every call wrapped; one bad item never kills the batch.
2. **Deterministic IDs.** `id = packet_index:tool` — stable across runs, no global counters (counters were a bug source).
3. **Streaming JSONL journal.** Each record appended immediately (`{id, attempt, kind, ok, snip}`); a hard crash loses nothing already completed. The journal doubles as resume state.
4. **Single verdict classifier.** One tested function maps a response to a class: `OK | MISSING_ARG(-32602) | NO_METHOD(-32601) | RPC_ERR | TOOL_ERR | TIMEOUT`. Consistent return shape everywhere (a mixed tuple/string shape misclassified everything — the demo caught it by its own ledger).
5. **Health probe + respawn.** Session liveness checked before each item; dead server → respawn, retry the item once, count restarts.
6. **Repair ledger with machine-readable classes and attempt cap=1.** Only repairable classes are retried: `MISSING_ARG`, or `TOOL_ERR` whose message matches `expected arguments|missing`. Repair = deterministic rebuild of args from the tool's reference example (positional + array-aware). Everything else (`garbage input`, `unknown tool`, `domain reject`) → **PERMANENT**, logged for human review — no blind retry.

## Live demo (planted failures, real cube_v6.exe)
8-item packet: 3 clean calls, 2 planted missing-array-arg calls (fourier.fft/dft), 1 garbage literal, 1 unknown tool, 1 domain-reject (40-digit args).
Result: **ledger {OK: 5, PERMANENT: 3}, journal 10 lines, session restarts 0.** The two planted failures were auto-repaired from reference examples and passed on attempt 2 (`repaired_args` recorded in the ledger); the three permanent classes were classified without retries.

Artifacts in this folder: `resilient_batch.py` (reference implementation, runs standalone), `demo_journal.jsonl`, `demo_ledger.json`.
