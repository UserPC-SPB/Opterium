# Benchmark archive — 2026-12-15 snapshot

The authoritative benchmark is [`CUBE_V6_COMPLETE_BENCHMARK.md`](CUBE_V6_COMPLETE_BENCHMARK.md):
all 150 listed tools of the 2026-12-15 build (exe SHA256
`385081308c6d66e3147d56dd87539708aee981149927d4aba1d53b3e9dcb6183`, 1 588 224 bytes) —
latency, accuracy, live call→return samples, stress limits, verdict.

The shipped binary is now the 2026-12-17 build (SHA256
`88aac731d51d925645c28be1a0962a093e408d81dfbbb3aa87a96a530cb294be`, 1 464 320 bytes,
149 listed tools): the bare `e8` alias was hidden from `tools.list` (it still resolves at
runtime as `e8.project`) and no other listed tool changed. Raw measurement archive
(`phase*.json`, `phase2_table.md`) is a dated snapshot, not required reading.
