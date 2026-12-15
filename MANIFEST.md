# MANIFEST

Cost map for visiting AI agents. Before reading anything in this repo, consult this manifest to know where each file is, how big it is, what it costs in tokens, and whether you may read it fully (`safe`), only by structure/targeted windows (`structure-only`), or not at all (`skip`). Generated 2026-12-12 on branch `v3.1-clean`; machine-readable twin: `MANIFEST.json`.

> **Token budget.** `~tokens` is `bytes // 4` — an average, not a bound. Measured on this snapshot with a real BPE tokenizer (cl100k_base): 650 text files, 1 537 155 actual vs 1 448 515 estimated (1.06x overall), but 78 files exceed the estimate by more than 1.5x and 5 by more than 2x (worst above 1 KB: 2.13x); the theory zone is 153 361 actual vs 138 170 estimated (+11%). A byte-level tokenizer emits at most one token per byte, so the exact `bytes` column is the hard upper bound: when an allocation must be safe, budget from bytes, not from `~tokens`.

## Zone summary

| zone | files | KB | ~tokens | safe | structure-only | skip | how to read |
|---|---|---|---|---|---|---|---|
| root | 3 | 25.2 | 6429 | 2 | 0 | 1 | read the 3 root docs; everything else lives in the zones below |
| software/toolfmt | 267 | 6772.3 | 346546 | 129 | 5 | 133 | Rust tool + its source/tests; read src/docs, skip binaries and fixtures |
| software/parsers_for_AI | 200 | 7955.5 | 262916 | 71 | 5 | 124 | parser tool + tests/docs; skip the .exe and fixture data |
| software/witness_prover | 3 | 1689.6 | 35469 | 1 | 1 | 1 | 3 files; CUBE_V6_REFERENCE.md is structure-only, read by headings |
| Theory/agent-data-circuit | 159 | 1028.5 | 235015 | 144 | 2 | 13 | theory + agent circuit notes; large docs are structure-only |
| Theory/ontology_of_number | 21 | 553.3 | 141640 | 17 | 4 | 0 | number-ontology theory; large docs are structure-only |
| software | 1 | 5.6 | 1441 | 1 | 0 | 0 | top-level software/ file (README); read fully |

## Zone: root

| path | L | KB | ~tok | mode |
|---|---|---|---|---|
| .gitignore | - | 0.1 | - | skip (git config) |
| ADAPTIVE_METHOD.md | 273 | 16.7 | 4278 | safe |
| README.md | 89 | 8.4 | 2151 | safe |

## Zone: software/toolfmt

| path | L | KB | ~tok | mode |
|---|---|---|---|---|
| software/toolfmt/.cargo/config.toml | 7 | 0.5 | 117 | safe |
| software/toolfmt/.gitattributes | 14 | 0.7 | 168 | safe |
| software/toolfmt/.gitignore | 13 | 0.2 | 57 | safe |
| software/toolfmt/Cargo.lock | - | 38.8 | - | skip (lockfile) |
| software/toolfmt/Cargo.toml | 43 | 1.1 | 292 | safe |
| software/toolfmt/HELP.md | 239 | 19.9 | 5099 | safe |
| software/toolfmt/LICENSE | 21 | 1.1 | 270 | safe |
| software/toolfmt/README.md | 165 | 9.5 | 2434 | safe |
| software/toolfmt/SHA256SUMS.txt | 2 | 0.2 | 43 | safe |
| software/toolfmt/build_release.bat | 9 | 0.5 | 136 | safe |
| software/toolfmt/build_test.bat | 4 | 0.2 | 41 | safe |
| software/toolfmt/crates/navguard/Cargo.toml | 21 | 0.5 | 120 | safe |
| software/toolfmt/crates/navguard/HELP.md | 59 | 3.2 | 816 | safe |
| software/toolfmt/crates/navguard/src/api.rs | 1051 | 36.4 | 9311 | safe |
| software/toolfmt/crates/navguard/src/api/tests.rs | 740 | 24.4 | 6243 | safe |
| software/toolfmt/crates/navguard/src/build_rs.rs | 218 | 7.3 | 1873 | safe |
| software/toolfmt/crates/navguard/src/cache.rs | 885 | 28.4 | 7276 | safe |
| software/toolfmt/crates/navguard/src/cli.rs | 971 | 34.8 | 8897 | safe |
| software/toolfmt/crates/navguard/src/config.rs | 97 | 2.9 | 753 | safe |
| software/toolfmt/crates/navguard/src/lib.rs | 24 | 0.7 | 171 | safe |
| software/toolfmt/crates/navguard/src/navigator.rs | 576 | 21.1 | 5399 | safe |
| software/toolfmt/crates/navguard/src/parser.rs | 297 | 9.2 | 2357 | safe |
| software/toolfmt/crates/navguard/src/parser/brace.rs | 1027 | 32.5 | 8309 | safe |
| software/toolfmt/crates/navguard/src/parser/indent.rs | 116 | 3.8 | 977 | safe |
| software/toolfmt/crates/navguard/src/parser/lexer.rs | 531 | 17.0 | 4347 | safe |
| software/toolfmt/crates/navguard/src/parser/tests.rs | 688 | 18.6 | 4766 | safe |
| software/toolfmt/crates/navguard/src/paths.rs | 162 | 5.7 | 1465 | safe |
| software/toolfmt/crates/navguard/src/responder.rs | 223 | 6.6 | 1692 | safe |
| software/toolfmt/crates/navguard/src/scanner.rs | 230 | 8.0 | 2047 | safe |
| software/toolfmt/crates/navguard/src/step.rs | 351 | 11.1 | 2836 | safe |
| software/toolfmt/crates/navguard/src/text.rs | 131 | 4.2 | 1073 | safe |
| software/toolfmt/crates/navguard/src/triangle.rs | 498 | 16.2 | 4136 | safe |
| software/toolfmt/crates/navguard/src/validate.rs | 71 | 2.1 | 548 | safe |
| software/toolfmt/crates/navguard/src/watch.rs | 130 | 4.3 | 1099 | safe |
| software/toolfmt/crates/navguard/src/write.rs | 51 | 1.6 | 407 | safe |
| software/toolfmt/crates/toolfmt/Cargo.toml | 22 | 0.5 | 123 | safe |
| software/toolfmt/crates/toolfmt/README.md | 153 | 6.8 | 1734 | safe |
| software/toolfmt/crates/toolfmt/REPORT_2026-11-04.md | 259 | 21.0 | 5386 | safe |
| software/toolfmt/crates/toolfmt/REPORT_2026-11-20.md | 111 | 11.0 | 2817 | safe |
| software/toolfmt/crates/toolfmt/SPEC.md | 711 | 34.4 | 8805 | safe |
| software/toolfmt/crates/toolfmt/examples/home/.gitignore | 2 | 0.0 | 6 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.add/01.json | 1 | 0.2 | 63 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.add/02.json | 1 | 0.4 | 99 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.delete_all/01.json | 1 | 0.3 | 67 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.list_files/01.json | 1 | 2.6 | 677 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.list_files/02.json | 1 | 2.6 | 668 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.list_files/90-empty.json | 1 | 0.2 | 58 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.list_files/91-malformed.json | 1 | 0.2 | 49 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.list_files/92-error-text.json | 1 | 0.2 | 51 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.log_tail/01.json | 1 | 1.9 | 474 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.matrix/01.json | 1 | 0.4 | 100 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.numbers/01.json | 1 | 0.3 | 89 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.paths/01.json | 1 | 0.4 | 113 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.pow/01.json | 1 | 0.3 | 84 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.search/01.json | 1 | 1.0 | 248 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.search/90-keys.json | 1 | 0.3 | 74 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/demo.snapshot/01.json | 1 | 0.4 | 95 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/edge.misc/01-no-standard.json | 1 | 0.2 | 47 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/edge.misc/02-auto-list.json | 1 | 0.4 | 109 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/edge.misc/03-auto-pretty-object.json | 1 | 0.4 | 102 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/edge.misc/04-override.json | 1 | 0.3 | 80 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/edge.misc/05-bad-inline-template.json | 1 | 0.2 | 40 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/edge.misc/06-scalar.json | 1 | 0.1 | 31 | safe |
| software/toolfmt/crates/toolfmt/examples/home/fixtures/edge.misc/07-family.json | 1 | 0.3 | 64 | safe |
| software/toolfmt/crates/toolfmt/examples/home/standards/demo.add.yml | 4 | 0.1 | 29 | safe |
| software/toolfmt/crates/toolfmt/examples/home/standards/demo.list_files.yml | 7 | 0.2 | 42 | safe |
| software/toolfmt/crates/toolfmt/examples/home/standards/demo.log_tail.yml | 3 | 0.0 | 9 | safe |
| software/toolfmt/crates/toolfmt/examples/home/standards/demo.matrix.yml | 4 | 0.1 | 14 | safe |
| software/toolfmt/crates/toolfmt/examples/home/standards/demo.numbers.yml | 3 | 0.0 | 9 | safe |
| software/toolfmt/crates/toolfmt/examples/home/standards/demo.paths.yml | 2 | 0.0 | 6 | safe |
| software/toolfmt/crates/toolfmt/examples/home/standards/demo.pow.yml | 3 | 0.1 | 18 | safe |
| software/toolfmt/crates/toolfmt/examples/home/standards/demo.search.yml | 11 | 0.3 | 89 | safe |
| software/toolfmt/crates/toolfmt/examples/home/standards/demo.snapshot.yml | 2 | 0.0 | 7 | safe |
| software/toolfmt/crates/toolfmt/examples/home/standards/family/listing.yml | 4 | 0.1 | 28 | safe |
| software/toolfmt/crates/toolfmt/examples/home/upstreams.json | 9 | 0.1 | 36 | safe |
| software/toolfmt/crates/toolfmt/src/capture.rs | 455 | 14.3 | 3671 | safe |
| software/toolfmt/crates/toolfmt/src/catalog.rs | 564 | 18.0 | 4596 | safe |
| software/toolfmt/crates/toolfmt/src/config.rs | 303 | 10.6 | 2721 | safe |
| software/toolfmt/crates/toolfmt/src/demo.rs | 508 | 23.5 | 6019 | safe |
| software/toolfmt/crates/toolfmt/src/detect.rs | 184 | 5.4 | 1384 | safe |
| software/toolfmt/crates/toolfmt/src/gateway.rs | 2039 | 74.1 | 18961 | structure-only |
| software/toolfmt/crates/toolfmt/src/http.rs | 124 | 4.3 | 1095 | safe |
| software/toolfmt/crates/toolfmt/src/image.rs | 172 | 5.4 | 1375 | safe |
| software/toolfmt/crates/toolfmt/src/json.rs | 749 | 22.1 | 5669 | safe |
| software/toolfmt/crates/toolfmt/src/lib.rs | 28 | 0.7 | 181 | safe |
| software/toolfmt/crates/toolfmt/src/main.rs | 335 | 11.0 | 2813 | safe |
| software/toolfmt/crates/toolfmt/src/meta.rs | 175 | 7.8 | 2006 | safe |
| software/toolfmt/crates/toolfmt/src/ops.rs | 326 | 10.8 | 2756 | safe |
| software/toolfmt/crates/toolfmt/src/pipeline.rs | 706 | 21.6 | 5528 | safe |
| software/toolfmt/crates/toolfmt/src/render.rs | 820 | 25.8 | 6606 | safe |
| software/toolfmt/crates/toolfmt/src/replay.rs | 79 | 2.4 | 605 | safe |
| software/toolfmt/crates/toolfmt/src/rpc.rs | 99 | 2.8 | 715 | safe |
| software/toolfmt/crates/toolfmt/src/standard.rs | 767 | 23.1 | 5904 | safe |
| software/toolfmt/crates/toolfmt/src/tpl.rs | 141 | 4.9 | 1244 | safe |
| software/toolfmt/crates/toolfmt/tests/common/mod.rs | - | 6.2 | - | skip (fixture) |
| software/toolfmt/crates/toolfmt/tests/corpus.rs | - | 1.2 | - | skip (fixture) |
| software/toolfmt/crates/toolfmt/tests/failures.rs | - | 5.5 | - | skip (fixture) |
| software/toolfmt/crates/toolfmt/tests/formatter_tools.rs | - | 1.4 | - | skip (fixture) |
| software/toolfmt/crates/toolfmt/tests/fuzz.rs | - | 5.5 | - | skip (fixture) |
| software/toolfmt/crates/toolfmt/tests/gateway.rs | - | 13.5 | - | skip (fixture) |
| software/toolfmt/crates/toolfmt/tests/http.rs | - | 4.6 | - | skip (fixture) |
| software/toolfmt/crates/toolfmt/tests/proxy.rs | - | 10.0 | - | skip (fixture) |
| software/toolfmt/crates/toolfmt/tests/renders.rs | - | 11.9 | - | skip (fixture) |
| software/toolfmt/docs/help/extract.md | 116 | 6.1 | 1570 | safe |
| software/toolfmt/docs/help/mcp.md | 93 | 4.6 | 1167 | safe |
| software/toolfmt/docs/help/navigation.md | 189 | 9.0 | 2310 | safe |
| software/toolfmt/docs/help/overview.md | 100 | 5.8 | 1481 | safe |
| software/toolfmt/docs/help/recon.md | 54 | 2.0 | 518 | safe |
| software/toolfmt/docs/help/rules.md | 83 | 3.7 | 945 | safe |
| software/toolfmt/examples/errors.yml | 18 | 0.3 | 72 | safe |
| software/toolfmt/examples/example.log | 4 | 0.1 | 25 | safe |
| software/toolfmt/rust-toolchain.toml | 7 | 0.3 | 73 | safe |
| software/toolfmt/scripts/release.bat | 13 | 0.7 | 182 | safe |
| software/toolfmt/scripts/release.ps1 | 699 | 31.5 | 8061 | safe |
| software/toolfmt/src/adapters/html.rs | 862 | 30.8 | 7892 | safe |
| software/toolfmt/src/adapters/json.rs | 530 | 17.9 | 4583 | safe |
| software/toolfmt/src/adapters/markdown.rs | 384 | 12.5 | 3188 | safe |
| software/toolfmt/src/adapters/mod.rs | 322 | 11.3 | 2884 | safe |
| software/toolfmt/src/adapters/path_selector.rs | 218 | 7.9 | 2011 | safe |
| software/toolfmt/src/adapters/text.rs | 222 | 7.2 | 1839 | safe |
| software/toolfmt/src/adapters/toml.rs | 84 | 2.4 | 617 | safe |
| software/toolfmt/src/adapters/xml.rs | 186 | 6.5 | 1676 | safe |
| software/toolfmt/src/adapters/xml_dtd.rs | 1136 | 43.3 | 11085 | structure-only |
| software/toolfmt/src/adapters/yaml.rs | 567 | 19.5 | 4982 | safe |
| software/toolfmt/src/api.rs | 2010 | 73.5 | 18815 | structure-only |
| software/toolfmt/src/collect.rs | 655 | 21.5 | 5503 | safe |
| software/toolfmt/src/commands.rs | 316 | 11.4 | 2930 | safe |
| software/toolfmt/src/confine.rs | 119 | 4.2 | 1075 | safe |
| software/toolfmt/src/discovery.rs | 671 | 23.4 | 5992 | safe |
| software/toolfmt/src/help.rs | 88 | 2.8 | 719 | safe |
| software/toolfmt/src/jsonpath.rs | 1230 | 42.9 | 10994 | structure-only |
| software/toolfmt/src/lib.rs | 21 | 0.4 | 90 | safe |
| software/toolfmt/src/limits.rs | 115 | 3.0 | 768 | safe |
| software/toolfmt/src/main.rs | 189 | 5.6 | 1432 | safe |
| software/toolfmt/src/materialize.rs | 525 | 18.5 | 4724 | safe |
| software/toolfmt/src/mcp.rs | 463 | 17.8 | 4550 | safe |
| software/toolfmt/src/navigation.rs | 352 | 10.1 | 2590 | safe |
| software/toolfmt/src/publish.rs | 149 | 4.5 | 1163 | safe |
| software/toolfmt/src/render.rs | 792 | 28.5 | 7291 | safe |
| software/toolfmt/src/run.rs | 769 | 26.6 | 6798 | safe |
| software/toolfmt/src/template.rs | 1713 | 54.5 | 13963 | structure-only |
| software/toolfmt/src/tools.rs | 635 | 27.1 | 6939 | safe |
| software/toolfmt/src/transform.rs | 449 | 14.2 | 3640 | safe |
| software/toolfmt/src/xpath.rs | 863 | 28.7 | 7345 | safe |
| software/toolfmt/tests/api.rs | - | 58.3 | - | skip (fixture) |
| software/toolfmt/tests/fuzz.rs | - | 111.7 | - | skip (fixture) |
| software/toolfmt/tests/fuzz_regressions.rs | - | 8.2 | - | skip (fixture) |
| software/toolfmt/tests/golden.rs | - | 18.7 | - | skip (fixture) |
| software/toolfmt/tests/known_limits.rs | - | 20.7 | - | skip (fixture) |
| software/toolfmt/tests/navigator_state.rs | - | 10.6 | - | skip (fixture) |
| software/toolfmt/tests/one_exe.rs | - | 18.2 | - | skip (fixture) |
| software/toolfmt/tests/regressions.rs | - | 17.5 | - | skip (fixture) |
| software/toolfmt/tests/root_bounds.rs | - | 12.2 | - | skip (fixture) |
| software/toolfmt/tests/snapshots.rs | - | 24.6 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/absolute_paths/args.txt | - | 0.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/absolute_paths/expected.md | - | 3.5 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/absolute_paths/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/absolute_paths/sources/nested/orders.json | - | 0.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/absolute_paths/sources/notes.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/absolute_paths/template.yml | - | 0.6 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/all_files_fail/expected.md | - | 3.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/all_files_fail/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/all_files_fail/sources/latin1.json | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/all_files_fail/sources/mismatched.xml | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/all_files_fail/sources/truncated.json | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/all_files_fail/template.yml | - | 0.4 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/anchor_text/expected.md | - | 5.3 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/anchor_text/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/anchor_text/sources/comments.json | - | 0.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/anchor_text/sources/forged.txt | - | 0.2 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/anchor_text/template.yml | - | 0.9 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/cli_format_override/args.txt | - | 0.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/cli_format_override/expected.md | - | 3.5 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/cli_format_override/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/cli_format_override/sources/alert.yaml | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/cli_format_override/sources/event.json | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/cli_format_override/template.yml | - | 0.4 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/dedup_sort/expected.md | - | 5.9 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/dedup_sort/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/dedup_sort/sources/a_server.log | - | 0.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/dedup_sort/sources/b_worker.log | - | 0.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/dedup_sort/template.yml | - | 0.6 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/hash_glob_input/args.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/hash_glob_input/expected.md | - | 3.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/hash_glob_input/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/hash_glob_input/sources/a_plain.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/hash_glob_input/sources/b_bom.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/hash_glob_input/sources/c_skipped.md | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/hash_glob_input/template.yml | - | 0.2 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/html_extract_modes/expected.md | - | 8.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/html_extract_modes/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/html_extract_modes/sources/product.html | - | 1.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/html_extract_modes/template.yml | - | 0.9 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/json_jsonpath_filters/expected.md | - | 6.2 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/json_jsonpath_filters/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/json_jsonpath_filters/sources/orders.json | - | 1.2 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/json_jsonpath_filters/template.yml | - | 0.9 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/markdown_nodes/expected.md | - | 9.9 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/markdown_nodes/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/markdown_nodes/sources/README.md | - | 0.7 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/markdown_nodes/template.yml | - | 0.8 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/mixed_when_format/expected.md | - | 7.8 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/mixed_when_format/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/mixed_when_format/sources/Cargo.toml | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/mixed_when_format/sources/build.log | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/mixed_when_format/sources/config/app.yaml | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/mixed_when_format/sources/config/service.conf | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/mixed_when_format/sources/docs/guide.md | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/mixed_when_format/sources/docs/index.html | - | 0.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/mixed_when_format/sources/manifest | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/mixed_when_format/sources/modules.xml | - | 0.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/mixed_when_format/sources/package.json | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/mixed_when_format/template.yml | - | 0.9 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/no_matches_not_applicable/expected.md | - | 5.5 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/no_matches_not_applicable/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/no_matches_not_applicable/sources/notes.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/no_matches_not_applicable/sources/users.json | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/no_matches_not_applicable/template.yml | - | 0.5 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/partial_unparsable/expected.md | - | 3.2 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/partial_unparsable/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/partial_unparsable/sources/a_users.json | - | 0.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/partial_unparsable/sources/b_broken.json | - | 0.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/partial_unparsable/sources/c_users.json | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/partial_unparsable/template.yml | - | 0.3 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/split_hard_line/args.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/split_hard_line/expected.md | - | 7.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/split_hard_line/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/split_hard_line/sources/one_line.txt | - | 2.6 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/split_hard_line/template.yml | - | 1.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/split_unicode_items/args.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/split_unicode_items/expected.md | - | 7.2 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/split_unicode_items/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/split_unicode_items/sources/release_notes.txt | - | 1.2 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/split_unicode_items/template.yml | - | 0.5 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/text_logs_context/expected.md | - | 10.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/text_logs_context/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/text_logs_context/sources/app.log | - | 0.4 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/text_logs_context/sources/classic_mac.log | - | 0.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/text_logs_context/sources/windows.log | - | 0.2 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/text_logs_context/template.yml | - | 0.7 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/toml_tables/expected.md | - | 6.7 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/toml_tables/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/toml_tables/sources/service.toml | - | 0.4 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/toml_tables/template.yml | - | 0.9 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/truncation_limits/expected.md | - | 6.1 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/truncation_limits/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/truncation_limits/sources/tickets.json | - | 1.2 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/truncation_limits/template.yml | - | 0.7 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/xml_namespaces_dtd/expected.md | - | 7.8 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/xml_namespaces_dtd/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/xml_namespaces_dtd/sources/catalog.xml | - | 0.8 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/xml_namespaces_dtd/template.yml | - | 1.2 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/yaml_multidoc_merge/expected.md | - | 5.5 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/yaml_multidoc_merge/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/yaml_multidoc_merge/sources/manifest.yaml | - | 0.7 | - | skip (fixture) |
| software/toolfmt/tests/snapshots/yaml_multidoc_merge/template.yml | - | 0.6 | - | skip (fixture) |
| software/toolfmt/tests/stabilization.rs | - | 14.8 | - | skip (fixture) |
| software/toolfmt/tests/support/mod.rs | - | 15.3 | - | skip (fixture) |
| software/toolfmt/tests/tier2_effective.rs | - | 21.1 | - | skip (fixture) |
| software/toolfmt/tests/tier2_html.rs | - | 7.9 | - | skip (fixture) |
| software/toolfmt/tests/tier2_jsonpath.rs | - | 10.9 | - | skip (fixture) |
| software/toolfmt/tests/tier2_release.rs | - | 31.8 | - | skip (fixture) |
| software/toolfmt/tests/tier2_status.rs | - | 26.9 | - | skip (fixture) |
| software/toolfmt/tests/tier2_unescape.rs | - | 2.7 | - | skip (fixture) |
| software/toolfmt/tests/tier2_xml.rs | - | 16.7 | - | skip (fixture) |
| software/toolfmt/tests/tier2_yaml.rs | - | 9.6 | - | skip (fixture) |
| software/toolfmt/toolfmt.exe | - | 4721.0 | - | skip (binary) |

## Zone: software/parsers_for_AI

| path | L | KB | ~tok | mode |
|---|---|---|---|---|
| software/parsers_for_AI/.cargo/config.toml | 7 | 0.5 | 117 | safe |
| software/parsers_for_AI/.gitattributes | 14 | 0.7 | 168 | safe |
| software/parsers_for_AI/.gitignore | 13 | 0.2 | 57 | safe |
| software/parsers_for_AI/CHANGELOG.md | 575 | 42.6 | 10908 | structure-only |
| software/parsers_for_AI/Cargo.lock | - | 38.7 | - | skip (lockfile) |
| software/parsers_for_AI/Cargo.toml | 43 | 1.1 | 288 | safe |
| software/parsers_for_AI/FULL_GUIDE.md | 626 | 31.2 | 7978 | safe |
| software/parsers_for_AI/HELP.md | 236 | 19.8 | 5072 | safe |
| software/parsers_for_AI/LICENSE | 21 | 1.1 | 270 | safe |
| software/parsers_for_AI/README.md | 143 | 8.3 | 2117 | safe |
| software/parsers_for_AI/any_txt_parser.exe | - | 6292.0 | - | skip (binary) |
| software/parsers_for_AI/build_release.bat | 9 | 0.5 | 136 | safe |
| software/parsers_for_AI/build_test.bat | 4 | 0.2 | 41 | safe |
| software/parsers_for_AI/crates/navguard/Cargo.toml | 21 | 0.5 | 120 | safe |
| software/parsers_for_AI/crates/navguard/HELP.md | 59 | 3.2 | 816 | safe |
| software/parsers_for_AI/crates/navguard/src/api.rs | 1026 | 35.3 | 9027 | safe |
| software/parsers_for_AI/crates/navguard/src/api/tests.rs | 671 | 22.0 | 5624 | safe |
| software/parsers_for_AI/crates/navguard/src/build_rs.rs | 218 | 7.3 | 1873 | safe |
| software/parsers_for_AI/crates/navguard/src/cache.rs | 885 | 28.2 | 7227 | safe |
| software/parsers_for_AI/crates/navguard/src/cli.rs | 971 | 34.8 | 8897 | safe |
| software/parsers_for_AI/crates/navguard/src/config.rs | 97 | 2.9 | 753 | safe |
| software/parsers_for_AI/crates/navguard/src/lib.rs | 24 | 0.7 | 171 | safe |
| software/parsers_for_AI/crates/navguard/src/navigator.rs | 576 | 21.1 | 5399 | safe |
| software/parsers_for_AI/crates/navguard/src/parser.rs | 297 | 9.2 | 2357 | safe |
| software/parsers_for_AI/crates/navguard/src/parser/brace.rs | 1027 | 32.5 | 8309 | safe |
| software/parsers_for_AI/crates/navguard/src/parser/indent.rs | 116 | 3.8 | 977 | safe |
| software/parsers_for_AI/crates/navguard/src/parser/lexer.rs | 531 | 17.0 | 4347 | safe |
| software/parsers_for_AI/crates/navguard/src/parser/tests.rs | 688 | 18.6 | 4766 | safe |
| software/parsers_for_AI/crates/navguard/src/paths.rs | 162 | 5.7 | 1465 | safe |
| software/parsers_for_AI/crates/navguard/src/responder.rs | 223 | 6.6 | 1692 | safe |
| software/parsers_for_AI/crates/navguard/src/scanner.rs | 230 | 8.0 | 2047 | safe |
| software/parsers_for_AI/crates/navguard/src/step.rs | 351 | 11.1 | 2836 | safe |
| software/parsers_for_AI/crates/navguard/src/text.rs | 131 | 4.2 | 1073 | safe |
| software/parsers_for_AI/crates/navguard/src/triangle.rs | 498 | 16.2 | 4136 | safe |
| software/parsers_for_AI/crates/navguard/src/validate.rs | 71 | 2.1 | 548 | safe |
| software/parsers_for_AI/crates/navguard/src/watch.rs | 130 | 4.3 | 1099 | safe |
| software/parsers_for_AI/crates/navguard/src/write.rs | 51 | 1.6 | 407 | safe |
| software/parsers_for_AI/docs/help/extract.md | 116 | 6.1 | 1570 | safe |
| software/parsers_for_AI/docs/help/mcp.md | 93 | 4.6 | 1167 | safe |
| software/parsers_for_AI/docs/help/navigation.md | 174 | 8.4 | 2143 | safe |
| software/parsers_for_AI/docs/help/overview.md | 100 | 5.8 | 1481 | safe |
| software/parsers_for_AI/docs/help/recon.md | 54 | 2.0 | 518 | safe |
| software/parsers_for_AI/docs/help/rules.md | 83 | 3.7 | 945 | safe |
| software/parsers_for_AI/examples/errors.yml | 18 | 0.3 | 72 | safe |
| software/parsers_for_AI/examples/example.log | 4 | 0.1 | 25 | safe |
| software/parsers_for_AI/rust-toolchain.toml | 7 | 0.3 | 73 | safe |
| software/parsers_for_AI/scripts/release.bat | 13 | 0.7 | 182 | safe |
| software/parsers_for_AI/scripts/release.ps1 | 699 | 31.5 | 8061 | safe |
| software/parsers_for_AI/src/adapters/html.rs | 862 | 30.8 | 7892 | safe |
| software/parsers_for_AI/src/adapters/json.rs | 80 | 2.2 | 552 | safe |
| software/parsers_for_AI/src/adapters/markdown.rs | 384 | 12.5 | 3188 | safe |
| software/parsers_for_AI/src/adapters/mod.rs | 319 | 11.1 | 2845 | safe |
| software/parsers_for_AI/src/adapters/path_selector.rs | 218 | 7.9 | 2011 | safe |
| software/parsers_for_AI/src/adapters/text.rs | 222 | 7.2 | 1839 | safe |
| software/parsers_for_AI/src/adapters/toml.rs | 84 | 2.4 | 617 | safe |
| software/parsers_for_AI/src/adapters/xml.rs | 186 | 6.5 | 1676 | safe |
| software/parsers_for_AI/src/adapters/xml_dtd.rs | 1136 | 43.3 | 11085 | structure-only |
| software/parsers_for_AI/src/adapters/yaml.rs | 566 | 19.4 | 4967 | safe |
| software/parsers_for_AI/src/api.rs | 2007 | 73.4 | 18780 | structure-only |
| software/parsers_for_AI/src/collect.rs | 655 | 21.5 | 5503 | safe |
| software/parsers_for_AI/src/commands.rs | 316 | 11.4 | 2930 | safe |
| software/parsers_for_AI/src/confine.rs | 119 | 4.2 | 1075 | safe |
| software/parsers_for_AI/src/discovery.rs | 671 | 23.4 | 5992 | safe |
| software/parsers_for_AI/src/help.rs | 88 | 2.8 | 719 | safe |
| software/parsers_for_AI/src/jsonpath.rs | 1230 | 42.9 | 10994 | structure-only |
| software/parsers_for_AI/src/lib.rs | 21 | 0.4 | 90 | safe |
| software/parsers_for_AI/src/limits.rs | 115 | 3.0 | 768 | safe |
| software/parsers_for_AI/src/main.rs | 189 | 5.6 | 1432 | safe |
| software/parsers_for_AI/src/materialize.rs | 525 | 18.5 | 4724 | safe |
| software/parsers_for_AI/src/mcp.rs | 463 | 17.8 | 4550 | safe |
| software/parsers_for_AI/src/navigation.rs | 322 | 9.2 | 2347 | safe |
| software/parsers_for_AI/src/publish.rs | 149 | 4.5 | 1163 | safe |
| software/parsers_for_AI/src/render.rs | 792 | 28.5 | 7291 | safe |
| software/parsers_for_AI/src/run.rs | 769 | 26.6 | 6798 | safe |
| software/parsers_for_AI/src/template.rs | 1713 | 54.5 | 13963 | structure-only |
| software/parsers_for_AI/src/tools.rs | 628 | 26.5 | 6785 | safe |
| software/parsers_for_AI/src/transform.rs | 449 | 14.2 | 3640 | safe |
| software/parsers_for_AI/src/xpath.rs | 863 | 28.7 | 7345 | safe |
| software/parsers_for_AI/tests/api.rs | - | 58.3 | - | skip (fixture) |
| software/parsers_for_AI/tests/fuzz.rs | - | 111.7 | - | skip (fixture) |
| software/parsers_for_AI/tests/fuzz_regressions.rs | - | 8.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/golden.rs | - | 18.6 | - | skip (fixture) |
| software/parsers_for_AI/tests/known_limits.rs | - | 20.7 | - | skip (fixture) |
| software/parsers_for_AI/tests/navigator_state.rs | - | 10.6 | - | skip (fixture) |
| software/parsers_for_AI/tests/one_exe.rs | - | 18.2 | - | skip (fixture) |
| software/parsers_for_AI/tests/regressions.rs | - | 17.5 | - | skip (fixture) |
| software/parsers_for_AI/tests/root_bounds.rs | - | 12.2 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots.rs | - | 24.6 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/absolute_paths/args.txt | - | 0.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/absolute_paths/expected.md | - | 3.5 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/absolute_paths/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/absolute_paths/sources/nested/orders.json | - | 0.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/absolute_paths/sources/notes.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/absolute_paths/template.yml | - | 0.6 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/all_files_fail/expected.md | - | 3.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/all_files_fail/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/all_files_fail/sources/latin1.json | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/all_files_fail/sources/mismatched.xml | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/all_files_fail/sources/truncated.json | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/all_files_fail/template.yml | - | 0.4 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/anchor_text/expected.md | - | 5.3 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/anchor_text/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/anchor_text/sources/comments.json | - | 0.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/anchor_text/sources/forged.txt | - | 0.2 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/anchor_text/template.yml | - | 0.9 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/cli_format_override/args.txt | - | 0.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/cli_format_override/expected.md | - | 3.5 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/cli_format_override/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/cli_format_override/sources/alert.yaml | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/cli_format_override/sources/event.json | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/cli_format_override/template.yml | - | 0.4 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/dedup_sort/expected.md | - | 5.9 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/dedup_sort/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/dedup_sort/sources/a_server.log | - | 0.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/dedup_sort/sources/b_worker.log | - | 0.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/dedup_sort/template.yml | - | 0.6 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/hash_glob_input/args.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/hash_glob_input/expected.md | - | 3.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/hash_glob_input/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/hash_glob_input/sources/a_plain.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/hash_glob_input/sources/b_bom.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/hash_glob_input/sources/c_skipped.md | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/hash_glob_input/template.yml | - | 0.2 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/html_extract_modes/expected.md | - | 8.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/html_extract_modes/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/html_extract_modes/sources/product.html | - | 1.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/html_extract_modes/template.yml | - | 0.9 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/json_jsonpath_filters/expected.md | - | 6.2 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/json_jsonpath_filters/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/json_jsonpath_filters/sources/orders.json | - | 1.2 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/json_jsonpath_filters/template.yml | - | 0.9 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/markdown_nodes/expected.md | - | 9.9 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/markdown_nodes/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/markdown_nodes/sources/README.md | - | 0.7 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/markdown_nodes/template.yml | - | 0.8 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/mixed_when_format/expected.md | - | 7.8 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/mixed_when_format/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/mixed_when_format/sources/Cargo.toml | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/mixed_when_format/sources/build.log | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/mixed_when_format/sources/config/app.yaml | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/mixed_when_format/sources/config/service.conf | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/mixed_when_format/sources/docs/guide.md | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/mixed_when_format/sources/docs/index.html | - | 0.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/mixed_when_format/sources/manifest | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/mixed_when_format/sources/modules.xml | - | 0.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/mixed_when_format/sources/package.json | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/mixed_when_format/template.yml | - | 0.9 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/no_matches_not_applicable/expected.md | - | 5.5 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/no_matches_not_applicable/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/no_matches_not_applicable/sources/notes.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/no_matches_not_applicable/sources/users.json | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/no_matches_not_applicable/template.yml | - | 0.5 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/partial_unparsable/expected.md | - | 3.2 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/partial_unparsable/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/partial_unparsable/sources/a_users.json | - | 0.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/partial_unparsable/sources/b_broken.json | - | 0.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/partial_unparsable/sources/c_users.json | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/partial_unparsable/template.yml | - | 0.3 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/split_hard_line/args.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/split_hard_line/expected.md | - | 7.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/split_hard_line/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/split_hard_line/sources/one_line.txt | - | 2.6 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/split_hard_line/template.yml | - | 1.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/split_unicode_items/args.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/split_unicode_items/expected.md | - | 7.2 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/split_unicode_items/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/split_unicode_items/sources/release_notes.txt | - | 1.2 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/split_unicode_items/template.yml | - | 0.5 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/text_logs_context/expected.md | - | 10.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/text_logs_context/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/text_logs_context/sources/app.log | - | 0.4 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/text_logs_context/sources/classic_mac.log | - | 0.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/text_logs_context/sources/windows.log | - | 0.2 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/text_logs_context/template.yml | - | 0.7 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/toml_tables/expected.md | - | 6.7 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/toml_tables/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/toml_tables/sources/service.toml | - | 0.4 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/toml_tables/template.yml | - | 0.9 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/truncation_limits/expected.md | - | 6.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/truncation_limits/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/truncation_limits/sources/tickets.json | - | 1.2 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/truncation_limits/template.yml | - | 0.7 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/xml_namespaces_dtd/expected.md | - | 7.8 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/xml_namespaces_dtd/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/xml_namespaces_dtd/sources/catalog.xml | - | 0.8 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/xml_namespaces_dtd/template.yml | - | 1.2 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/yaml_multidoc_merge/expected.md | - | 5.5 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/yaml_multidoc_merge/expected_exit.txt | - | 0.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/yaml_multidoc_merge/sources/manifest.yaml | - | 0.7 | - | skip (fixture) |
| software/parsers_for_AI/tests/snapshots/yaml_multidoc_merge/template.yml | - | 0.6 | - | skip (fixture) |
| software/parsers_for_AI/tests/stabilization.rs | - | 14.8 | - | skip (fixture) |
| software/parsers_for_AI/tests/support/mod.rs | - | 15.3 | - | skip (fixture) |
| software/parsers_for_AI/tests/tier2_effective.rs | - | 21.1 | - | skip (fixture) |
| software/parsers_for_AI/tests/tier2_html.rs | - | 7.9 | - | skip (fixture) |
| software/parsers_for_AI/tests/tier2_jsonpath.rs | - | 10.0 | - | skip (fixture) |
| software/parsers_for_AI/tests/tier2_release.rs | - | 31.8 | - | skip (fixture) |
| software/parsers_for_AI/tests/tier2_status.rs | - | 26.9 | - | skip (fixture) |
| software/parsers_for_AI/tests/tier2_unescape.rs | - | 2.7 | - | skip (fixture) |
| software/parsers_for_AI/tests/tier2_xml.rs | - | 16.7 | - | skip (fixture) |
| software/parsers_for_AI/tests/tier2_yaml.rs | - | 9.6 | - | skip (fixture) |

## Zone: software/witness_prover

| path | L | KB | ~tok | mode |
|---|---|---|---|---|
| software/witness_prover/CUBE_V6_REFERENCE.md | 2531 | 114.8 | 29391 | structure-only |
| software/witness_prover/README.md | 423 | 23.7 | 6078 | safe |
| software/witness_prover/cube_v6.exe | - | 1551.0 | - | skip (binary) |

## Zone: Theory/agent-data-circuit

| path | L | KB | ~tok | mode |
|---|---|---|---|---|
| Theory/agent-data-circuit/.github/workflows/ci.yml | 53 | 1.6 | 405 | safe |
| Theory/agent-data-circuit/.gitignore | 32 | 0.4 | 90 | safe |
| Theory/agent-data-circuit/AI-ENTRY.md | 254 | 10.4 | 2664 | safe |
| Theory/agent-data-circuit/CASE-STUDY.md | 102 | 5.0 | 1279 | safe |
| Theory/agent-data-circuit/CHANGELOG.md | 31 | 1.1 | 289 | safe |
| Theory/agent-data-circuit/CODE_OF_CONDUCT.md | 80 | 5.1 | 1306 | safe |
| Theory/agent-data-circuit/CONFORMANCE.md | 153 | 10.0 | 2553 | safe |
| Theory/agent-data-circuit/CONTRIBUTING.md | 71 | 3.5 | 889 | safe |
| Theory/agent-data-circuit/ECONOMICS.md | 222 | 9.2 | 2356 | safe |
| Theory/agent-data-circuit/LICENSE-CODE | 202 | 11.3 | 2890 | safe |
| Theory/agent-data-circuit/LICENSE-DOCS | 396 | 18.6 | 4763 | safe |
| Theory/agent-data-circuit/NON-GOALS.md | 27 | 4.0 | 1030 | safe |
| Theory/agent-data-circuit/RATIONALE.md | 89 | 11.3 | 2898 | safe |
| Theory/agent-data-circuit/README.md | 288 | 13.2 | 3384 | safe |
| Theory/agent-data-circuit/SECURITY.md | 94 | 9.3 | 2380 | safe |
| Theory/agent-data-circuit/SPEC.md | 1182 | 50.3 | 12865 | structure-only |
| Theory/agent-data-circuit/agent-runtime/AGENT-RUNTIME.md | 149 | 7.9 | 2029 | safe |
| Theory/agent-data-circuit/examples/ecommerce/README.md | 47 | 2.5 | 638 | safe |
| Theory/agent-data-circuit/examples/ecommerce/ai.json | 12 | 0.3 | 79 | safe |
| Theory/agent-data-circuit/examples/ecommerce/generate.py | 777 | 28.2 | 7230 | safe |
| Theory/agent-data-circuit/examples/ecommerce/manifest.json | 101 | 2.1 | 532 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a1.json | 149 | 3.0 | 763 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a10.json | 194 | 4.1 | 1060 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a11.json | 195 | 4.2 | 1065 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a12.json | 194 | 4.1 | 1058 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a13.json | 194 | 4.1 | 1057 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a14.json | 195 | 4.2 | 1064 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a15.json | 195 | 4.1 | 1060 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a16.json | 194 | 4.1 | 1053 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a17.json | 196 | 4.2 | 1064 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a18.json | 195 | 4.2 | 1064 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a19.json | 195 | 4.2 | 1065 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a2.json | 142 | 2.8 | 728 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a20.json | 193 | 4.1 | 1053 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a21.json | 194 | 4.1 | 1058 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a22.json | 193 | 4.1 | 1057 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a23.json | 193 | 4.1 | 1061 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a24.json | 194 | 4.1 | 1057 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a25.json | 193 | 4.1 | 1056 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a26.json | 193 | 4.1 | 1061 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a27.json | 193 | 4.1 | 1051 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a28.json | 142 | 2.8 | 728 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a29.json | 149 | 3.0 | 776 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a3.json | 496 | 12.1 | 3098 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a30.json | 916 | 23.2 | 5950 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a31.json | 196 | 4.1 | 1054 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a32.json | 196 | 4.1 | 1056 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a33.json | 199 | 4.2 | 1072 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a34.json | 197 | 4.1 | 1061 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a35.json | 198 | 4.2 | 1068 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a36.json | 193 | 4.1 | 1047 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a37.json | 192 | 4.1 | 1043 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a38.json | 201 | 4.2 | 1086 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a39.json | 196 | 4.1 | 1053 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a4.json | 194 | 4.1 | 1054 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a40.json | 197 | 4.2 | 1063 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a41.json | 199 | 4.2 | 1075 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a42.json | 199 | 4.2 | 1071 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a43.json | 193 | 4.1 | 1047 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a44.json | 192 | 4.1 | 1041 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a45.json | 193 | 4.1 | 1049 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a46.json | 192 | 4.1 | 1041 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a47.json | 197 | 4.2 | 1066 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a48.json | 199 | 4.2 | 1071 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a49.json | 198 | 4.2 | 1073 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a5.json | 195 | 4.1 | 1062 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a50.json | 200 | 4.2 | 1084 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a51.json | 199 | 4.2 | 1070 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a52.json | 198 | 4.2 | 1064 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a53.json | 201 | 4.2 | 1082 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a54.json | 199 | 4.2 | 1067 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a55.json | 199 | 4.2 | 1072 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a56.json | 201 | 4.2 | 1081 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a57.json | 200 | 4.2 | 1074 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a58.json | 198 | 4.2 | 1065 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a59.json | 199 | 4.2 | 1071 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a6.json | 193 | 4.1 | 1051 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a60.json | 196 | 4.1 | 1054 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a61.json | 199 | 4.2 | 1071 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a62.json | 200 | 4.2 | 1077 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a63.json | 198 | 4.2 | 1069 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a64.json | 192 | 4.1 | 1039 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a65.json | 192 | 4.1 | 1039 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a66.json | 194 | 4.1 | 1050 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a67.json | 199 | 4.2 | 1072 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a68.json | 198 | 4.2 | 1076 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a69.json | 200 | 4.2 | 1076 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a7.json | 195 | 4.2 | 1062 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a70.json | 198 | 4.1 | 1062 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a71.json | 198 | 4.2 | 1065 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a72.json | 199 | 4.2 | 1069 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a73.json | 198 | 4.2 | 1064 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a74.json | 198 | 4.2 | 1065 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a75.json | 197 | 4.2 | 1065 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a76.json | 198 | 4.2 | 1066 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a77.json | 197 | 4.1 | 1062 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a78.json | 199 | 4.2 | 1071 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a79.json | 376 | 9.0 | 2314 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a8.json | 193 | 4.1 | 1056 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a80.json | 196 | 4.1 | 1060 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a81.json | 196 | 4.1 | 1059 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a82.json | 198 | 4.2 | 1073 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a83.json | 197 | 4.2 | 1066 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a84.json | 197 | 4.2 | 1064 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a85.json | 196 | 4.1 | 1059 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a86.json | 196 | 4.1 | 1057 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a87.json | 195 | 4.1 | 1047 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a88.json | 196 | 4.1 | 1054 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a89.json | 195 | 4.1 | 1053 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a9.json | 194 | 4.1 | 1061 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a90.json | 196 | 4.1 | 1059 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a91.json | 197 | 4.1 | 1058 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a92.json | 195 | 4.1 | 1051 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a93.json | 197 | 4.1 | 1060 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a94.json | 197 | 4.2 | 1064 | safe |
| Theory/agent-data-circuit/examples/ecommerce/nodes/a95.json | 196 | 4.1 | 1061 | safe |
| Theory/agent-data-circuit/examples/ecommerce/tree.json | 772 | 22.4 | 5742 | safe |
| Theory/agent-data-circuit/pytest.ini | 6 | 0.1 | 29 | safe |
| Theory/agent-data-circuit/reference/adc/__init__.py | 14 | 0.5 | 122 | safe |
| Theory/agent-data-circuit/reference/adc/aggregate.py | 511 | 17.5 | 4485 | safe |
| Theory/agent-data-circuit/reference/adc/anchors.py | 304 | 10.7 | 2727 | safe |
| Theory/agent-data-circuit/reference/adc/budget.py | 162 | 5.8 | 1497 | safe |
| Theory/agent-data-circuit/reference/adc/errors.py | 103 | 4.3 | 1097 | safe |
| Theory/agent-data-circuit/reference/adc/filters.py | 488 | 16.3 | 4161 | safe |
| Theory/agent-data-circuit/reference/adc/pathing.py | 75 | 2.4 | 604 | safe |
| Theory/agent-data-circuit/reference/adc/server.py | 1426 | 55.2 | 14119 | structure-only |
| Theory/agent-data-circuit/reference/adc/site.py | 596 | 23.3 | 5971 | safe |
| Theory/agent-data-circuit/reference/adc/tokens.py | 64 | 2.2 | 566 | safe |
| Theory/agent-data-circuit/reference/mcp-tools/README.md | 46 | 2.2 | 558 | safe |
| Theory/agent-data-circuit/reference/mcp-tools/adc_mcp.py | 891 | 31.4 | 8032 | safe |
| Theory/agent-data-circuit/reference/validator/adc.py | 128 | 4.3 | 1095 | safe |
| Theory/agent-data-circuit/rfcs/0001-stateless-anchors.md | 164 | 10.5 | 2688 | safe |
| Theory/agent-data-circuit/rfcs/0002-token-accounting.md | 153 | 10.0 | 2570 | safe |
| Theory/agent-data-circuit/rfcs/0003-k-anonymous-aggregates.md | 160 | 10.8 | 2761 | safe |
| Theory/agent-data-circuit/rfcs/0004-degradation-contract.md | 160 | 11.3 | 2899 | safe |
| Theory/agent-data-circuit/schemas/v0.1/aggregate-request.schema.json | 168 | 5.1 | 1301 | safe |
| Theory/agent-data-circuit/schemas/v0.1/aggregate-response.schema.json | 91 | 3.0 | 769 | safe |
| Theory/agent-data-circuit/schemas/v0.1/block.schema.json | 74 | 2.4 | 607 | safe |
| Theory/agent-data-circuit/schemas/v0.1/fetch-request.schema.json | 132 | 4.1 | 1039 | safe |
| Theory/agent-data-circuit/schemas/v0.1/fetch-response.schema.json | 84 | 2.7 | 697 | safe |
| Theory/agent-data-circuit/schemas/v0.1/index.json | 13 | 1.0 | 253 | safe |
| Theory/agent-data-circuit/schemas/v0.1/manifest.schema.json | 132 | 4.5 | 1158 | safe |
| Theory/agent-data-circuit/schemas/v0.1/passport.schema.json | 140 | 4.5 | 1149 | safe |
| Theory/agent-data-circuit/schemas/v0.1/problem.schema.json | 42 | 3.0 | 764 | safe |
| Theory/agent-data-circuit/schemas/v0.1/tree.schema.json | 38 | 1.3 | 338 | safe |
| Theory/agent-data-circuit/tests/conftest.py | - | 6.8 | - | skip (fixture) |
| Theory/agent-data-circuit/tests/test_aggregate.py | - | 8.9 | - | skip (fixture) |
| Theory/agent-data-circuit/tests/test_ai_entry.py | - | 7.7 | - | skip (fixture) |
| Theory/agent-data-circuit/tests/test_anchors.py | - | 9.0 | - | skip (fixture) |
| Theory/agent-data-circuit/tests/test_budget.py | - | 5.0 | - | skip (fixture) |
| Theory/agent-data-circuit/tests/test_degradation.py | - | 6.1 | - | skip (fixture) |
| Theory/agent-data-circuit/tests/test_filters.py | - | 10.6 | - | skip (fixture) |
| Theory/agent-data-circuit/tests/test_mcp_bridge.py | - | 7.6 | - | skip (fixture) |
| Theory/agent-data-circuit/tests/test_pathing.py | - | 3.1 | - | skip (fixture) |
| Theory/agent-data-circuit/tests/test_server_endpoints.py | - | 26.5 | - | skip (fixture) |
| Theory/agent-data-circuit/tests/test_site_validation.py | - | 6.3 | - | skip (fixture) |
| Theory/agent-data-circuit/tests/test_validation_order.py | - | 8.0 | - | skip (fixture) |
| Theory/agent-data-circuit/tests/test_validator_cli.py | - | 4.6 | - | skip (fixture) |
| Theory/agent-data-circuit/tools/measure_case_study.py | 575 | 19.1 | 4877 | safe |

## Zone: Theory/ontology_of_number

| path | L | KB | ~tok | mode |
|---|---|---|---|---|
| Theory/ontology_of_number/APPENDIX_MATH.md | 30 | 1.5 | 374 | safe |
| Theory/ontology_of_number/AnchorFile_SuperTable_v1.0.json | 98 | 10.3 | 2629 | safe |
| Theory/ontology_of_number/Borisov_K_theory.md | 1845 | 115.5 | 29564 | structure-only |
| Theory/ontology_of_number/CRITIQUE.md | 42 | 4.2 | 1083 | safe |
| Theory/ontology_of_number/New_Peano.md | 361 | 29.0 | 7421 | safe |
| Theory/ontology_of_number/README.md | 81 | 5.5 | 1407 | safe |
| Theory/ontology_of_number/audit/CORRECTION_REPORT.md | 98 | 8.3 | 2133 | safe |
| Theory/ontology_of_number/audit/DEEP_GEOMETRIC_STUDY_2026-12-05.md | 187 | 16.9 | 4325 | safe |
| Theory/ontology_of_number/audit/GEOMETRIC_FACT_AUDIT.md | 181 | 24.3 | 6208 | safe |
| Theory/ontology_of_number/audit/GEOMETRIC_RECLASSIFICATION.md | 99 | 7.6 | 1945 | safe |
| Theory/ontology_of_number/audit/OPEN_BRIDGES.md | 77 | 13.1 | 3344 | safe |
| Theory/ontology_of_number/audit/RELEASE_READINESS.md | 115 | 9.9 | 2538 | safe |
| Theory/ontology_of_number/audit/THEORY_CORRECTION_REPORT.md | 120 | 10.5 | 2696 | safe |
| Theory/ontology_of_number/audit/TWELVE_ISSUES_CUBE_VERIFICATION.md | 334 | 26.8 | 6868 | safe |
| Theory/ontology_of_number/audit/AUDIT_2026-12-15.md | 191 | 13.8 | 3542 | safe |
| Theory/ontology_of_number/helpdoc.py | 1486 | 66.8 | 17105 | structure-only |
| Theory/ontology_of_number/independent_verify.py | 521 | 25.4 | 6509 | safe |
| Theory/ontology_of_number/nav_index.md | 358 | 20.5 | 5238 | safe |
| Theory/ontology_of_number/opterium_v1.0_spec.txt | 828 | 50.0 | 12808 | structure-only |
| Theory/ontology_of_number/outside_AI_opinion.md | 1274 | 78.3 | 20040 | structure-only |
| Theory/ontology_of_number/readme_supplement.md | 285 | 15.1 | 3863 | safe |

## Zone: software

| path | L | KB | ~tok | mode |
|---|---|---|---|---|
| software/README.md | 83 | 5.6 | 1441 | safe |

## Reading policy

- `safe` -- small/medium text (< 1500 lines AND < 40 KB): fine to read fully.
- `structure-only` -- large reference docs (>= 1500 lines or >= 40 KB): read the heading map or targeted windows only, never the whole file.
- `skip` -- do not read: binaries (.exe, .bin, .so, images, assets), `Cargo.lock`, .git* config, and test fixture content under `tests/` / `tests/snapshots/`.

### Task-specific exception (deliberate)

`Theory/ontology_of_number/outside_AI_opinion.md` is **structure-only** by the generic size policy (1274 lines / 78.3 KB) but is the **full-read introductory source** for general "What is Opterium?" questions: read it completely as the prepared overview. Do not sample it or substitute a smaller file for a general introduction. The generic structure-only rule applies to other large files (Borisov_K_theory.md, CUBE_V6_REFERENCE.md, helpdoc.py) where heading-map reading is appropriate.
