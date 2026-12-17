# cube_v6

A self-contained Windows x64 executable (static C runtime: it needs no
VC++ redistributable, no data files and no network) exposing the cube_v6 tool surface:

- as a **local MCP server over stdio** (the AI connects to it), and
- as a **one-line CLI** for a human or a script.

With no arguments it waits for MCP input on stdin; a tool name as the first
argument enters the CLI.

Nothing is downloaded, nothing needs Python, and there is no network access.

## Where to look

| if you need | read |
|---|---|
| what a number or an address is | [The model](#the-model) |
| to run one call | [Run it](#run-it) |
| to parse a reply | [Reading an answer](#reading-an-answer) |
| to connect over MCP | [MCP](#mcp) |
| the tool families | [What the tools cover](#what-the-tools-cover) |
| which tool for a task | [Choosing a tool](#choosing-a-tool) |
| a term | [Glossary](#glossary) |
| the claims | [The claims registry](#the-claims-registry) |
| what it cannot do | [Honest limits](#honest-limits) |
| trust status / verification levels | [Verification & Trust Status (for AI agents)](#verification--trust-status-for-ai-agents) |

The deep technical reference ships beside this readme: `CUBE_V6_REFERENCE.md` -- the model, the MCP protocol, the agent guide, every tool with its real answer, workflows, formats, errors, performance, limits and the proof protocol. It is generated from the executable itself, so it cannot drift from the code.

## The model

A number is an **address**: a cell `(x, y, z)` of the integer web, with product
`x*y = N` and the derived sum `S = x+y` and difference `D = x-y`. A cell carries
its own `S`, `D`, `P` and **volume** `x*y*z` (the 2D product is the face `P`,
the volume is the 3D product). A calculation is a **route**: a sequence of
independent relations (S/D, the product web, the volume faces) read over the
stored cells, and every answer names the route it took in its `witness:`
lines.

Values stay exact. A number is a mantissa with a decimal exponent,
`m*10^d` (`21*10^-3 = 0.021`); in this readme `m(d)` is only a notation for
that value, never an input literal. Accepted input literals are `42`, `-7`,
`0.23`, `7/3`, `1b3` (bridge), `23~-2` (machine debt) and `243l4` / `23r2`
(cursor shift: `l` moves the cursor left, `r` right). `~d` is the decimal
debt here, not a complex phase. Output text is
`25e1` for a positive debt and a decimal for a negative one. A decimal is
printed only when it is finite (denominator `2^a*5^b`), otherwise the exact
fraction or its symbolic bridge is kept.

The readable web is finite: an address outside it answers `UNDEFINED` rather
than guessing, and the witness says why (a missing domain such as
`domain=missing`, or the failed relation such as `not a tunnel pair`). Its
exact extent is an implementation detail and is not part of the surface -- the
edge is learned by probing, never by reading a table dimension. Larger
magnitudes are reached by **SCALE** -- at scale `k` sums multiply by `k` and
products by `k^2`, so proportions and relations stay constant instead of the
table growing. SCALE is an internal rule applied when an answer needs it; it
is not a tool parameter. SCALE is tried when the unit-scale route finds no
address: the same relation is then read at the stored cell's scale `k`, and a
call cannot request `k`. When a route reads a cell at a scale other than 1,
the witness names it (`address 1:1 at scale 23`, `mirror 1 scale 3`); it is
never applied silently.

Tools differ in what a domain edge means: a tool that reads an address
answers `UNDEFINED` (`doctor.cell`, `neighbors26`), a tool that builds a value
refuses an argument it cannot represent with `ERROR` (`cubint.box`), and an
arithmetic tool that does not touch the stored grid (`web.factors`,
`optg.path`) accepts any exact integer it can handle. A projection tool
(`e8.nearest_root`, `e8.address`) is defined for any integer vector: it
answers with the projected root, and `e8.address` answers `FRACTURED` when the
round trip does not close. The edge itself stays unpublished.

## Run it

```sh
cube_v6.exe                          # MCP server on stdio (JSON-RPC 2.0)
cube_v6.exe cubic 1 0 -19 -30         # one tool call
cube_v6.exe tools.list               # the whole catalog
cube_v6.exe tools.help e8.partners    # one tool's parameters, example and details
```

The exit code is `0` for any verdict the tool reaches (`CLOSED`, `FRACTURED`,
`UNVERIFIED`, `UNDEFINED`) and `1` when the call itself failed (`[ERROR]`) --
so a script can tell "the statement did not close" from "the call was wrong".

## Reading an answer

The first line is `[VERDICT]` followed by the payload -- prose, or a JSON
value (object or array) for a structured answer. The shape is per tool --
prose, a bare scalar, a JSON array or a JSON object -- and `tools.help` shows
an example for each; there is no global schema. Every following `witness:`
line is a step that justifies the answer.

The four verdicts:

- `CLOSED` -- the claim was verified; the witness shows how.
- `FRACTURED` -- a route did not close; the witness names the channel that failed.
- `UNVERIFIED` -- the check could not decide from the given input.
- `UNDEFINED` -- the input lies outside the tool's domain; nothing was guessed.

Every `UNVERIFIED` answer also carries a machine-readable sub-reason in its
witness lines -- `reason=<token>: <detail>` -- so a consumer can tell the
cases apart instead of reading prose:

- `route_unavailable` -- a route needs something the web does not hold.
- `domain_edge` -- the exact answer lies outside the addressable model
  (irrational root, non-monic cubic, coordinate outside the cube).
- `resource_limit` -- an exact intermediate does not fit the working type
  (i128 overflow), or a budget stopped the route.
- `sample_incomplete` -- only part of the space was checked.
- `routes_disagree` -- routes ran and do not agree on a shared label.
- `no_route_closed` -- an open goal, or a plan that proves nothing better.

The taxonomy is unchanged: the reason refines `UNVERIFIED` only, and a
`CLOSED` answer never carries one.

An open verdict is **not** "false": it says the route did not close, not that
the statement is untrue.

A refused call is not a verdict: it prints `[ERROR] ...` on the CLI, and the
same text with `isError: true` over MCP.

## MCP

The server speaks JSON-RPC 2.0, one message per line:

```text
initialize                  -> capabilities { tools: {} }, serverInfo, instructions
notifications/initialized   -> no response (accepted, not required)
ping                        -> {}
tools/list                  -> the catalog with inputSchema
tools/call                  -> content[{type:"text", text}] + isError
```

A whole exchange, byte for byte:

```text
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"my-agent","version":"0"}}}
{"jsonrpc":"2.0","method":"notifications/initialized"}
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"cubic","arguments":{"a":"1","b":"0","c":"-19","d":"-30"}}}
```

- `protocolVersion` is echoed back as sent; the server implements 2024-11-05
  semantics and answers `2024-11-05` when no version is given. An unknown
  version is echoed but does not change the semantics.
- The client sends `arguments` by name (from `inputSchema`); the server maps
  each name to its schema slot and hands the values to the tool in schema
  order. In the CLI the tokens are positional: the first token is the first
  parameter, and an optional parameter is simply the next token. An omitted
  optional parameter takes its documented default (for
  `e8.nearest_root_extended` the five extra coordinates are `0`), also when a
  later parameter is given: the signature shows the default as `[seed=42]`.
  A call that would leave a hole before a value with no declared default is
  refused (`cannot skip optional parameter ...`), never shifted into the
  wrong slot. For a variadic parameter the array is a list of tokens, one per
  entry: a value the CLI writes with commas is ONE entry (`["1,2,3"]`), while
  three entries are three separate arguments. A flag
  parameter is true for `true`/`True`/`1`/`yes` and false for any other text;
  `spatial.move` gravity is the exception -- on unless the token is `0`,
  `false`, `False` or `no`. An unrecognised flag token is not an error: it
  silently means false (for gravity, true). A variadic parameter (`name...`) takes the
  remaining tokens, and over MCP it is an array of strings. Defaults live in
  each tool's help: e.g. `random.n` uses seed 42 and bound 0, `e8.spectrum_check`
  uses ref 1 and sample 240.
- Every argument is text. A list-valued single parameter takes the comma form
  its example shows (`vec.dot 1,2,3 4,5,6`); over MCP a JSON array for such a
  parameter is that same thing: its elements are joined by commas into ONE
  token (`{"a": [1,2,3]}` is `a=1,2,3`, the shape cube_v5's schema declares),
  while an array for a variadic parameter stays one token per element. An
  empty array is refused. `tools.help <tool>` is the authority for each tool.
- `tools/call` answers `isError: false` for every verdict the tool reaches --
  including FRACTURED and UNVERIFIED, which are not errors -- and
  `isError: true` with an `ERROR` text when the tool refuses the call or the
  tool name is unknown. A missing or unknown argument is a JSON-RPC error
  (`-32602`) instead.
- The server is a line loop: it reads stdin until EOF and exits 0. There is
  no keepalive or timeout, and nothing goes to stderr except a crash trace.

A client configuration is the usual shape:

```json
{ "mcpServers": { "cube_v6": { "command": "D:\\path\\to\\cube_v6.exe" } } }
```

Tool names keep their dotted form (`e8.partners`). A client that restricts
function names to `[A-Za-z0-9_-]` maps `.` to `__` (`e8__partners`) when it
registers them, and must map `__` back to `.` before the call.

A cube_v5 name resolves too: `cubint_add`, `e8_get_root` and `vec_std_x1000`
are matched by reading some of their underscores as dots (`cubint.add`,
`e8.get_root`, `vec.std_x1000`), and only when exactly one catalog name
matches -- an ambiguous split is refused, never guessed. The catalog itself
lists v6 names only, and `help` or the accelerators stay unknown because they
have no v6 tool.

If you have no MCP client you do not need one: the same tools are one command
line, `cube_v6.exe <tool> args...`, and `cube_v6.exe tools.list` prints the
catalog. The MCP face only adds the protocol, not the tools. To speak the
protocol yourself, spawn the executable with stdin/stdout pipes and write one
JSON-RPC message per line: `initialize`, `notifications/initialized`,
`tools/list`, `tools/call`.

## What the tools cover

Examples per family, not the index: `tools.list` is the index (149 tools:
147 functional plus the meta `tools.list` and `tools.help`) and
`tools.help <tool>` is the per-tool help.

| family | examples |
|---|---|
| numbers as addresses | `number.parse`, `pair.sum_product`, `quadratic`, `cubic`, `gcd`, `sqrt`, `root`, `prime`, `dna2`, `dnan` |
| factor webs | `web.product`, `web.factors` |
| cube-native integers | `cubint.*` |
| E8 root system | `e8.*` (`e8.partners`, `e8.spectrum`, `e8.triangle`, `e8.weyl_depth`, `e8.cube8`, `e8.g2`, `e8.nearest_root`, `e8.project`, ...) |
| Cayley-Dickson | `cd.stage`, `octonion.*`, `sedenion.*` |
| certificates | `cert.*` (`cert.cell`, `cert.poly`, `cert.e8`, `cert.route`) |
| plafals | `plafal.*` |
| doctor | `doctor.*` |
| Fourier | `fourier.*` (`fourier.dft`, `fourier.fft`, `fourier.plan`, `fourier.address`) |
| matrices and elliptic curves | `mat.*` (`mat.mul`, `mat.det`, `mat.transpose`), `ec.*` (`ec.discriminant`, `ec.points`, `ec.add`, `ec.mul`) |
| batching | `batch.run` |
| vectors | `vec.*` |
| space and addressing | `spatial.*`, `addr3.stack`, `stack.address`, `neighbors26`, `optg.path`, `warp.dot`, `field.octant`, `cube27.descent`, `lesson.nearest`, `lens.circle` |
| symbolic | `symbolic.*` |
| fixed point / complex | `cubfloat.*`, `cubcomplex.*` |
| exact rationals | `rational.add/sub/mul/div` (literals in any form; `(1/3)*3` = 1) |
| proof protocol | `proof.record` / `proof.check` (a certificate is one compact JSON argument) |
| bridges and invariants | `bridge.run`, `derive.c`, `tension.verify`, `cascade.fix` |
| utilities | `random.n`, `reset.cube` |
| catalog | `tools.list`, `tools.help`, `claims.list` |

## Choosing a tool

Families overlap on purpose: each tool answers one question, and the answers
agree with each other. This map names entry points, not every tool --
`tools.list` is the index. The short map:

- `e8.project` (alias `e8`): an integer -> the nearest root vector, folded by
  `gcd(n, 240)`; the reply names the root, its kind, norm, parity, the seed
  address `[n, n, n]` and the fold.
- `e8.nearest_root x y z`: a 3D address -> the root with the maximal dot;
  `e8.nearest_root_extended` adds five more coordinates; `e8.address` keeps the
  depth, debt and phase and reports the round-trip projection (an optional
  `depth` overrides the ternary depth, default 1 -- the round trip through the
  ternary root, so a vector that is not a root answers `FRACTURED` with the
  recovered root; depth 0 closes only when the root vector is the address
  itself).
- `e8.decode i`: root i -> its vector with the kind; `e8.get_root i`: the
  vector only; `e8.line i`: its line and antipode; `e8.partners i`: the full
  dot census around root i -- 56 partners (dot -4), 56 aligned (+4), 126
  neutral (0), self and antipode; `e8.partners_split i`: the same set split
  D8/spinor; `e8.aligned i`: the 56 aligned roots (dot +4).
- `e8.spectrum i`: the dot histogram against all roots; `e8.spectrum_check
  [ref_value] [sample_size]`: an audit of that histogram against the declared
  spectrum (defaults 1 and 240).
- `e8.triangles i`: every triangle through root i; `e8.triangle i j`: the
  third root k when i and j are a tunnel pair (`UNDEFINED` when they are not);
  `e8.triangle_geometry i j k`: side, median and closure of one triangle.
- `cert.*`: a certificate record for a cell, a polynomial, E8 or a route;
  `tension.verify` and `cascade.fix` check and repair a route's invariants;
  `claims.list` names the statements and their status.
- `cubint.*`: integer arithmetic read from cells (`add`, `mul`, `sub`, `neg`,
  `box`, `pow`, ...); `cubint.witness` and `cubint.validate` inspect one
  address.
- `vec.*`: vector algebra over comma lists (`add`, `mul`, `norm`, `sort`,
  `mean_x1000`, ...).
- `cubfloat.*` / `cubcomplex.*`: exact fixed-point and Gaussian arithmetic.
- `proof.*`: the certificate protocol over MCP -- `proof.record` fills a plan's
  steps from the live engine, `proof.check` replays a recorded certificate
  (`ACCEPT`, or `REJECT` with every remainder).
- `rational.*`: exact arithmetic on literals in any accepted form -- fractions
  and bridges included, so a divided value never rounds (`rational.mul 1b3 3`
  answers `1`).
- `spatial.*`: the MVP space -- support, placement, gravity and X/Y distance.
- `symbolic.*`: the rewrite rule database and the invariant list.
- `number.parse`, `web.product`, `web.factors`, `pair.sum_product`, `gcd`,
  `sqrt`, `root`, `prime`, `dna2`, `dnan`: read a literal or a factor web as
  addresses (the last two give the canonical address of a vector).
- `doctor.*`: cell, pair and group checks over the closure channels;
  `doctor.all` verifies every address of the canonical domain. The
  14-channel score bands of the pair and group checks are in
  `tools.help doctor.group`.
- `plafal.*`: graph-literal tension, comparison and union (quote the literal in
  a shell).
- `fourier.*`: the exact DFT over the zeta basis (`dft`), the split FFT
  certified against it (`fft`), the radix plan and multiplication count
  (`plan`), and the Z4 phases of zeta^k (`address`).
- `mat.*` / `ec.*`: exact integer matrices (product, determinant, transpose)
  and elliptic curves over Z_p (discriminant, points, the group law, k*P).
- `batch.run <tool> "g1;g2;..."`: one registered tool over up to 32 argument
  groups (arguments of a group split by ',').
- `cd.stage`, `octonion.*`, `sedenion.*`: the Cayley-Dickson layers and their
  surviving laws.
- `addr3.stack`, `stack.address`, `neighbors26`, `optg.path`, `warp.dot`,
  `field.octant`, `cube27.descent`, `lesson.nearest`, `lens.circle`: addressing,
  neighbourhood and containment primitives.
- `bridge.run`, `derive.c`, `tension.verify`, `cascade.fix`: bridges,
  invariants and repair.
- `random.n`, `reset.cube`: utilities -- `reset.cube` is a no-op kept for
  clients that call reset after a session, since v6 has no mutable state.
- `tools.list`, `tools.help`, `claims.list`: the catalog, the per-tool help and
  the claims registry.

Every family in the table above is reachable this way; `tools.help <tool>` is
the per-tool authority for all 149 tools.

## Glossary

The names the tools use, in the tool's own terms:

- **address** -- a cell `(x, y, z)` of the integer web. A number is the address
  whose product is that number; `S`, `D`, `P` and the volume are derived from
  the cell.
- **mantissa / debt / x1000** -- a number is written `m*10^d`: `m` is the
  mantissa and `d` the debt (the decimal exponent), so `25e1 = 250`. `x1000`
  means the value scaled by 1000 (fixed-point thousandths): `vec.mean_x1000`
  returns the mean as an integer of thousandths.
- **phase / Z4 / orientation** -- an address also carries a phase in
  `Z4 = {0,1,2,3}`, a quarter-turn orientation; `orientation` is that phase
  field. A negative address is a phase, not a magnitude.
- **octant** -- the sign octant of an E8 root (the sign pattern of its
  coordinates), reported by `e8.address`.
- **mirror** -- the sign pattern that maps a cell's absolute coordinates to
  the actual roots (`mirror (-,-,+)` in `cubic`).
- **scale** -- the factor `k` at which a cell is read: sums multiply by `k` and
  products by `k^2`. A witness `address 1:1 at scale 23` means
  `S = 23*(1+1) = 46` and `P = 23^2*(1*1) = 529` (`pair.sum_product 46 529`).
- **readable axis** -- the finite coordinate range of the stored web, shared by
  every tool that reads a stored cell (one probe answers for all of them). Outside it an
  answer is `UNDEFINED`, never clamped. Coordinates a tool returns (for example
  the `neighbors26` lattice neighbours) may themselves lie outside it.
- **canonical domain** -- every stored cell of the seed web, once per address;
  `doctor.all` verifies all of them.
- **canonical address** -- the gcd-reduced address: primitive cell, scale,
  swap and signs (`dna2 200 300` -> cell (2,3) scale 100 swap F signs (+,+)).
- **certificate** -- a record that re-derives an answer by independent routes
  and reports each residual; `CLOSED` when every residual is 0.
- **route** -- one derivation path (S/D, the product web, the volume faces); a
  claim's `routes` are the paths that can close it.
- **E8** -- the 240-root exceptional root system: the norm-8 vectors of 8D in
  the D8/spinor split. Root indices run 0..=239. A vector is a root when its
  norm² is 8, its parity is uniform and its coordinate sum is divisible by 4.
- **CUBE8** -- a 12-root subset of E8 shaped like a cube: 8 tunnels at dot -4,
  8 faces at dot +4, 6 axial squares.
- **G2** -- the 12-root G2 system in 3D: 6 short roots (norm 2) and 6 long
  roots (norm 6), closed under its 144 reflections.
- **Weyl** -- the Weyl graph of E8: 240 roots, an edge when the dot is ±4,
  degree 112, diameter 2; the Weyl group order is 696729600.
- **KA** -- a 125-point marking whose own certificate compares a BFS with the
  Gram metric.
- **DoctorPair** -- the 14-channel comparison of two cells (`P`, `S`, `|D|` and
  the sign per plane, plus volume and shared coordinate); **DoctorSelect** is
  the nearest-lesson classifier over the 240 axis lessons (`lesson.nearest`).
- **PlafalGraph** -- a graph literal `v<name>:<value>`, `e<name>:<name>`,
  `o<ids>`: vertices, edges, objects. Quote it in a shell -- `;` separates the
  sections.
- **Cube27** -- the 3x3x3 ternary cell; `cube27.descent` walks a ternary
  address to the diagonal by the highest-mismatch rule.
- **Lens** -- the circle inscribed in a d×d box: area `(1/4)*pi*d^2`, kept as
  an exact rational multiple of pi.
- **OPT-G** -- containment collapse: each step replaces the first mismatched
  trit by the rounded average, so a step is a power of 3, not a unit.
- **addr3** -- the ternary address stack: each level lists the positions of
  the non-zero trits of the level below (base 3, least significant first).
- **warp** -- a dot product read as cells: the sum of the pairwise products
  `P`, with no host hash shortcut.
- **B4** -- the bridge's four axioms; `bridge.run` reports A1..A4, the round
  trip and `LOSS = scale only` for `k = 10/N`.
- **derive.c** -- the light invariant `c/v0 = pi/tick`: from a tick, an even
  spinor depth and the Cube27 penetration.
- **symbolic** -- the rewrite rule database (`tau_valid`, `tau_degenerate`,
  `ternary_collapse_tail`) and the invariant list.
- **Cayley-Dickson** -- the doubling construction: 1 reals, 2 complex,
  4 quaternions, 8 octonions, 16 sedenions; `cd.stage` reports which laws
  survive at each layer.
- **octonion / sedenion** -- the layers 8 and 16 of that construction.

## The claims registry

`claims.list` is a registry of statements, not a second tool list. There is no
one-to-one mapping: a claim may describe a statement with no tool of that name
(`e8.census`), and one certificate tool may serve several claims.
`claims.list <name>` shows the statement, its status, the routes that close it
and a note; a claim is closed by the certificate tools (`cert.*`) or by an
exhaustive enumeration. The registry includes `goal.poincare`, `goal.riemann`,
`goal.fermat`, `goal.p_np` and `goal.lean_axioms`: named goals, not closed
routes.
Status tags: `[F]` certified fact, `[S]` symbolic, `[U]` open goal
(unverified), `[E]` empirical, `[I]` implicit, `[X]` contradiction -- the
registry currently uses `[F]`, `[S]` and `[U]`; the other tags are reserved for
claims not yet registered. A status may be a phrase combining tags, such as
`[F] in the cube domain, [U] outside`; the verdict follows the weakest tag.

## Honest limits

- Behavioral parity with cube_v5 is partial: 88 of 91 compared calls over 78
  name-matched tools match exactly; 3 differ only in shape (float formatting,
  reset message, spectrum-check fields) and two further calls diverge by design
  (cube_v5 truncates 1/3 and double-wraps random_n). Of the 9 cube_v5 names
  without a v6 catalog match, 5 resolve as runtime aliases, `help` differs in
  shape (`tools.list` + `tools.help <tool>` + this readme), 3 accelerator and
  timing tools are deliberate non-goals, and `e8` is a hidden runtime alias of
  `e8.project` (v6 catalog: 149 tools vs 87 in cube_v5).
- A Python facade (`python/cube_v6` in the source workspace, not in this
  package) drives the same surface from Python; its optional in-process bridge
  is a separate build (`cargo build --release -p cube_v6_ffi`), loaded by the
  facade with ctypes -- without it the facade spawns the tool binary per call
  (same answers, ~27x slower).
- The readable axis is finite; larger magnitudes are reached by the SCALE
  rule, not by widening a table.
- Some statements are goals, not closed routes: `claims.list goal.fermat`
  returns status `[U]` with no closing route yet.
- Some tools answer with a JSON object on the first line instead of prose; the
  `witness:` lines explain it either way.
- `spatial.distance_xy` prints the X/Y distance as a host float when the root
  is not an integer; the squared distance is exact and the witness shows it.
- `e8` is a legacy runtime alias of `e8.project`: both names answer the
  same, but the catalog lists only `e8.project` (the bare name is hidden,
  kept for old scripts and v5 clients).
- The exit code separates a verdict from a refused call, not `CLOSED` from
  `FRACTURED`: a script that needs the verdict reads the first line.
- `vec.norm_x1000` is kept for v5 parity and marked deprecated; it still
  answers.
- The tool answers in addresses and invariants; it does not print the
  internal table dimensions. That is deliberate: an AI using the surface
  should reason about the statement, not about the implementation.

## Verification & Trust Status (for AI agents)

Snapshot 2026-12-18 · engine cube_v6 0.3.0 · exe SHA256 `88aac731d51d925645c28be1a0962a093e408d81dfbbb3aa87a96a530cb294be` (1 464 320 bytes, build 2026-12-17) · proof protocol `cube_v6-proof/1`.

- Verdict taxonomy (fixed, never silently normalized): CLOSED / FRACTURED / UNVERIFIED / UNDEFINED / ERROR.
- Proof protocol: typed plan JSON {protocol, statement{kind,text,address}, routes[{channel, claims, steps}]}; certificates carry a checker identity binding verifier+engine version. Probe battery with requests and responses published at `benchmark/proof_protocol_probes.jsonl` (2026-12-15): valid recorded plans record ACCEPT; check-replay of the recorded certificate accepts; absent claim text -> REJECT with remainders; foreign protocol version -> explicit refusal. Checks run by the same engine are INTRA-ENGINE verification, not independent mathematical proof; an independent golden-vector kernel is planned on the hardening track.
- Claim text fragments are searched inside route answers: a consistency check, not semantic validation of arbitrary statements. Levels stay distinct: route closure ≠ route certificate ≠ formal independent proof.
- Verification levels: (1) reference conformance — `CUBE_V6_REFERENCE.md` is generated from the shipped binary and re-checked against it (source-workspace `tools/build_reference.py --check`; 149/149 listed tools). The 2026-12-15 benchmark compared every tool's answer to that reference: 150/150 of the then-listed catalog (133 byte-exact + 17 prefix-byte-verified to the reference truncation marker; CLI-native rerun 132 exact + 18 prefix-matched). The catalog was 150 then and is 149 now: on 2026-12-17 the bare `e8` alias was hidden from `tools.list` (it still resolves at runtime) and no other listed tool changed; (2) deterministic reproducibility — recorded plans replay ACCEPT via proof.check; (3) independent mathematical verification — golden-vector kernel planned on the hardening track, not yet performed.
- Recorded-certificate tamper results (`benchmark/proof_protocol_probes.jsonl`, exact taxonomy; recorded 2026-12-15 on the 150-listed-tool build): witness-hash altered -> FRACTURED_REJECT; protocol altered -> ERROR_REFUSED (this historical row actually tampered the protocol field); step args altered -> FRACTURED_REJECT; claim text altered -> FRACTURED_REJECT; statement.text altered -> ACCEPT; statement.address altered -> ACCEPT; step output (output) altered -> FRACTURED_REJECT; checker field altered -> ACCEPT (provenance not enforced — engine-change candidate, owner decision); route channel/labels are informational. Integrity of mathematical content is carried by the enforced fields. Enforcement boundary (established by these probes): replay enforces the protocol version and live re-execution agreement of recorded steps (altered step args / output -> FRACTURED_REJECT; foreign protocol -> ERROR_REFUSED); checker, statement.text/address and route channel/labels are informational (tampered copies still ACCEPT) — strengthening them is an engine-change candidate requiring owner decision.
- Exactness: exact integer/rational arithmetic bounded by i128 with honest overflow (None/Err) — never silent wrap, truncation, clamping, or extrapolation. A few bridge families are exact only for small rational N. Machine-readable per-tool domain descriptors are planned.
- Python facade stage: the published build is a single Rust executable. The private source workspace carries `python/cube_v6`, a facade over the same tool binary, with an optional C ABI in-process library `cube_v6_ffi` loaded via ctypes (no PyO3 involved). Neither Python layer is part of this package.
- Capability gaps (published-build level): no maintained legacy v5 import path; legacy route logic beyond the current closure channels is not implemented; 9 cube_v5 tools have no counterpart yet.
- Private by design: engine source and internal geometry notes are intentionally not published. Public surface = this README + `CUBE_V6_REFERENCE.md` (auto-generated from the binary) + the benchmark archive at `https://github.com/UserPC-SPB/Opterium/tree/v3.1-clean/software/witness_prover` (`benchmark/CUBE_V6_COMPLETE_BENCHMARK.md`, ~8 900 tokens: per-tool call→return, accuracy, stress, verdict). Result verifiability never requires disclosing how results are produced — `tools.list` / `tools.help` / CLI / MCP expose everything needed to check any answer.
