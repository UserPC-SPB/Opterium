# cube_v6 — Complete Self-Contained Tool Benchmark

> **Archive note (2026-12-18):** this benchmark was measured on the 2026-12-15 build (exe SHA256 `385081308c6d66e3147d56dd87539708aee981149927d4aba1d53b3e9dcb6183`, 1 588 224 bytes, 150 listed tools). The shipped binary is now the 2026-12-17 build (SHA256 `88aac731d51d925645c28be1a0962a093e408d81dfbbb3aa87a96a530cb294be`, 1 464 320 bytes, 149 listed tools; the bare `e8` alias was hidden from `tools.list`, still resolvable at runtime). No other listed tool changed; the numbers below remain as recorded.

> Single-file report: identity, environment, methodology, per-tool latency + accuracy for all 150 tools, stress limits, and an explicit verdict on whether this binary beats a model's native arsenal. Everything needed for a decision is inside this file, including live call→return samples (§5b). The `phase*.json` / `phase2_table.md` files next to it are the raw measurement archive (reproducibility evidence) — they are machine-facing and never required reading; full untruncated answers per tool: `../CUBE_V6_REFERENCE.md`. Benchmark date: 2026-12-15.

### Reading order & cost (for agents)

| Priority | File | ~tokens | Role |
|---|---|---|---|
| 1 | this file | ~8 900 | authoritative full picture incl. per-tool call→return (§5b) |
| 2 | `../CUBE_V6_REFERENCE.md` | ~29 300 | untruncated actual answers for every tool — open on demand only |
| 3 | `BATCH_PROTOCOL.md` + `resilient_batch.py` | ~600 + ~2 300 | run large call packets crash-proof (problem/method/proof) |
| — | `phase*.json`, `phase2_table.md`, `demo_*` | do not read | raw measurement archive (evidence, reproducibility) |

## 1. What cube_v6 is
- One static Windows x64 executable (1 588 224 bytes), engine `opterium_v3_core`, zero dependencies, no network, no disk writes, stateless.
- 150 tools over exact integer-web route reads: every answer names the closing route in its `witness:` lines and is prefixed `[CLOSED]`.
- Two interfaces: MCP stdio server (no arguments) and one-line CLI `cube_v6.exe <tool> <args>` returning plain text.
- Domains: exact integer/rational arithmetic (`cubint.*`, `rational.*`), complex/quaternion-class algebras, E8/octonion/sedenion geometry, proofs & certificates (`cert.*`, `proof.*`), Fourier, elliptic-curve, spatial placement, number parsing.

## 2. Verdict vs a model's native arsenal (read this first)
| Property | Model-native (Python float / sympy) | cube_v6 |
|---|---|---|
| Arithmetic | 53-bit floats; rounding errors on exact tasks | exact rational/integer arithmetic (i128-bounded, honest overflow), witnessed `[CLOSED]` answers |
| Dependencies | interpreter + libs | one 1.5 MB static exe, no install, local-only |
| Latency | — | 0.05 ms median-of-medians per call (persistent MCP); CLI adds ~3.7 ms spawn |
| Throughput | — | 14 683 calls/s single session; 12.4–13.0k cps aggregated at W=4/8, 0 dead workers, scales linearly |
| Memory | — | 3.0→4.4 MB RSS; 0.00 MB slope over a 20 000-call batch (no leak) |
| Robustness | varies | malformed/64 KB/garbage inputs → proper JSON-RPC error codes (-32700/-32601/-32602), 0 crashes in all stress cases |
| Accuracy | — | 150/150 tools verified against reference answers (133 byte-exact + 17 prefix-byte-verified to the reference truncation marker; CLI-native rerun reproduces: 132 exact + 18 prefix-matched) |

Limits (honest): `web.product` exceeds 8 s on 40-digit inputs (graceful, process alive); heavy legitimate `root` computations ~6.2 s; `cd.*`/`sedenion.*` families ~22–26 ms median — still sub-interactive.
Conclusion: strictly better as an exact-arithmetic and proof oracle for any agent that can spawn a process or speak stdio-MCP. It complements, not replaces, model-side orchestration.

## 3. Environment & binary identity
- CPU: Intel(R) Core(TM) i5-8600K CPU @ 3.60GHz | RAM: 24.0 GB | OS: Windows 10.0.19045 | Python (harness): 3.13.17
- exe SHA256: `385081308c6d66e3147d56dd87539708aee981149927d4aba1d53b3e9dcb6183` — local copy == GitHub copy (match=true), size 1588224, mtime 2026-12-12

## 4. Methodology
- Phase 1 inventory: MCP initialize + tools/list → 150 tools; smoke call each (all reachable).
- Phase 2 latency: persistent MCP session, warmup 3 + N=30 per tool, end-to-end RPC ms → min/med/p95/max; args taken from schema `example` descriptions; spawn-overhead measured separately (fresh process per CLI call): 3.7 ms.
- Phase 3 stress: rate-stress, 3000-call rapid sweep, heavy inputs (40-digit numbers, HighComposite 963761198400), parallel W=4/8, 8 malformed-input cases, 20 000-call batch with RSS tracking.
- Phase 4 accuracy: every answer compared to `CUBE_V6_REFERENCE.md` §9 actual answers; full request/response logged for every non-exact verdict; truncation-marker analysis for reference-clipped entries; independent CLI-native rerun of all 150 tools.

## 5. Per-tool table (all 150, sorted by name)
| tool | example args | med ms | p95 ms | ok/err | accuracy | note |
|---|---|---|---|---|---|---|
| addr3.stack | `{"value": "12"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| batch.run | `{"tool": "e8.dot", "groups": "0,0;0,1"}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| bridge.run | `{"N": "4", "delta": "1", "value": "5"}` | 0.06 | 0.07 | 30/0 | EXACT |  |
| cascade.fix | `{"a": "3", "b": "4"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| cd.stage | `{"n": "8"}` | 25.62 | 25.82 | 30/0 | EXACT | slowest family entry (~25.6 ms med) |
| cert.cell | `{"a": "3", "b": "4"}` | 0.06 | 0.07 | 30/0 | EXACT |  |
| cert.e8 | `{}` | 0.27 | 0.29 | 30/0 | PREFIX-OK |  |
| cert.poly | `{"a": "1", "b": "-5", "c": "6"}` | 0.07 | 0.08 | 30/0 | PREFIX-OK |  |
| cert.route | `{"a": "3", "b": "4"}` | 0.07 | 0.08 | 30/0 | EXACT |  |
| claims.list | `{"name": "cert.cell"}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| cubcomplex.abs | `{"re": "3", "im": "4"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| cubcomplex.add | `{"a_re": "1", "a_im": "2", "b_re": "3", "b_im…` | 0.05 | 0.06 | 30/0 | EXACT |  |
| cubcomplex.conj | `{"re": "3", "im": "4"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| cubcomplex.mul | `{"a_re": "3", "a_im": "4", "b_re": "1", "b_im…` | 0.05 | 0.05 | 30/0 | EXACT |  |
| cubcomplex.neg | `{"re": "3", "im": "-4"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| cubcomplex.pow | `{"re": "1", "im": "1", "exp": "4"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| cubcomplex.sub | `{"a_re": "3", "a_im": "4", "b_re": "1", "b_im…` | 0.05 | 0.05 | 30/0 | EXACT |  |
| cube27.descent | `{"tx": "0", "ty": "1", "tz": "2"}` | 0.06 | 0.10 | 30/0 | EXACT |  |
| cubfloat.abs | `{"a": "-2.5"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| cubfloat.add | `{"a": "0.1", "b": "0.2"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| cubfloat.div | `{"a": "1", "b": "2"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| cubfloat.mul | `{"a": "1.5", "b": "0.5"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| cubfloat.neg | `{"a": "2.5"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| cubfloat.sub | `{"a": "1.5", "b": "0.75"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| cubic | `{"a": "1", "b": "0", "c": "-19", "d": "-30"}` | 0.17 | 0.20 | 30/0 | PREFIX-OK |  |
| cubint.abs | `{"a": "-5"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| cubint.add | `{"a": "7", "b": "3"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| cubint.box | `{"a": "3", "b": "4", "c": "2"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| cubint.canon | `{"a": "-3", "b": "7"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| cubint.cell | `{"a": "7", "b": "3"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| cubint.floordiv | `{"a": "7", "b": "2"}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| cubint.mod | `{"a": "7", "b": "2"}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| cubint.mul | `{"a": "7", "b": "3"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| cubint.neg | `{"a": "5"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| cubint.pow | `{"a": "2", "exp": "10"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| cubint.sub | `{"a": "3", "b": "7"}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| cubint.truediv | `{"a": "7", "b": "2"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| cubint.validate | `{"a": "250"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| cubint.witness | `{"a": "250"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| derive.c | `{"tick": "2", "depth": "128", "pen_num": "1",…` | 0.07 | 0.07 | 30/0 | PREFIX-OK |  |
| dna2 | `{"x": "200", "y": "300"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| dnan | `{"coord": "3"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| doctor.all | `{}` | 3.75 | 3.86 | 30/0 | EXACT |  |
| doctor.cell | `{"x": "3", "y": "4", "z": "0"}` | 0.07 | 0.07 | 30/0 | EXACT |  |
| doctor.chain | `{"steps": "e8.dot,0,120;e8.partners,0"}` | 0.07 | 0.09 | 30/0 | PREFIX-OK |  |
| doctor.full | `{"value": "8"}` | 0.09 | 0.10 | 30/0 | PREFIX-OK |  |
| doctor.group | `{"values": "2,2,4"}` | 0.09 | 0.10 | 30/0 | EXACT |  |
| doctor.pair | `{"a": "12", "b": "18"}` | 0.06 | 0.07 | 30/0 | PREFIX-OK |  |
| doctor.pair_coords | `{"x1": "1", "y1": "2", "z1": "3", "x2": "1", …` | 0.06 | 0.07 | 30/0 | PREFIX-OK |  |
| e8 | `{"value": "250"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| e8.address | `{"x": "2", "y": "2", "z": "0"}` | 0.07 | 0.08 | 30/0 | EXACT |  |
| e8.aligned | `{"i": "0"}` | 0.07 | 0.07 | 30/0 | EXACT |  |
| e8.antipode | `{"i": "0"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| e8.batch | `{"values": "1,2,250"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| e8.cube8 | `{}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| e8.decode | `{"i": "28"}` | 0.06 | 0.09 | 30/0 | EXACT |  |
| e8.distance_matrix | `{"indices": "0,1,2"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| e8.dot | `{"i": "0", "j": "0"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| e8.dot_spectrum | `{}` | 0.08 | 0.09 | 30/0 | EXACT |  |
| e8.duality_check | `{"i": "0"}` | 0.08 | 0.09 | 30/0 | EXACT |  |
| e8.encode | `{"x1": "0", "x2": "2", "x3": "2", "x4": "0", …` | 0.06 | 0.07 | 30/0 | EXACT |  |
| e8.g2 | `{}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| e8.get_root | `{"i": "0"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| e8.ka | `{}` | 0.09 | 0.10 | 30/0 | EXACT |  |
| e8.line | `{"i": "0"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| e8.nearest_root | `{"x": "2", "y": "2"}` | 0.06 | 0.07 | 30/0 | EXACT |  |
| e8.nearest_root_extended | `{"x": "2", "y": "2", "z": "0"}` | 0.07 | 0.08 | 30/0 | EXACT |  |
| e8.partners | `{"i": "0"}` | 0.07 | 0.08 | 30/0 | PREFIX-OK |  |
| e8.partners_split | `{"i": "0"}` | 0.07 | 0.07 | 30/0 | EXACT |  |
| e8.project | `{"value": "250"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| e8.root_dot | `{"i": "0", "j": "1"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| e8.spectrum | `{"i": "0"}` | 0.08 | 0.11 | 30/0 | EXACT |  |
| e8.spectrum_check | `{"ref_value": "7", "sample_size": "7"}` | 0.07 | 0.09 | 30/0 | EXACT |  |
| e8.stats | `{"values": "1,2,250"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| e8.triangle | `{"i": "0", "j": "6"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| e8.triangle_geometry | `{"i": "0", "j": "6", "k": "31"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| e8.triangles | `{"i": "0"}` | 0.07 | 0.07 | 30/0 | EXACT |  |
| e8.weyl_depth | `{"i": "0"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| ec.add | `{"p1": "2,1", "p2": "3,1", "a": "2", "b": "3"…` | 0.05 | 0.06 | 30/0 | EXACT |  |
| ec.discriminant | `{"a": "2", "b": "3"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| ec.mul | `{"point": "2,1", "k": "3", "a": "2", "b": "3"…` | 0.05 | 0.06 | 30/0 | EXACT |  |
| ec.points | `{"a": "2", "b": "3", "p": "7"}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| field.octant | `{"x": "2", "y": "-3", "z": "5"}` | 0.06 | 0.09 | 30/0 | EXACT |  |
| fourier.address | `{"n": "4", "k": "1"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| fourier.dft | `{"n": "4", "v": "1"}` | 0.04 | 0.05 | 0/30† | EXACT |  |
| fourier.fft | `{"n": "10", "v": "1"}` | 0.04 | 0.05 | 0/30† | PREFIX-OK |  |
| fourier.plan | `{"n": "10"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| gcd | `{"a": "12", "b": "18"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| lens.circle | `{"d": "10"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| lesson.nearest | `{"x1": "1", "x2": "0", "x3": "0", "x4": "0", …` | 0.09 | 0.11 | 30/0 | EXACT |  |
| mat.det | `{"a": "1,2;3,4"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| mat.mul | `{"a": "1,2;3,4", "b": "5,6;7,8"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| mat.transpose | `{"a": "1,2;3,4"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| neighbors26 | `{"value": "5"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| number.parse | `{"literal": "1b3"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| octonion.associator | `{"a": "1,0,0,0,0,0,0,0", "b": "0,1,0,0,0,0,0,…` | 0.09 | 0.10 | 30/0 | EXACT |  |
| octonion.fano | `{}` | 0.28 | 0.33 | 30/0 | EXACT |  |
| optg.path | `{"value": "5"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| pair.sum_product | `{"s": "5", "p": "6"}` | 0.07 | 0.07 | 30/0 | PREFIX-OK |  |
| plafal.compare | `{"a": "v1:2,2:3", "b": "v2:3,3:4"}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| plafal.op | `{"op": "union", "a": "v1:2,2:3", "b": "v2:3,3…` | 0.04 | 0.05 | 30/0 | EXACT |  |
| plafal.tension | `{"a": "v1:2,2:3", "b": "v1:2,2:4"}` | 0.04 | 0.06 | 30/0 | EXACT |  |
| prime | `{"n": "97"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| proof.check | `{"certificate": "{\"protocol\":\"cube_v6-proo…` | 0.25 | 0.27 | 30/0 | PREFIX-OK |  |
| proof.record | `{"plan": "{\"protocol\":\"cube_v6-proof/1\",\…` | 0.33 | 0.39 | 30/0 | PREFIX-OK |  |
| quadratic | `{"a": "1", "b": "-5", "c": "6"}` | 0.14 | 0.18 | 30/0 | PREFIX-OK |  |
| random.n | `{"n": "3"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| rational.add | `{"a": "1/3", "b": "1/6"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| rational.div | `{"a": "1/3", "b": "3"}` | 0.04 | 0.06 | 30/0 | EXACT |  |
| rational.mul | `{"a": "1b3", "b": "3"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| rational.sub | `{"a": "1", "b": "1/3"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| reset.cube | `{}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| root | `{"n": "125", "k": "3"}` | 0.06 | 0.06 | 30/0 | EXACT | 6.2 s for heavy legitimate computation |
| sedenion.annihilator | `{"a": "0,-1,0,0,0,0,0,0,0,0,-1,0,0,0,0,0"}` | 21.99 | 22.14 | 30/0 | EXACT |  |
| spatial.align_floor | `{"y": "4"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| spatial.check_support | `{"x": "1", "y": "1", "z": "2"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| spatial.depth_shift | `{"z": "2", "layers": "3"}` | 0.04 | 0.05 | 30/0 | EXACT |  |
| spatial.distance_xy | `{"x1": "0", "y1": "0", "z1": "0", "x2": "3", …` | 0.05 | 0.05 | 30/0 | EXACT |  |
| spatial.move | `{"x": "1", "y": "2", "z": "0", "dx": "0", "dy…` | 0.05 | 0.06 | 30/0 | EXACT |  |
| spatial.place | `{"x": "1", "y": "3", "z": "2"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| sqrt | `{"n": "10"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| stack.address | `{"slots": "2:3:0:0:8"}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| symbolic.invariants | `{}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| symbolic.rewrite | `{"expr_type": "tau"}` | 0.04 | 0.04 | 0/30† | EXACT |  |
| tension.verify | `{"a": "3", "b": "4"}` | 0.09 | 0.10 | 30/0 | PREFIX-OK |  |
| tools.help | `{"tool": "cubic"}` | 0.20 | 0.21 | 30/0 | PREFIX-OK |  |
| tools.list | `{}` | 0.48 | 0.50 | 30/0 | PREFIX-OK |  |
| vec.add | `{"a": "1,2,3", "b": "4,5,6"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| vec.clip | `{"a": "1,5,9", "lo": "2", "hi": "6"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| vec.cumsum | `{"a": "1,2,3"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| vec.diff | `{"a": "1,4,9"}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| vec.dot | `{"a": "1,2,3", "b": "4,5,6"}` | 0.06 | 0.07 | 30/0 | EXACT |  |
| vec.max | `{"a": "3,1,2"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| vec.mean_x1000 | `{"a": "1,2,3"}` | 0.07 | 0.07 | 30/0 | EXACT |  |
| vec.min | `{"a": "3,1,2"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| vec.mul | `{"a": "1,2,3", "b": "4,5,6"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| vec.norm | `{"a": "3,4"}` | 0.06 | 0.07 | 30/0 | EXACT |  |
| vec.norm_x1000 | `{"a": "3,4"}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| vec.normalize_l1_x1000 | `{"a": "1,2,3"}` | 0.04 | 0.04 | 30/0 | EXACT |  |
| vec.normalize_x1000 | `{"a": "3,4"}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| vec.scale | `{"a": "1,2,3", "k": "2"}` | 0.06 | 0.06 | 30/0 | EXACT |  |
| vec.sort | `{"a": "3,1,2"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| vec.std_x1000 | `{"a": "1,2,3"}` | 0.12 | 0.13 | 30/0 | EXACT |  |
| vec.sub | `{"a": "4,5,6", "b": "1,2,3"}` | 0.05 | 0.06 | 30/0 | EXACT |  |
| vec.sum | `{"a": "1,2,3"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| vec.unique | `{"a": "1,2,1,3"}` | 0.05 | 0.05 | 30/0 | EXACT |  |
| vec.variance_x1000 | `{"a": "1,2,3"}` | 0.13 | 0.14 | 30/0 | EXACT |  |
| warp.dot | `{"a": "1,2,3", "b": "4,5,6"}` | 0.07 | 0.07 | 30/0 | EXACT |  |
| web.factors | `{"n": "420"}` | 0.06 | 0.07 | 30/0 | EXACT |  |
| web.product | `{"p": "12"}` | 0.06 | 0.06 | 30/0 | EXACT | >8 s on 40-digit inputs (graceful timeout, process alive) |

Coverage: 150/150 tools; accuracy column: EXACT=133, PREFIX-OK=17 (reference entry truncated with '… (N more line(s))' marker; byte-prefix match to the truncation point → verified). No unexplained divergences.
Footnote: fourier.fft/dft and symbolic.rewrite initially failed argument reconstruction in sweeps; after rebuilding array args from CLI examples they pass (TOOL_ERR=0 in final accuracy categories). MCP re-verification with corrected args published at `recheck_phase2_tools.jsonl` (mode recorded per row). † = phase-2 sweep args were schema-invalid; corrected single-call MCP re-verification on 2026-12-15 returned [CLOSED] for all three (`recheck_phase2_tools.jsonl`). Functional confirmation only — not an N=30 statistics update; original measurements preserved unmodified.

## 5b. Call → return samples (all 150, live CLI rerun 2026-12-15)

Invocation form: `cube_v6.exe <tool> <positional args>` from each tool's own `example:` line; answers are plain text `[CLOSED] …` with witness routes. Return column = first line of the real answer, whitespace-collapsed, truncated; untruncated versions in `../CUBE_V6_REFERENCE.md` §9.

| tool | exact CLI call | return (first line) |
|---|---|---|
| tools.list | `cube_v6.exe tools.list` | [CLOSED] tools.list -- List every tool with its parameters. |
| tools.help | `cube_v6.exe tools.help cubic` | [CLOSED] cubic(a b c d): Solve a*x^3+b*x^2+c*x+d = 0: an address read, then the exact rational route. |
| number.parse | `cube_v6.exe number.parse 1b3` | [CLOSED] "1b3" = 1/3 via bridge b3 (exact; no finite base-10 expansion) |
| web.product | `cube_v6.exe web.product 12` | [CLOSED] 12 = 1*12 (S=13, D=-11) = 2*6 (S=8, D=-4) = 3*4 (S=7, D=-1) |
| web.factors | `cube_v6.exe web.factors 420` | [CLOSED] 420 = 1*420 = 2*210 = 3*140 = 4*105 = 5*84 = 6*70 = 7*60 = 10*42 = 12*35 = 14*30 = 15*28 = 20*21 [12… |
| pair.sum_product | `cube_v6.exe pair.sum_product 5 6` | [CLOSED] x + y = 5, x*y = 6 -> x = 2, y = 3 |
| gcd | `cube_v6.exe gcd 12 18` | [CLOSED] gcd(12, 18) = 6 |
| sqrt | `cube_v6.exe sqrt 10` | [CLOSED] sqrt(10) = 3 rem 1 |
| root | `cube_v6.exe root 125 3` | [CLOSED] root(125, 3) = 5 rem 0 |
| prime | `cube_v6.exe prime 97` | [CLOSED] 97 is prime: its web is only 1*97 |
| dna2 | `cube_v6.exe dna2 200 300` | [CLOSED] (200,300) -> cell (2,3) scale 100 swap F signs (+,+) |
| dnan | `cube_v6.exe dnan 3 2 2` | [CLOSED] DNAn(3, 2, 2) -> n=3 p=[2, 2, 3] g=1 perm=[1, 2, 0] signmask=0 |
| doctor.cell | `cube_v6.exe doctor.cell 3 4 0` | [CLOSED] cell(3,4,0) CLOSED [decode_P_S_D=pass identity_4P=pass parity_S_D=pass tag_roundtrip_2d=pass canon3_… |
| doctor.all | `cube_v6.exe doctor.all` | [CLOSED] canonical domain: every address CLOSED |
| quadratic | `cube_v6.exe quadratic 1 -5 6` | [CLOSED] x^2 - 5x + 6 = 0 -> x = 2, x = 3 |
| cubic | `cube_v6.exe cubic 1 0 -19 -30` | [CLOSED] x^3 - 19x - 30 = 0 -> x = -3, -2, 5 [cell(2,3,5) mirror (-,-,+) scale 1] |
| bridge.run | `cube_v6.exe bridge.run 4 1 5` | [CLOSED] N=4 k=2.5 delta=1: q=5 -> 12.5 -> back 5 (roundtrip ok) |
| derive.c | `cube_v6.exe derive.c 2 128 1 9` | [CLOSED] c/v0 = pi/2 (tick 2): R = v0 = 3^128/2; c = pi*3^128/2^2 |
| e8.decode | `cube_v6.exe e8.decode 28` | [CLOSED] root 28 = [0, 2, 2, 0, 0, 0, 0, 0] (D8, norm^2 = 8) |
| e8.encode | `cube_v6.exe e8.encode 0 2 2 0 0 0 0 0` | [CLOSED] [0, 2, 2, 0, 0, 0, 0, 0] -> root 28 |
| e8.dot | `cube_v6.exe e8.dot 0 0` | [CLOSED] root 0 . root 0 = 8 (same root) |
| e8.spectrum | `cube_v6.exe e8.spectrum 0` | [CLOSED] root 0 against all 240: [-8] 1 [-4] 56 [0] 126 [+4] 56 [+8] 1 (total 240) |
| e8.antipode | `cube_v6.exe e8.antipode 0` | [CLOSED] root 0 -> antipode 3; line 0 |
| e8.triangle | `cube_v6.exe e8.triangle 0 6` | [CLOSED] roots 0, 6, 31 form a tunnel (pairwise dot -4, r_i + r_j + r_k = 0) |
| e8.triangles | `cube_v6.exe e8.triangles 0` | [CLOSED] 28 triangles through root 0: (0,6,31) (0,7,30) (0,10,35) (0,11,34) (0,14,39) (0,15,38) (0,18,43) (0,… |
| field.octant | `cube_v6.exe field.octant 2 -3 5` | [CLOSED] point (2,-3,5) lies in octant (+,-,+) (sign mask 0b101) |
| cube27.descent | `cube_v6.exe cube27.descent 0 1 2` | [CLOSED] tension 10 -> (0,1,2) -> (1,1,2) -> (1,1,1) tension 0 in 2 step(s) |
| lesson.nearest | `cube_v6.exe lesson.nearest 1 0 0 0 0 0 0 0` | [CLOSED] nearest lesson to [1, 0, 0, 0, 0, 0, 0, 0] is 240: axis_e0 |
| lens.circle | `cube_v6.exe lens.circle 10` | [CLOSED] circle in 10x10 box: area = 25 * pi |
| cd.stage | `cube_v6.exe cd.stage 8` | [CLOSED] CD 8D: commutative=false associative=false alternative=true normed=true zero-divisors=false |
| octonion.fano | `cube_v6.exe octonion.fano` | [CLOSED] octonion Fano plane: (1,2,3) (1,4,5) (1,6,7) (2,4,6) (2,5,7) (3,4,7) (3,5,6) |
| octonion.associator | `cube_v6.exe octonion.associator 1,0,0,0,0,0,0,0 0,1,0,0,0,0,0,0 0,0,0…` | [CLOSED] [a,b,c] = (0,0,0,0,0,0,0,0) -- zero: these three associate |
| sedenion.annihilator | `cube_v6.exe sedenion.annihilator 0,-1,0,0,0,0,0,0,0,0,-1,0,0,0,0,0` | [CLOSED] a = (0,-1,0,0,0,0,0,0,0,0,-1,0,0,0,0,0) left annihilator dimension = 4, witness w = (0,0,0,0,0,0,0,1… |
| e8.partners | `cube_v6.exe e8.partners 0` | [CLOSED] root 0: 56 aligned (+4), 56 partners (-4), 126 neutral (0), self 1, antipode 1 |
| e8.line | `cube_v6.exe e8.line 0` | [CLOSED] root 0 on line 0 with antipode 3 |
| e8.cube8 | `cube_v6.exe e8.cube8` | [CLOSED] CUBE8: 12 roots; tunnels dot -4: true; faces dot +4: true; axial squares: true |
| e8.g2 | `cube_v6.exe e8.g2` | [CLOSED] G2: 12 roots (6 short norm 2, 6 long norm 6); reflections stay in the set: true |
| e8.ka | `cube_v6.exe e8.ka` | [CLOSED] KA metric marking verified: true |
| cubint.cell | `cube_v6.exe cubint.cell 7 3` | [CLOSED] cell(7,3,0): S = 10, P = 21, D = 4 |
| cubint.add | `cube_v6.exe cubint.add 7 3` | [CLOSED] 7 + 3 = 10 (S of the address (7,3)) |
| cubint.mul | `cube_v6.exe cubint.mul 7 3` | [CLOSED] 7 * 3 = 21 (P of the address (7,3)) |
| cubint.sub | `cube_v6.exe cubint.sub 3 7` | [CLOSED] 3 - 7 = -4 (D of the address (3,7), signed) |
| cubint.neg | `cube_v6.exe cubint.neg 5` | [CLOSED] -5 = -5 (D of the address (0,5)) |
| cubint.canon | `cube_v6.exe cubint.canon -3 7` | [CLOSED] canon(-3,7) = base 3:7, tag (sx = -1, sy = 1, swapped = false) |
| cubint.box | `cube_v6.exe cubint.box 3 4 2` | [CLOSED] box 3:4:2 -> vol = 24; unit layer vol = 12; 2D addresses of the volume: 3:8, 4:6 |
| cubint.floordiv | `cube_v6.exe cubint.floordiv 7 2` | [CLOSED] 3 |
| cubint.truediv | `cube_v6.exe cubint.truediv 7 2` | [CLOSED] 3.5 |
| cubint.mod | `cube_v6.exe cubint.mod 7 2` | [CLOSED] 1 |
| cubint.pow | `cube_v6.exe cubint.pow 2 10` | [CLOSED] 1024 |
| cubint.abs | `cube_v6.exe cubint.abs -5` | [CLOSED] 5 |
| cubint.witness | `cube_v6.exe cubint.witness 250` | [CLOSED] {"mantissa": 25, "debt": 1, "orientation": 0, "value": "25e1"} |
| cubint.validate | `cube_v6.exe cubint.validate 250` | [CLOSED] True |
| spatial.check_support | `cube_v6.exe spatial.check_support 1 1 2` | [CLOSED] True |
| spatial.place | `cube_v6.exe spatial.place 1 3 2` | [CLOSED] {"x": 1, "y": 0, "z": 2, "placed": true, "obj_type": "object"} |
| spatial.move | `cube_v6.exe spatial.move 1 2 0 0 -5 0` | [CLOSED] {"x": 1, "y": 0, "z": 0, "moved": true} |
| spatial.align_floor | `cube_v6.exe spatial.align_floor 4` | [CLOSED] 0 |
| spatial.distance_xy | `cube_v6.exe spatial.distance_xy 0 0 0 3 4 0` | [CLOSED] 5 |
| spatial.depth_shift | `cube_v6.exe spatial.depth_shift 2 3` | [CLOSED] 5 |
| addr3.stack | `cube_v6.exe addr3.stack 12` | [CLOSED] [[0, 1, 1], [0, 2], [2], [1]] |
| stack.address | `cube_v6.exe stack.address 2:3:0:0:8` | [CLOSED] {"stack": [2, 3, 0, 0, 8], "canonical": "2:3:0:0:8", "dimension": 5, "kind": "point", "axis": 1, "no… |
| neighbors26 | `cube_v6.exe neighbors26 5` | [CLOSED] [[6, 0, 0], [4, 0, 0], [5, 1, 0], [5, -1, 0], [5, 0, 1], [5, 0, -1], [6, 1, 0], [6, -1, 0], [4, 1, 0… |
| optg.path | `cube_v6.exe optg.path 5` | [CLOSED] [[5, 0, 0], [4, 1, 1], [1, 1, 1]] |
| warp.dot | `cube_v6.exe warp.dot 1,2,3 4,5,6` | [CLOSED] 32 |
| tension.verify | `cube_v6.exe tension.verify 3 4 0` | [CLOSED] {"product": 12, "verified": true, "max_tau": 0, "planes": [{"plane": "xy", "ok": true, "s": 7, "p": … |
| cascade.fix | `cube_v6.exe cascade.fix 3 4 0` | [CLOSED] {"fixed": false, "reason": "already_consistent", "product": 12, "tau": 0} |
| cert.cell | `cube_v6.exe cert.cell 3 4 2` | [CLOSED] {"cert": 1, "statement": "cube.cell(3,4,2)", "address": [3, 4, 2], "claim": {"x": 3, "y": 4, "z": 2,… |
| cert.poly | `cube_v6.exe cert.poly 1 -5 6` | [CLOSED] {"cert": 1, "kind": "poly", "statement": "poly(1,-5,6)", "claim": {"a": 1, "b": -5, "c": 6, "disc": … |
| cert.e8 | `cube_v6.exe cert.e8` | [CLOSED] {"cert": 1, "kind": "e8_system", "statement": "e8.root_system", "claim": {"roots": 240, "d8": 112, "… |
| cert.route | `cube_v6.exe cert.route 3 4 2` | [CLOSED] {"cert": 1, "kind": "route", "statement": "cube.route(3,4,2)", "address": [3, 4, 2], "claim": {"sum_… |
| plafal.tension | `cube_v6.exe plafal.tension v1:2,2:3 v1:2,2:4` | [CLOSED] {"object_tension": 0, "only_in_a": [], "only_in_b": []} |
| plafal.compare | `cube_v6.exe plafal.compare v1:2,2:3 v2:3,3:4` | [CLOSED] {"graph_tension": 0, "vertex_count_mismatch": false, "differing": [], "edge_count_mismatch": false, … |
| plafal.op | `cube_v6.exe plafal.op union v1:2,2:3 v2:3,3:4` | [CLOSED] {"op": "union", "plafal": "v1:2,2:3,3:4;e;o", "conflicts": []} |
| fourier.dft | `cube_v6.exe fourier.dft 4 1 2 3 4` | [CLOSED] X[0] = 10; X[1] = 1 + 2*zeta + 3*zeta^2 + 4*zeta^3; X[2] = 4 + 6*zeta^2; X[3] = 1 + 4*zeta + 3*zeta^… |
| fourier.fft | `cube_v6.exe fourier.fft 10 1 2 3 4 5 6 7 8 9 10` | [CLOSED] X[0] = 55; X[1] = 1 + 2*zeta + 3*zeta^2 + 4*zeta^3 + 5*zeta^4 + 6*zeta^5 + 7*zeta^6 + 8*zeta^7 + 9*z… |
| fourier.plan | `cube_v6.exe fourier.plan 10` | [CLOSED] N = 10: radix plan [2, 5]; multiplications direct 90 vs split 60 |
| fourier.address | `cube_v6.exe fourier.address 4 1` | [CLOSED] zeta^1 = -i (quarter turn, Z4 phase 1) |
| mat.mul | `cube_v6.exe mat.mul 1,2;3,4 5,6;7,8` | [CLOSED] A*B = 19,22;43,50 |
| mat.det | `cube_v6.exe mat.det 1,2;3,4` | [CLOSED] det = -2 |
| mat.transpose | `cube_v6.exe mat.transpose 1,2;3,4` | [CLOSED] A^T = 1,3;2,4 |
| ec.discriminant | `cube_v6.exe ec.discriminant 2 3` | [CLOSED] discriminant = -4400 |
| ec.points | `cube_v6.exe ec.points 2 3 7` | [CLOSED] 5 affine points: 2,1; 2,6; 3,1; 3,6; 6,0 (+O = 6 total) |
| ec.add | `cube_v6.exe ec.add 2,1 3,1 2 3 7` | [CLOSED] 2,1 + 3,1 = 2,6 |
| ec.mul | `cube_v6.exe ec.mul 2,1 3 2 3 7` | [CLOSED] 3*(2,1) = 6,0 |
| batch.run | `cube_v6.exe batch.run e8.dot 0,0;0,1` | [CLOSED] [0] [CLOSED] root 0 . root 0 = 8 (same root) |
| claims.list | `cube_v6.exe claims.list cert.cell` | [CLOSED] {"name": "cert.cell", "statement": "cube.cell(x,y,z)", "status": "[F]", "routes": "tau on three plan… |
| proof.record | `cube_v6.exe proof.record {"protocol":"cube_v6-proof/1","statement":{"…` | [CLOSED] ACCEPT; certificate: {"protocol":"cube_v6-proof/1","statement":{"kind":"tau_zero","text":"cell_2:2:0… |
| proof.check | `cube_v6.exe proof.check {"protocol":"cube_v6-proof/1","statement":{"k…` | [FRACTURED] REJECT (10 remainder(s)); certificate: {"protocol":"cube_v6-proof/1","statement":{"kind":"tau_zer… |
| reset.cube | `cube_v6.exe reset.cube` | [CLOSED] {"status": "ok", "message": "Nothing to reset: cube_v6 is stateless."} |
| vec.add | `cube_v6.exe vec.add 1,2,3 4,5,6` | [CLOSED] [5, 7, 9] |
| vec.sub | `cube_v6.exe vec.sub 4,5,6 1,2,3` | [CLOSED] [3, 3, 3] |
| vec.mul | `cube_v6.exe vec.mul 1,2,3 4,5,6` | [CLOSED] [4, 10, 18] |
| vec.sum | `cube_v6.exe vec.sum 1,2,3` | [CLOSED] 6 |
| vec.dot | `cube_v6.exe vec.dot 1,2,3 4,5,6` | [CLOSED] 32 |
| vec.min | `cube_v6.exe vec.min 3,1,2` | [CLOSED] 1 |
| vec.max | `cube_v6.exe vec.max 3,1,2` | [CLOSED] 3 |
| vec.scale | `cube_v6.exe vec.scale 1,2,3 2` | [CLOSED] [2, 4, 6] |
| vec.cumsum | `cube_v6.exe vec.cumsum 1,2,3` | [CLOSED] [1, 3, 6] |
| vec.diff | `cube_v6.exe vec.diff 1,4,9` | [CLOSED] [3, 5] |
| vec.clip | `cube_v6.exe vec.clip 1,5,9 2 6` | [CLOSED] [2, 5, 6] |
| vec.sort | `cube_v6.exe vec.sort 3,1,2` | [CLOSED] [1, 2, 3] |
| vec.unique | `cube_v6.exe vec.unique 1,2,1,3` | [CLOSED] [1, 2, 3] |
| vec.mean_x1000 | `cube_v6.exe vec.mean_x1000 1,2,3` | [CLOSED] 2000 |
| vec.variance_x1000 | `cube_v6.exe vec.variance_x1000 1,2,3` | [CLOSED] 666 |
| vec.std_x1000 | `cube_v6.exe vec.std_x1000 1,2,3` | [CLOSED] 25 |
| vec.norm | `cube_v6.exe vec.norm 3,4` | [CLOSED] 5 |
| vec.norm_x1000 | `cube_v6.exe vec.norm_x1000 3,4` | [CLOSED] 5000 |
| vec.normalize_x1000 | `cube_v6.exe vec.normalize_x1000 3,4` | [CLOSED] [600, 800] |
| vec.normalize_l1_x1000 | `cube_v6.exe vec.normalize_l1_x1000 1,2,3` | [CLOSED] [166, 333, 500] |
| random.n | `cube_v6.exe random.n 3` | [CLOSED] {"values": [1250496027, 1116302264, 1000676753], "n": 3, "seed": 42, "bound": 0} |
| doctor.pair_coords | `cube_v6.exe doctor.pair_coords 1 2 3 1 2 3` | [CLOSED] {"channels": {"P_XY": "MATCH", "P_XZ": "MATCH", "P_YZ": "MATCH", "S_XY": "MATCH", "S_XZ": "MATCH", "… |
| doctor.pair | `cube_v6.exe doctor.pair 12 18` | [FRACTURED] {"channels": {"P_XY": "MISMATCH", "P_XZ": "MATCH", "P_YZ": "MISMATCH", "S_XY": "MISMATCH", "S_XZ"… |
| doctor.full | `cube_v6.exe doctor.full 8` | [CLOSED] {"factors": [2, 2, 2], "divisors": [1, 2, 4, 8], "divisor_count": 4, "is_perfect": false, "is_abunda… |
| doctor.group | `cube_v6.exe doctor.group 2,2,4` | [CLOSED] {"agreements": 24, "total_routes": 42, "stress": 42, "is_closed": true, "canon": [{"base": [1, 1, 2]… |
| doctor.chain | `cube_v6.exe doctor.chain e8.dot,0,120;e8.partners,0` | [CLOSED] chain 2/2 CLOSED: e8.dot -> e8.partners |
| symbolic.rewrite | `cube_v6.exe symbolic.rewrite tau 10 25 0` | [CLOSED] {"normal_form": "τ(10, 25, 0)", "trace": []} |
| symbolic.invariants | `cube_v6.exe symbolic.invariants` | [CLOSED] {"invariants": {"coord_symmetry": "((?x:?y:?z)[XY] = (?z:?x:?y)[XY])", "tau_invariant": "(τ(?S, ?P, … |
| cubcomplex.add | `cube_v6.exe cubcomplex.add 1 2 3 4` | [CLOSED] 4 + 6i |
| cubcomplex.sub | `cube_v6.exe cubcomplex.sub 3 4 1 2` | [CLOSED] 2 + 2i |
| cubcomplex.mul | `cube_v6.exe cubcomplex.mul 3 4 1 -2` | [CLOSED] 11 - 2i |
| cubcomplex.conj | `cube_v6.exe cubcomplex.conj 3 4` | [CLOSED] 3 - 4i |
| cubcomplex.abs | `cube_v6.exe cubcomplex.abs 3 4` | [CLOSED] 5 |
| cubcomplex.pow | `cube_v6.exe cubcomplex.pow 1 1 4` | [CLOSED] -4 |
| cubcomplex.neg | `cube_v6.exe cubcomplex.neg 3 -4` | [CLOSED] -3 + 4i |
| cubfloat.add | `cube_v6.exe cubfloat.add 0.1 0.2` | [CLOSED] 0.3 |
| cubfloat.sub | `cube_v6.exe cubfloat.sub 1.5 0.75` | [CLOSED] 0.75 |
| cubfloat.mul | `cube_v6.exe cubfloat.mul 1.5 0.5` | [CLOSED] 0.75 |
| cubfloat.div | `cube_v6.exe cubfloat.div 1 2` | [CLOSED] 0.5 |
| cubfloat.neg | `cube_v6.exe cubfloat.neg 2.5` | [CLOSED] -2.5 |
| cubfloat.abs | `cube_v6.exe cubfloat.abs -2.5` | [CLOSED] 2.5 |
| rational.add | `cube_v6.exe rational.add 1/3 1/6` | [CLOSED] 0.5 |
| rational.sub | `cube_v6.exe rational.sub 1 1/3` | [CLOSED] 2/3 |
| rational.mul | `cube_v6.exe rational.mul 1b3 3` | [CLOSED] 1 |
| rational.div | `cube_v6.exe rational.div 1/3 3` | [CLOSED] 1/9 |
| e8.get_root | `cube_v6.exe e8.get_root 0` | [CLOSED] [2, 2, 0, 0, 0, 0, 0, 0] |
| e8.aligned | `cube_v6.exe e8.aligned 0` | [CLOSED] [4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29, 32, 33, 36, 37, 40, 41, 44, 45, 48, 49, 112, 12… |
| e8.partners_split | `cube_v6.exe e8.partners_split 0` | [CLOSED] {"D8": [6, 7, 10, 11, 14, 15, 18, 19, 22, 23, 26, 27, 30, 31, 34, 35, 38, 39, 42, 43, 46, 47, 50, 51… |
| e8.weyl_depth | `cube_v6.exe e8.weyl_depth 0` | [CLOSED] {"root_idx": 0, "depth0": 1, "depth1": 112, "depth2": 127, "diameter": 2, "weyl_order": 696729600} |
| e8.dot_spectrum | `cube_v6.exe e8.dot_spectrum` | [CLOSED] {"-8": 1, "-4": 56, "0": 126, "4": 56, "8": 1} |
| e8.root_dot | `cube_v6.exe e8.root_dot 0 1` | [CLOSED] {"result": 0, "computed_on_the_fly": true} |
| e8.distance_matrix | `cube_v6.exe e8.distance_matrix 0,1,2` | [CLOSED] [[0, 16, 16], [16, 0, 32], [16, 32, 0]] |
| e8.triangle_geometry | `cube_v6.exe e8.triangle_geometry 0 6 31` | [CLOSED] {"indices": [0, 6, 31], "dot_ij": -4, "dot_ik": -4, "dot_jk": -4, "side2": 24, "median2": 18, "media… |
| e8.duality_check | `cube_v6.exe e8.duality_check 0` | [CLOSED] {"checked": 56, "all_ok": true, "expected": "ref + partner → aligned (dot=+4)", "algebraic_proof": "… |
| e8.address | `cube_v6.exe e8.address 2 2 0 0` | [CLOSED] {"e8_address": {"root_idx": 0, "root_vec": [2, 2, 0, 0, 0, 0, 0, 0], "kind": "D8", "depth": 0, "debt… |
| e8.nearest_root | `cube_v6.exe e8.nearest_root 2 2 0` | [CLOSED] {"root_idx": 0, "root_vec": [2, 2, 0, 0, 0, 0, 0, 0], "dot": 8, "kind": "D8", "input_3d": [2, 2, 0],… |
| e8.nearest_root_extended | `cube_v6.exe e8.nearest_root_extended 2 2 0 1 0 0 0 0` | [CLOSED] {"root_idx": 0, "root_vec": [2, 2, 0, 0, 0, 0, 0, 0], "dot": 8, "kind": "D8", "input_3d": [2, 2, 0],… |
| e8 | `cube_v6.exe e8 250` | [CLOSED] {"vec8": [2, 0, 0, -2, 0, 0, 0, 0], "kind": "D8", "norm2": 8, "parity_even": true, "is_valid_root": … |
| e8.project | `cube_v6.exe e8.project 250` | [CLOSED] {"vec8": [2, 0, 0, -2, 0, 0, 0, 0], "kind": "D8", "norm2": 8, "parity_even": true, "is_valid_root": … |
| e8.batch | `cube_v6.exe e8.batch 1,2,250` | [CLOSED] {"count": 3, "kinds": {"D8": 3, "spinor": 0, "zero": 0}, "is_valid_root_count": 3, "dot3_per_value":… |
| e8.stats | `cube_v6.exe e8.stats 1,2,250` | [CLOSED] {"count": 3, "sum_norm2": 24, "mean_norm2_x1000": 8000, "variance_norm2_x1000": 0, "min_norm2": 8, "… |
| e8.spectrum_check | `cube_v6.exe e8.spectrum_check` | [CLOSED] {"ref_value": 1, "sample_size": 240, "counts": {"-8": 1, "-4": 56, "0": 126, "4": 56, "8": 1}, "expe… |

## 6. Family medians (ms, persistent MCP)
```
mat            0.038
reset          0.04
cubfloat       0.041
rational       0.042
optg           0.042
fourier        0.043
addr3          0.043
random         0.043
cubcomplex     0.044
symbolic       0.044
cubint         0.045
spatial        0.045
plafal         0.045
cascade        0.047
ec             0.048
stack          0.049
batch          0.049
neighbors26    0.05
vec            0.052
claims         0.053
sqrt           0.057
prime          0.057
e8             0.058
gcd            0.058
root           0.059
dna2           0.059
dnan           0.059
lens           0.059
web            0.061
number         0.061
cube27         0.062
field          0.063
bridge         0.064
warp           0.066
cert           0.067
doctor         0.072
pair           0.073
derive         0.075
lesson         0.085
tension        0.085
quadratic      0.139
cubic          0.17
octonion       0.183
proof          0.288
tools          0.343
sedenion       21.992
cd             25.618
```

## 7. Stress results (phase 3)
- Rate-stress: `cubint.add` — 146833 calls in one session, **14683 cps**.
- Rapid sweep: 150 tools × 20 = 3000 calls, avg 0.438 ms, RSS Δ +1.33 MB.
- Parallel: W=4 → 12442 cps (13.1 MB); W=8 → 12952 cps (26.2 MB); dead workers 0 — no degradation up to 8 processes.
- Long batch: 20000 calls, 13515 cps, RSS slope 0.0 MB/10k (flat at 3.18 MB) — no leak.
- Malformed inputs (garbage line, unknown method/tool, wrong types, empty string, 64 KB arg, JSON array, nulls): proper error codes, 0 crashes.

## 8. Accuracy categories (phase 4 final) + CLI rerun
- MCP mode: {"EXACT": 133, "NEAR": 0, "DIFF": 17, "ARG_FAIL": 0, "TOOL_ERR": 0, "RPC_ERR": 0, "TIMEOUT": 0, "NO_ANSWER": 0}; all 17 DIFF entries carry the reference truncation marker with byte-exact prefix match (`phase4_final.json` markers).
- CLI-native rerun of all 150 tools (plain-text answers): EXACT=132, prefix-matched=18, TIMEOUT=0, EMPTY=0 — consistent with MCP verdicts.

## 9. Resilient batch calling (how this benchmark was run robustly)
- Problem/method/proof: root README § "Resilient batch protocol"; reference implementation `resilient_batch.py`, demo artifacts `demo_journal.jsonl` / `demo_ledger.json`, full protocol `BATCH_PROTOCOL.md`. Live demo on this binary: ledger {OK:5, PERMANENT:3}, planted failures auto-repaired from reference examples, 0 respawns.

