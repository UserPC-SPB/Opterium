# cube_v6 -- Complete Technical Reference

**cube_v6 is a self-contained Windows x64 executable exposing the cube_v6 tool surface as a local MCP server over stdio and as a one-line CLI. Its operations are route reads over the stored integer web: every answer names the route that closed it in its `witness:` lines, and nothing is written to disk.**

- Product: `cube_v6` (engine `opterium_v3_core`), shipped as one executable
- Distribution: `cube_v6.exe` plus this reference and the product `readme.md`
- Self-contained: static C runtime, no VC++ redistributable, no data files, no Python, no network
- Stateless: no table is generated, no file is written; every call starts and ends with nothing
- Local only: no GPU, no network access

This document is the complete operational reference: the model, the protocol, the agent guide, the inventory of every tool with its real answer, the workflows, the formats, the errors, the limits and the verification protocol. The product overview is `readme.md`; this is the deep end.

Contents: [1 What is cube_v6](#1-what-is-cube_v6) - [2 The model](#2-the-model) - [3 The tool surface at a glance](#3-the-tool-surface-at-a-glance) - [4 Running it](#4-running-it) - [5 Reading an answer](#5-reading-an-answer) - [6 The AI agent operating guide](#6-the-ai-agent-operating-guide) - [7 The claims registry and the proof protocol](#7-the-claims-registry-and-the-proof-protocol) - [8 Where to look](#8-where-to-look) - [9 Complete tool reference](#9-complete-tool-reference) - [10 Practical workflows](#10-practical-workflows) - [11 Data formats and conventions](#11-data-formats-and-conventions) - [12 Errors and troubleshooting](#12-errors-and-troubleshooting) - [13 Performance characteristics](#13-performance-characteristics) - [14 Limitations and honest limits](#14-limitations-and-honest-limits) - [15 Version identification](#15-version-identification) - [16 Verification and witness-based workflows](#16-verification-and-witness-based-workflows) - [17 Glossary](#17-glossary)

## 1. What is cube_v6?

cube_v6 is the Rust re-implementation (std-only, no external crates) of the Opterium cube engine. It speaks the Model Context Protocol over stdio and also answers a plain command line. The tool surface covers exact integer and fixed-point arithmetic, the Gaussian plane, E8 root-system geometry, closure diagnostics ("Doctor"), machine-checkable certificates, the proof protocol, vector algebra, exact Fourier transforms, integer matrices, elliptic curves over finite fields and the Cayley-Dickson layers.

The engine is *address-based*: a number is an address in the integer web, a calculation is a route over stored relations, and an answer is a verdict plus the witness lines that justify it. Values stay exact -- a mantissa with a decimal exponent, `m*10^d` -- and a decimal is printed only when its expansion is finite.

Two properties shape everything else:

- **Honest verdicts.** An open answer is `UNVERIFIED` or `UNDEFINED`, never a guessed `false` and never a silently clamped number.
- **Witnesses, not trust.** Every verdict carries the route that produced it, and the certificate tools re-derive the same answer through independent channels.

## 2. The model

A number is an **address**: a cell `(x, y, z)` of the integer web, with product `x*y = N` and the derived sum `S = x+y` and difference `D = x-y`. A cell carries its own `S`, `D`, `P` and **volume** `x*y*z` (the 2D product is the face `P`, the volume is the 3D product). A calculation is a **route**: a sequence of independent relations (S/D, the product web, the volume faces) read over the stored cells, and every answer names the route it took in its `witness:` lines.

Values stay exact. A number is a mantissa with a decimal exponent, `m*10^d` (`21*10^-3 = 0.021`); `m(d)` is only a notation for that value, never an input literal. Accepted input literals are `42`, `-7`, `0.23`, `7/3`, `1b3` (bridge), `23~-2` (machine debt) and `243l4` / `23r2` (cursor shift: `l` moves the cursor left, `r` right). `~d` is the decimal debt, not a complex phase. Output text is `25e1` for a positive debt and a decimal for a negative one. A decimal is printed only when it is finite (denominator `2^a*5^b`), otherwise the exact fraction or its symbolic bridge is kept.

The readable web is finite: an address outside it answers `UNDEFINED` rather than guessing, and the witness says why (a missing domain such as `domain=missing`, or the failed relation such as `not a tunnel pair`). Its exact extent is an implementation detail and is not part of the surface -- the edge is learned by probing, never by reading a table dimension. Larger magnitudes are reached by **SCALE** -- at scale `k` sums multiply by `k` and products by `k^2`, so proportions and relations stay constant instead of the table growing. SCALE is an internal rule applied when an answer needs it; it is not a tool parameter. When a route reads a cell at a scale other than 1, the witness names it (`address 1:1 at scale 23`), never applied silently.

Tools differ in what a domain edge means: a tool that reads an address answers `UNDEFINED` (`doctor.cell`, `neighbors26`), a tool that builds a value refuses an argument it cannot represent with `ERROR` (`cubint.box`), and an arithmetic tool that does not touch the stored grid (`web.factors`, `optg.path`) accepts any exact integer it can handle. A projection tool (`e8.nearest_root`, `e8.address`) is defined for any integer vector: it answers with the projected root, and `e8.address` answers `FRACTURED` when the round trip does not close.

The phase: an address also carries a phase in `Z4 = {0,1,2,3}`, a quarter-turn orientation (`i` is the phase index, not a magnitude). A negative address is a phase, not a magnitude. The phase is reported by `cubint.witness` and lives on the Gaussian surface (`cubcomplex.*`).

## 3. The tool surface at a glance

The catalog is the authority (`tools.list`); this is the map of the families:

| family | what it answers |
|---|---|
| core numbers | `number.parse`, `pair.sum_product`, `quadratic`, `cubic`, `gcd`, `sqrt`, `root`, `prime`, `dna2`, `dnan`, `web.*` |
| cube-native integers | `cubint.*` -- arithmetic read from cells, witness and validation |
| fixed point and complex | `cubfloat.*`, `cubcomplex.*`, `rational.*` |
| E8 | `e8.*` -- roots, partners, geometry, projection, statistics, the Weyl graph |
| certificates and proof | `cert.*`, `claims.list`, `proof.*`, `tension.verify`, `cascade.fix` |
| diagnostics | `doctor.*` |
| space and addressing | `spatial.*`, `addr3.stack`, `stack.address`, `neighbors26`, `optg.path`, `warp.dot`, `field.octant`, `cube27.descent`, `lesson.nearest`, `lens.circle` |
| algebra | `mat.*`, `ec.*`, `fourier.*`, `plafal.*`, `symbolic.*`, `formula.*`, `derive.*` |
| Cayley-Dickson | `cd.stage`, `octonion.*`, `sedenion.*` |
| vectors and batching | `vec.*`, `batch.run` |
| utilities | `random.n`, `reset.cube`, `tools.list`, `tools.help` |

## 4. Running it

```
cube_v6.exe                          # MCP server on stdio (JSON-RPC 2.0)
cube_v6.exe cubic 1 0 -19 -30         # one tool call
cube_v6.exe tools.list               # the whole catalog
cube_v6.exe tools.help e8.partners    # one tool's parameters, example and details
```

With no arguments it waits for MCP input on stdin; a tool name as the first argument enters the CLI.

The exit code is `0` for any verdict the tool reaches (`CLOSED`, `FRACTURED`, `UNVERIFIED`, `UNDEFINED`) and `1` when the call itself failed (`[ERROR]`) -- so a script can tell "the statement did not close" from "the call was wrong".

### 4.1 The MCP protocol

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

A client configuration is the usual shape:

```json
{ "mcpServers": { "cube_v6": { "command": "D:\\path\\to\\cube_v6.exe" } } }
```

### 4.2 Argument mapping (CLI and MCP)

- The client sends `arguments` by name (from `inputSchema`); the server maps each name to its schema slot and hands the values to the tool in schema order. In the CLI the tokens are positional.
- An omitted optional parameter takes its documented default (for `e8.nearest_root_extended` the five extra coordinates are `0`), also when a later parameter is given: the signature shows the default as `[seed=42]`. A call that would leave a hole before a value with no declared default is refused (`cannot skip optional parameter ...`), never shifted into the wrong slot.
- A variadic parameter (`name...`) takes one token per entry: a value written with commas is ONE entry (`["1,2,3"]`), while three entries are three separate arguments; over MCP it is an array of strings.
- A flag parameter is true for `true`/`True`/`1`/`yes` and false for any other text; `spatial.move` gravity is the exception -- on unless the token is `0`, `false`, `False` or `no`.
- Every argument is text. A list-valued single parameter takes the comma form its example shows (`vec.dot 1,2,3 4,5,6`); over MCP a JSON array for such a parameter is joined by commas into ONE token (`{"a": [1,2,3]}` is `a=1,2,3`), while an array for a variadic parameter stays one token per element. An empty array is refused.
- Tool names keep their dotted form (`e8.partners`). A client that restricts function names to `[A-Za-z0-9_-]` maps `.` to `__` when registering and must map back before the call.
- A cube_v5 name resolves too: `cubint_add`, `e8_get_root` and `vec_std_x1000` are matched by reading some of their underscores as dots, and only when exactly one catalog name matches -- an ambiguous split is refused, never guessed.
- `tools/call` answers `isError: false` for every verdict -- including `FRACTURED` and `UNVERIFIED`, which are not errors -- and `isError: true` with an `ERROR` text when the tool refuses the call or the name is unknown. A missing or unknown argument is a JSON-RPC error (`-32602`) instead.
- The server is a line loop: it reads stdin until EOF and exits 0. There is no keepalive and no timeout.

## 5. Reading an answer

The first line is `[VERDICT]` followed by the payload -- prose, or a JSON value for a structured answer. The shape is per tool -- prose, a bare scalar, a JSON array or a JSON object -- and `tools.help` shows an example for each; there is no global schema. Every following `witness:` line is a step that justifies the answer.

The four verdicts:

- `CLOSED` -- the claim was verified; the witness shows how.
- `FRACTURED` -- a route did not close; the witness names the channel that failed.
- `UNVERIFIED` -- the check could not decide from the given input.
- `UNDEFINED` -- the input lies outside the tool's domain; nothing was guessed.

Every `UNVERIFIED` answer also carries a machine-readable sub-reason in its witness lines -- `reason=<token>: <detail>` -- so a consumer can tell the cases apart instead of reading prose:

- `route_unavailable` -- a route needs something the web does not hold.
- `domain_edge` -- the exact answer lies outside the addressable model (irrational root, non-monic cubic, coordinate outside the cube).
- `resource_limit` -- an exact intermediate does not fit the working type (i128 overflow), or a budget stopped the route.
- `sample_incomplete` -- only part of the space was checked.
- `routes_disagree` -- routes ran and do not agree on a shared label.
- `no_route_closed` -- an open goal, or a plan that proves nothing better.

The taxonomy is unchanged: the reason refines `UNVERIFIED` only, and a `CLOSED` answer never carries one.

An open verdict is **not** "false": it says the route did not close, not that the statement is untrue. A refused call is not a verdict: it prints `[ERROR] ...` on the CLI, and the same text with `isError: true` over MCP.

## 6. The AI agent operating guide

### 6.1 Reliable workflow

1. Discover before calling: `tools.list` (the index) and `tools.help <tool>` (parameters, a worked example, its live answer, and the details). Never guess a parameter name or an arity.
2. Start from the live answer of the example: it is computed at help time, so it is the current behavior, not a copy.
3. Call one tool, read the verdict and the witness lines, then decide the next call. A route is a chain: each step narrows the address.
4. To check a statement, prefer the certificate route: `tension.verify` / `cert.*` / `proof.record` re-derive the answer through independent channels.
5. When an answer is `UNVERIFIED` or `UNDEFINED`, read its `reason=` token and the witness before trying another route: the reason names what was missing.
6. Keep the exact text: a fraction `1/3` is exact, `0.333` is not. Never re-round an answer.

### 6.2 Bulk work

`batch.run <tool> "g1;g2;..."` runs one registered tool over up to 32 argument groups (arguments of a group split by `,`). Use it instead of looping single calls when you need the same tool over many inputs.

### 6.3 Explicit prohibitions

- Do not treat an open verdict as `false`.
- Do not clamp or re-round a returned value; the debt places the point, nothing else.
- Do not read a table dimension out of an answer: the readable axis is unpublished by design.
- Do not pass an argument containing whitespace through the CLI -- the tool line is whitespace-separated; MCP carries such arguments as one JSON string.
- Do not assume a conventional algebraic identity the tool does not document: `cubcomplex` values are Cube-native.

### 6.4 Error handling (agent side)

- `[ERROR] ...` -- the call is wrong (unknown tool, bad literal, missing argument). Fix the call; do not retry it unchanged.
- `[UNDEFINED] ...` -- the address is outside the domain. Change the address or the scale, not the spelling.
- `[UNVERIFIED] ... reason=domain_edge` -- the exact answer is not addressable. Say so honestly; do not invent a nearby answer.
- `[FRACTURED] ...` -- routes ran and disagreed. The witness names the channel; that is the finding.

## 7. The claims registry and the proof protocol

`claims.list` is a registry of statements, not a second tool list: a claim may describe a statement with no tool of that name (`e8.census`), and one certificate tool may serve several claims. `claims.list <name>` shows the statement, its status, the routes that close it and a note. The registry includes `goal.poincare`, `goal.riemann`, `goal.fermat`, `goal.p_np` and `goal.lean_axioms`: named goals, not closed routes.

Status tags: `[F]` certified fact, `[S]` symbolic, `[U]` open goal (unverified), `[E]` empirical, `[I]` implicit, `[X]` contradiction -- the registry currently uses `[F]`, `[S]` and `[U]`. A status may be a phrase combining tags; the verdict follows the weakest tag.

The proof protocol (section 16) turns a route chain into a certificate: a statement, three or more independent routes, and a checker that replays every step. `proof.record` and `proof.check` expose it over MCP.

## 8. Where to look

| if you need | read |
|---|---|
| what a number or an address is | section 2 |
| to run one call | section 4 |
| to parse a reply | section 5 |
| to connect over MCP | section 4.1 |
| every tool with its real answer | section 9 |
| a worked workflow | section 10 |
| formats and conventions | section 11 |
| an error | section 12 |
| performance | section 13 |
| what it cannot do | section 14 |
| the proof protocol | section 16 |
| a term | section 17 |

## 9. Complete tool reference

Every registered tool (149), grouped by family, exactly as the engine describes itself: the summary, the parameters, the example and its real answer, and the detailed paragraph. This section is generated from the shipped executable -- it cannot drift from the code.

### 9.1 Meta: the catalog

#### `tools.list()`

List every tool with its parameters.
Parameters: none
Example: `tools.list`

```text
[CLOSED] tools.list -- List every tool with its parameters.
tools.help(tool) -- Explain one tool.
number.parse(literal) -- Parse a human number literal into its exact address (rational + debt).
web.product(p) -- All pairs (u,v) with u*v = p, with their sum and difference.
… (146 more line(s); run the example for the full answer)
```

No arguments: every registered tool, one per line as `name(params) -- summary`. It is the index; tools.help <tool> is the per-tool authority.

#### `tools.help(tool)`

Explain one tool.
Parameters: tool text
Example: `tools.help cubic`

```text
[CLOSED] cubic(a b c d): Solve a*x^3+b*x^2+c*x+d = 0: an address read, then the exact rational route.
  parameters: a text, b text, c text, d text
  example: cubic 1 0 -19 -30
  a b c d are integers (a != 0): the address read of the cubic and then the exact rational route. CLOSED only when every root is rational and the address is readable; a rational root set without a re…
… (2 more line(s); run the example for the full answer)
```

tool is a registered name in its dotted form. The reply is the summary, the parameter list with types, a worked example and, when one exists, a detailed paragraph.

### 9.2 Numbers as addresses

#### `number.parse(literal)`

Parse a human number literal into its exact address (rational + debt).
Parameters: literal text
Example: `number.parse 1b3`

```text
[CLOSED] "1b3" = 1/3 via bridge b3 (exact; no finite base-10 expansion)
  witness: rational = 1/3
  witness: debt: none (no finite base-10 expansion; the bridge stays symbolic)
```

Accepted literals: 42, -7, 0.23, 7/3, 1b3 (base-3 bridge), 23~-2 (machine debt) and 243l4 / 23r2 (cursor shift: l left, r right). `~d` is the decimal debt here, not a complex phase. The reply is the exact rational; when the denominator is not 2^a*5^b it keeps the symbolic bridge instead of a rounded decimal.

### 9.3 The factor web

#### `web.product(p)`

All pairs (u,v) with u*v = p, with their sum and difference.
Parameters: p text
Example: `web.product 12`

```text
[CLOSED] 12 = 1*12 (S=13, D=-11) = 2*6 (S=8, D=-4) = 3*4 (S=7, D=-1)
  witness: web[12] -> 3 pair(s)
```

p is a non-negative integer: every pair (u,v) with u*v = p, each with its sum S = u+v and difference D = u-v.

#### `web.factors(n)`

The full factor web of n (every pair x*y = n).
Parameters: n text
Example: `web.factors 420`

```text
[CLOSED] 420 = 1*420 = 2*210 = 3*140 = 4*105 = 5*84 = 6*70 = 7*60 = 10*42 = 12*35 = 14*30 = 15*28 = 20*21  [12 pair(s)]
  witness: factor web: 12 pair(s)
  witness: the smallest factor 1 pairs with 420: 1*420 = 420
```

n is a positive integer: the same pairs as web.product on one line, with the pair count.

### 9.4 Pairs from sum and product

#### `pair.sum_product(s p)`

Find (x,y) with x+y = s and x*y = p by reading their address.
Parameters: s text, p text
Example: `pair.sum_product 5 6`

```text
[CLOSED] x + y = 5, x*y = 6 -> x = 2, y = 3
  witness: route_a: web=(2,3) sum=5
  witness: route_a_vs_route_b: closure: route_a(2,3) == route_b roots (2,3)
  witness: identity_4P: identity: 4P=24, S^2-D^2=24, residual=0
… (3 more line(s); run the example for the full answer)
```

s and p are integers: x and y with x+y = s and x*y = p. CLOSED when the cell is stored; UNDEFINED when no address reads the invariants (negative discriminant); UNVERIFIED when the roots are exact but no stored address holds them.

### 9.5 Core: literals, roots and primality

#### `gcd(a b)`

Greatest common divisor of two integers.
Parameters: a text, b text
Example: `gcd 12 18`

```text
[CLOSED] gcd(12, 18) = 6
  witness: Euclid on (12, 18)
```

a and b are integers: gcd(|a|, |b|), with gcd(0, 0) = 0.

#### `sqrt(n)`

Exact integer square root with remainder.
Parameters: n text
Example: `sqrt 10`

```text
[CLOSED] sqrt(10) = 3 rem 1
  witness: 3^2 = 9 <= 10 < 16 = (3+1)^2
```

n is a non-negative integer: floor(sqrt(n)) and the remainder n - r^2.

#### `root(n k)`

Exact integer k-th root with remainder.
Parameters: n text, k text
Example: `root 125 3`

```text
[CLOSED] root(125, 3) = 5 rem 0
  witness: 5^3 <= 125 < (5+1)^3
```

n and k (n >= 0, k >= 1): floor of the k-th root of n and the remainder.

#### `prime(n)`

Is n prime (its web has only 1*n)?
Parameters: n text
Example: `prime 97`

```text
[CLOSED] 97 is prime: its web is only 1*97
  witness: web of 97: 1 pair(s)
```

n is a non-negative integer: the reply answers whether n is prime; a composite names a factor.

#### `quadratic(a b c)`

Solve a*x^2+b*x+c = 0: an address read and the exact discriminant.
Parameters: a text, b text, c text
Example: `quadratic 1 -5 6`

```text
[CLOSED] x^2 - 5x + 6 = 0 -> x = 2, x = 3
  witness: route_a: web=(2,3) sum=5
  witness: route_a_vs_route_b: closure: route_a(2,3) == route_b roots (2,3)
  witness: identity_4P: identity: 4P=24, S^2-D^2=24, residual=0
… (3 more line(s); run the example for the full answer)
```

a b c are integers (a != 0): the exact discriminant b^2-4ac and the roots. A negative discriminant is UNDEFINED; CLOSED when the address route closes (rational roots inside the web); otherwise UNVERIFIED, even when the roots are exact rationals.

#### `cubic(a b c d)`

Solve a*x^3+b*x^2+c*x+d = 0: an address read, then the exact rational route.
Parameters: a text, b text, c text, d text
Example: `cubic 1 0 -19 -30`

```text
[CLOSED] x^3 - 19x - 30 = 0 -> x = -3, -2, 5  [cell(2,3,5) mirror (-,-,+) scale 1]
  witness: cubic(a=1,b=0,c=-19,d=-30)
  witness: monic: x^3 + (0)x^2 + (-19)x + (-30)
  witness: address: cell(2,3,5) mirror=(-,-,+) scale=1 roots=(-2,-3,5)
… (5 more line(s); run the example for the full answer)
```

a b c d are integers (a != 0): the address read of the cubic and then the exact rational route. CLOSED only when every root is rational and the address is readable; a rational root set without a readable address stays UNVERIFIED (never false), and a negative discriminant is UNDEFINED.

### 9.6 Addressing, neighbourhood and containment

#### `dna2(x y)`

Canonical address of a 2D pair (primitive cell, scale, swap, signs).
Parameters: x text, y text
Example: `dna2 200 300`

```text
[CLOSED] (200,300) -> cell (2,3) scale 100 swap F signs (+,+)
  witness: decode -> (200,300) (lossless)
```

x and y are integers: the primitive cell (x/g, y/g) with scale g = gcd, whether the pair is swapped, and the signs of the coordinates.

#### `dnan(coord...)`

Canonical address of an n-dimensional vector.
Parameters: coord... one or more texts
Example: `dnan 3 2 2`

```text
[CLOSED] DNAn(3, 2, 2) -> n=3 p=[2, 2, 3] g=1 perm=[1, 2, 0] signmask=0
  witness: decode -> [3, 2, 2]
```

coord is one coordinate per token in the CLI; over MCP it is an array of strings (["3","2","2"]), each entry an integer text.

#### `field.octant(x y z)`

Which octant of space a 3D point occupies.
Parameters: x text, y text, z text
Example: `field.octant 2 -3 5`

```text
[CLOSED] point (2,-3,5) lies in octant (+,-,+) (sign mask 0b101)
  witness: Field9::octant(1,-1,1) -> Octant { sx: 1, sy: -1, sz: 1 }
```

The sign of each coordinate picks the octant; a zero coordinate has no sign, so a point on a face, an edge or the centre is answered as 'no octant'.

#### `cube27.descent(tx ty tz)`

Descend a ternary cell to the main diagonal.
Parameters: tx text, ty text, tz text
Example: `cube27.descent 0 1 2`

```text
[CLOSED] tension 10 -> (0,1,2) -> (1,1,2) -> (1,1,1) tension 0 in 2 step(s)
  witness: OPT_G descent (Highest mismatch rule) on the Cube27
```

tx, ty and tz are ternary trits (0, 1 or 2); anything else is refused.

#### `lesson.nearest(x1..x8)`

The nearest DoctorSelect lesson to an 8D point.
Parameters: x1..x8 a fixed group of texts
Example: `lesson.nearest 1 0 0 0 0 0 0 0`

```text
[CLOSED] nearest lesson to [1, 0, 0, 0, 0, 0, 0, 0] is 240: axis_e0
  witness: DoctorSelect lesson table
```

x1..x8 is an 8D point: the nearest DoctorSelect lesson id and its name.

#### `lens.circle(d)`

Area of a circle inside a d x d box, symbolic in pi.
Parameters: d text
Example: `lens.circle 10`

```text
[CLOSED] circle in 10x10 box: area = 25 * pi
  witness: box is the canonical cell 1:1 at scale 10: 10^2 = 100
  witness: LENS-RUN: (1/4)*pi * box = 25 * pi
```

d is the box side: the area of the circle inscribed in the d x d box, as an exact rational multiple of pi (d^2/4 * pi).

#### `addr3.stack(value)`

Ternary address stack: each level is the positions of the non-zero trits below.
Parameters: value text
Example: `addr3.stack 12`

```text
[CLOSED] [[0, 1, 1], [0, 2], [2], [1]]
  witness: 4 levels: each level lists the positions of the non-zero trits of the level below (base 3, least significant first)
```

value is a non-negative integer address (exact, no fractional debt): its ternary digits as a stack -- each level lists the positions of the non-zero trits below it.

#### `stack.address(slots)`

A stack of slots is one address: trailing zeros keep it, the last non-zero slot is the dimension, a single non-zero slot is a line (axis).
Parameters: slots text
Example: `stack.address 2:3:0:0:8`

```text
[CLOSED] {"stack": [2, 3, 0, 0, 8], "canonical": "2:3:0:0:8", "dimension": 5, "kind": "point", "axis": 1, "nonzero_slots": [1, 2, 5]}
  witness: no trailing zero: [2, 3, 0, 0, 8] is already canonical
  witness: dimension 5 = the last non-zero slot (0 for the zero address); every slot is an x -- the same coordinate in another stack
  witness: 3 non-zero slots: a point, not a line
```

slots is a colon-separated stack (e.g. 2:3:0:0:8): trailing zeros are dropped, the last non-zero slot is the dimension, one non-zero slot is a line (axis), more is a point.

#### `neighbors26(value)`

The 26 grid neighbours (6 faces, 12 edges, 8 corners) of the address.
Parameters: value text
Example: `neighbors26 5`

```text
[CLOSED] [[6, 0, 0], [4, 0, 0], [5, 1, 0], [5, -1, 0], [5, 0, 1], [5, 0, -1], [6, 1, 0], [6, -1, 0], [4, 1, 0], [4, -1, 0], [6, 0, 1], [6, 0, -1], [4, 0, 1], [4, 0, -1], [5, 1, 1], [5, 1, -1], [5, -1, 1], [5, -1, -1], [6, 1, 1], [6, 1, -1], [6, -1, 1], [6, -1, -1], [4, 1, 1], [4, 1, -1], [4, -1, 1], [4, -1, -1]]
  witness: 26 = 6 faces + 12 edges + 8 corners around (5,0,0); the centre is an address of the readable axis
```

value is a non-negative integer address: the 26 grid neighbours (6 faces, 12 edges, 8 corners) as coordinate triples. A centre outside the readable axis is UNDEFINED, never clamped; the neighbours are lattice coordinates and may themselves lie outside the readable axis.

#### `optg.path(value)`

Containment collapse toward the diagonal, one ternary level per step.
Parameters: value text
Example: `optg.path 5`

```text
[CLOSED] [[5, 0, 0], [4, 1, 1], [1, 1, 1]]
  witness: 2 collapses: the first mismatched trit of (x, y, z) is replaced by the rounded average trit, so each step is a containment level (a power of 3), not a unit step
```

value is a non-negative integer address: the containment collapse toward the diagonal, one ternary level per step.

### 9.7 Doctor: closure diagnostics (`doctor.*`)

#### `doctor.cell(x y z)`

Verify one 3D cell across all closure channels.
Parameters: x text, y text, z text
Example: `doctor.cell 3 4 0`

```text
[CLOSED] cell(3,4,0) CLOSED [decode_P_S_D=pass identity_4P=pass parity_S_D=pass tag_roundtrip_2d=pass canon3_roundtrip=pass face_volume=pass]
  witness: cube(3,4,0).vol=0
```

x y z is a cell: every closure channel is checked (P/S/D decode, the 4P identity, parity, tag round trip, canonical round trip, face volume). CLOSED when all pass. A number route N = a*b is the cell (a, b, 0): the route closes exactly when the cell is CLOSED (runtime domain 0..9 per axis).

#### `doctor.all()`

Verify every address of the canonical domain.
Parameters: none
Example: `doctor.all`

```text
[CLOSED] canonical domain: every address CLOSED
  witness: cube.all: every address closed
```

No arguments: every address of the canonical domain is verified; the reply gives the overall verdict and names only the failing counts (nothing when every address closes).

#### `doctor.pair_coords(x1 y1 z1 x2 y2 z2)`

14-channel DoctorPair closure between two explicit points.
Parameters: x1 text, y1 text, z1 text, x2 text, y2 text, z2 text
Example: `doctor.pair_coords 1 2 3 1 2 3`

```text
[CLOSED] {"channels": {"P_XY": "MATCH", "P_XZ": "MATCH", "P_YZ": "MATCH", "S_XY": "MATCH", "S_XZ": "MATCH", "S_YZ": "MATCH", "|D|_XY": "MATCH", "|D|_XZ": "MATCH", "|D|_YZ": "MATCH", "sgn_XY": "MATCH", "sgn_XZ": "MATCH", "sgn_YZ": "MATCH", "Volume": "MATCH", "Shared": "MATCH"}, "match_count": 14, "uncertain_count": 0, "mismatch_count": 0, "net_score": 14, "weighted_score": 285, "penalty_multiplier…
  witness: 14 channels over canon points (sorted by |coordinate|): 14 of 14 match, verdict PERFECT; each channel is a plane comparison P, S, |D|, sign, volume or shared coordinate
```

Two explicit points (x1,y1,z1) and (x2,y2,z2): the 14-channel DoctorPair closure (P, S, |D| and sign per plane, plus the aggregate channels). CLOSED when every channel matches.

#### `doctor.pair(a b)`

14-channel DoctorPair between two numbers read as volumes.
Parameters: a text, b text
Example: `doctor.pair 12 18`

```text
[FRACTURED] {"channels": {"P_XY": "MISMATCH", "P_XZ": "MATCH", "P_YZ": "MISMATCH", "S_XY": "MISMATCH", "S_XZ": "MATCH", "S_YZ": "MISMATCH", "|D|_XY": "MISMATCH", "|D|_XZ": "MATCH", "|D|_YZ": "MISMATCH", "sgn_XY": "UNCERTAIN", "sgn_XZ": "MATCH", "sgn_YZ": "UNCERTAIN", "Volume": "MISMATCH", "Shared": "MATCH"}, "match_count": 5, "uncertain_count": 2, "mismatch_count": 7, "net_score": -2, "weighted_s…
  witness: 12 = [2, 2, 3] and 18 = [2, 3, 3] as volumes (a*b*c = |v|, closest to the axis); 5 of 14 channels match, verdict QUARANTINE
```

a and b are read as volumes: the divisor triplet with product |a| (|b|) closest to the axis. The 14 channels compare products, sums and |differences| on the three planes, the three sign relations, the volume and a shared coordinate. MATCH = +1, UNCERTAIN = 0, MISMATCH = -1; weighted_score uses fixed channel weights; penalty_multiplier is 100/75/50/25/10/0 by match count; the verdict is PERFECT/OK/WARN/QUARANTINE/REJECTED at 14/10/7/4 matches. CLOSED only at 14 of 14. Doctrine 2026-12-14: the 14 channels are orientation possibilities when marking Cube27 — views for laying out a stack, not 14 independent closures; a node's state is stated by three detectors (S_path/D_path/by_P trinity), and every closure routes through zero: sum fibers terminate at floor (S,0), difference rays terminate at wall (0,S±D). The example pair disagrees: a FRACTURED answer is the diagnostic naming the channels that differ.

#### `doctor.full(value)`

Full diagnostic: factors, divisors, 14-channel pair, 6-channel axis closure.
Parameters: value text
Example: `doctor.full 8`

```text
[CLOSED] {"factors": [2, 2, 2], "divisors": [1, 2, 4, 8], "divisor_count": 4, "is_perfect": false, "is_abundant": false, "is_deficient": true, "closed_count": 2, "tension": 0, "sigma_tension": -1, "route_quality": 60, "pair": {"channels": {"P_XY": "MISMATCH", "P_XZ": "MISMATCH", "P_YZ": "MISMATCH", "S_XY": "MISMATCH", "S_XZ": "MISMATCH", "S_YZ": "MISMATCH", "|D|_XY": "MATCH", "|D|_XZ": "MATCH", "…
  witness: 8 read as a volume: the divisor triplet closest to the axis, its ternary stack tension, the 14-channel pair against the axis and the 6-channel axis closure
```

factor and divisor data (perfect, abundant, deficient), then the 14-channel pair of the closest divisor triplet against the axis and its 6-channel axis closure C1..C6: three height products, on-axis, phase round-trip, D_body consistency. signature CLOSED means every channel closed, otherwise it names the failed ones. is_perfect (sigma(n) = 2n) is a number-theoretic fact, independent of the axis verdict.

#### `doctor.group(values)`

Pairwise closure of a group of values (stress over all routes).
Parameters: values text
Example: `doctor.group 2,2,4`

```text
[CLOSED] {"agreements": 24, "total_routes": 42, "stress": 42, "is_closed": true, "canon": [{"base": [1, 1, 2], "perm": [0, 1, 2], "phase": 0}, {"base": [1, 1, 2], "perm": [0, 1, 2], "phase": 0}, {"base": [1, 2, 2], "perm": [0, 1, 2], "phase": 0}], "signatures": ["FRACTURED:['C4_axis']", "FRACTURED:['C4_axis']", "FRACTURED:['C4_axis']"]}
  witness: 3 values, every pair scored on 14 channels; stress is the share of mismatches over all routes
```

Every pair of the values is scored on the 14 channels. agreements counts matching channels over all pairs and total_routes is 14 per pair; stress is the percentage that did not match (0 is perfect); is_closed is stress < 50. canon is the sorted base point and phase of each value, signatures are the per-value axis signatures, independent of is_closed: a group can close while a value's own axis signature is FRACTURED.

#### `doctor.chain(steps)`

Run tool calls in order, keep each witness, stop at the first open step.
Parameters: steps text
Example: `doctor.chain e8.dot,0,120;e8.partners,0`

```text
[CLOSED] chain 2/2 CLOSED: e8.dot -> e8.partners
  witness: step 1 e8.dot: CLOSED -- decode(0) . decode(120) = 0 (norm^2 = 8 each)
  witness: step 2 e8.partners: CLOSED -- partners (dot = -4) = [6, 7, 10, 11, 14, 15, 18, 19, 22, 23, 26, 27, 30, 31, 34, 35, 38, 39, 42, 43, 46, 47, 50, 51, 113, 141, 142, 143, 144, 145, 146, 147, 1…
```

steps is one call per step, separated by ';': tool,arg,arg;tool,arg. Each step runs the same facade call and keeps its verdict and first witness; the chain stops at the first open step. A step argument cannot contain ',' or ';' (the separators), and doctor.chain cannot call itself. Quote the whole steps argument in a shell.

### 9.8 The bridge (`bridge.*`)

#### `bridge.run(N delta value)`

BRIDGE-RUN B4: move an exact integer quantity onto the N-grid (k = 10/N) and back.
Parameters: N text, delta text, value text
Example: `bridge.run 4 1 5`

```text
[CLOSED] N=4 k=2.5 delta=1: q=5 -> 12.5 -> back 5 (roundtrip ok)
  witness: BRIDGE(id=B4, N=4, k=(25,-1), A1=ok A2=ok A3=ok A4=ok, roundtrip=ok, LOSS=scale only)
```

N is the grid size and k = 10/N the step, so N must be even with 10/N finite (N = 2^a*5^b). delta is the debt degree of value. CLOSED means the B4 bridge axioms hold and value -> value*k -> value returns exactly.

### 9.9 Derived invariants (`derive.*`)

#### `derive.c(tick depth pen_num pen_den)`

Light invariant c/v0 = pi/tick from the tick, the spinor depth and the Cube27 penetration, exact.
Parameters: tick text, depth text, pen_num text, pen_den text
Example: `derive.c 2 128 1 9`

```text
[CLOSED] c/v0 = pi/2 (tick 2): R = v0 = 3^128/2; c = pi*3^128/2^2
  witness: lambda: 3^128 == 9^64 -> true (3^128)
  witness: R = 1/sqrt(Lambda) = (3^128)/(2)
  witness: v0 = R = (3^128)/(2)
… (3 more line(s); run the example for the full answer)
```

tick, depth, pen_num, pen_den are positive integers with an even depth: the light invariant c/v0 = pi/tick at that spinor depth and Cube27 penetration. The reply gives R = v0 and c as exact fractions, never floats.

### 9.10 The E8 root system (`e8.*`)

#### `e8.decode(i)`

The 8 coordinates of an E8 root address.
Parameters: i text
Example: `e8.decode 28`

```text
[CLOSED] root 28 = [0, 2, 2, 0, 0, 0, 0, 0] (D8, norm^2 = 8)
  witness: line 28 = min(28, antipode 31)
```

i is a root index (0..239): the reply is its 8D vector with the kind (D8 or spinor), norm^2 and line. e8.get_root i gives the vector alone.

#### `e8.encode(x1..x8)`

The E8 address of 8 coordinates.
Parameters: x1..x8 a fixed group of texts
Example: `e8.encode 0 2 2 0 0 0 0 0`

```text
[CLOSED] [0, 2, 2, 0, 0, 0, 0, 0] -> root 28
  witness: decode(28) round-trips to the same vector
```

x1..x8 are eight integers of an E8 root vector (norm^2 = 8, uniform parity, sum divisible by 4): the reply is the root index. A vector that fails the recognizer is refused.

#### `e8.dot(i j)`

Inner product of two E8 roots.
Parameters: i text, j text
Example: `e8.dot 0 0`

```text
[CLOSED] root 0 . root 0 = 8 (same root)
  witness: decode(0) . decode(0) = 8 (norm^2 = 8 each)
```

i and j are root indices: their integer dot product, with the angle class (same root, orthogonal, ...).

#### `e8.spectrum(i)`

Dot histogram of one root against all 240.
Parameters: i text
Example: `e8.spectrum 0`

```text
[CLOSED] root 0 against all 240: [-8] 1 [-4] 56 [0] 126 [+4] 56 [+8] 1 (total 240)
  witness: dot_spectrum(0) sums to 240 = 240 roots
```

i is a root index (0..239); the reply is the dot histogram of root i against all 240 roots.

#### `e8.antipode(i)`

The opposite root and the line it belongs to.
Parameters: i text
Example: `e8.antipode 0`

```text
[CLOSED] root 0 -> antipode 3; line 0
  witness: decode(3) = -decode(0)
```

i is a root index: the opposite root and the line id (120 lines of two roots).

#### `e8.triangle(i j)`

The third root of the triangle through two roots.
Parameters: i text, j text
Example: `e8.triangle 0 6`

```text
[CLOSED] roots 0, 6, 31 form a tunnel (pairwise dot -4, r_i + r_j + r_k = 0)
  witness: third = encode(-(decode(0) + decode(6))) = 31
```

i and j must be a tunnel pair (root i + root j + root k = 0); when they are, the answer is the third root k. Otherwise the answer is UNDEFINED, not an error.

#### `e8.triangles(i)`

The 28 triangles through one root.
Parameters: i text
Example: `e8.triangles 0`

```text
[CLOSED] 28 triangles through root 0: (0,6,31) (0,7,30) (0,10,35) (0,11,34) (0,14,39) (0,15,38) (0,18,43) (0,19,42) (0,22,47) (0,23,46) (0,26,51) (0,27,50) (0,113,239) (0,141,225) (0,142,224) (0,143,223) (0,144,222) (0,145,221) (0,146,220) (0,147,219) (0,148,218) (0,149,217) (0,150,216) (0,151,215) (0,152,214) (0,153,213) (0,154,212) (0,155,211)
  witness: static E8 triangle table, row 0 (28 entries)
```

i is a root index: every triangle through it (root i plus the 28 tunnel pairs), from the static table. e8.triangle i j answers whether i and j are a tunnel pair; e8.triangle_geometry i j k measures one triangle.

#### `e8.partners(i)`

Dot-product census of one E8 root against all 240 (aligned / partners / neutral / self / antipode).
Parameters: i text
Example: `e8.partners 0`

```text
[CLOSED] root 0: 56 aligned (+4), 56 partners (-4), 126 neutral (0), self 1, antipode 1
  witness: partners (dot = -4) = [6, 7, 10, 11, 14, 15, 18, 19, 22, 23, 26, 27, 30, 31, 34, 35, 38, 39, 42, 43, 46, 47, 50, 51, 113, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 1…
  witness: census covers 240 of 240 roots (an E8 root has 56/56/126 partners)
```

i is a root index (0..239): the 56 partners (dot -4), the 56 aligned (dot +4), the 126 neutral (dot 0), self and antipode, with the census. e8.partners_split i splits the same partners by root kind; e8.aligned i lists the aligned roots.

#### `e8.line(i)`

The line of an E8 root: line id and antipode (120 lines of 2 roots).
Parameters: i text
Example: `e8.line 0`

```text
[CLOSED] root 0 on line 0 with antipode 3
  witness: line_id(0) = 0, line_id(3) = 0 (240 roots -> 120 lines)
```

i is a root index: its line id and antipode (240 roots -> 120 lines of two).

#### `e8.cube8()`

CUBE8: 12 roots, 8 tunnels at dot -4, 8 faces at dot +4, 6 axial squares, each verified.
Parameters: none
Example: `e8.cube8`

```text
[CLOSED] CUBE8: 12 roots; tunnels dot -4: true; faces dot +4: true; axial squares: true
  witness: cube8 roots = [0, 1, 2, 3, 4, 5, 6, 7, 28, 29, 30, 31]
  witness: each check re-derives the dot products from the 240-root codec
```

No arguments: the CUBE8 configuration -- 12 roots, 8 tunnels at dot -4, 8 faces at dot +4, 6 axial squares -- each verified.

#### `e8.g2()`

G2 root system: 12 roots (6 short, 6 long) and reflection closure.
Parameters: none
Example: `e8.g2`

```text
[CLOSED] G2: 12 roots (6 short norm 2, 6 long norm 6); reflections stay in the set: true
  witness: 144 reflections checked; roots = [[1, -1, 0], [1, 0, -1], [0, 1, -1], [-1, 1, 0], [-1, 0, 1], [0, -1, 1], [2, -1, -1], [-1, 2, -1], [-1, -1, 2], [-2, 1, 1], [1, -2, 1], [1, 1, -2]]
```

No arguments: the 12 G2 roots (6 short norm 2, 6 long norm 6) and the reflection closure.

#### `e8.ka()`

KA metric marking certificate (125-point BFS against the Gram metric).
Parameters: none
Example: `e8.ka`

```text
[CLOSED] KA metric marking verified: true
  witness: the marking's own certificate compares the 125-point BFS with the Gram metric
```

No arguments: the KA metric marking certificate, a 125-point BFS compared with the Gram metric.

#### `e8.get_root(i)`

The 8D root vector at an index (JSON list).
Parameters: i text
Example: `e8.get_root 0`

```text
[CLOSED] [2, 2, 0, 0, 0, 0, 0, 0]
  witness: root 0 is a D8 root: norm2 = 8 (every E8 root has norm2 8)
```

i is a root index (0..239): the reply is its 8D vector. e8.decode i adds the kind, norm^2 and line.

#### `e8.aligned(i)`

The 56 aligned roots (dot +4) of one root as a JSON index list.
Parameters: i text
Example: `e8.aligned 0`

```text
[CLOSED] [4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29, 32, 33, 36, 37, 40, 41, 44, 45, 48, 49, 112, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 238]
  witness: 56 aligned roots (dot +4), ascending address order
```

i is a root index (0..239): the 56 aligned roots (dot +4). e8.partners i gives them alongside the partners and the neutral roots.

#### `e8.partners_split(i)`

The 56 partners (dot -4) split into D8 and spinor indices (JSON dict).
Parameters: i text
Example: `e8.partners_split 0`

```text
[CLOSED] {"D8": [6, 7, 10, 11, 14, 15, 18, 19, 22, 23, 26, 27, 30, 31, 34, 35, 38, 39, 42, 43, 46, 47, 50, 51], "spinor": [113, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 239]}
  witness: 56 partners split by root kind: 24 D8 + 32 spinor
```

i is a root index (0..239): the 56 partners split into D8 and spinor. e8.partners i gives the same set with the full census.

#### `e8.weyl_depth(i)`

Weyl graph depth from a root: degree 112, diameter 2, order 696729600 (JSON dict).
Parameters: i text
Example: `e8.weyl_depth 0`

```text
[CLOSED] {"root_idx": 0, "depth0": 1, "depth1": 112, "depth2": 127, "diameter": 2, "weyl_order": 696729600}
  witness: Weyl graph: degree 112 = 56 partners + 56 aligned; diameter 2 by BFS over all 240 nodes
  witness: weyl_order = 696729600 = 2^14*3^5*5^2*7 (the declared order of W(E8))
```

i is a root index: the Weyl graph depth profile from that root (degree 112, diameter 2) and the Weyl group order.

#### `e8.dot_spectrum()`

The global E8 dot spectrum {-8:1, -4:56, 0:126, +4:56, +8:1} (JSON dict).
Parameters: none
Example: `e8.dot_spectrum`

```text
[CLOSED] {"-8": 1, "-4": 56, "0": 126, "4": 56, "8": 1}
  witness: uniform: the spectra of the D8 root 0 and the spinor root 120 agree: [1, 56, 126, 56, 1]
```

No arguments: the global dot spectrum of E8 against one root, as JSON.

#### `e8.root_dot(i j)`

Dot product of two E8 roots (JSON dict).
Parameters: i text, j text
Example: `e8.root_dot 0 1`

```text
[CLOSED] {"result": 0, "computed_on_the_fly": true}
  witness: decode(0) . decode(1) = 0; the spectrum of any root is {-8: 1, -4: 56, 0: 126, +4: 56, +8: 1}
```

i and j are root indices: the dot product as JSON (computed on the fly).

#### `e8.distance_matrix(indices)`

Squared-distance matrix of a list of E8 roots (JSON matrix, comma list).
Parameters: indices text
Example: `e8.distance_matrix 0,1,2`

```text
[CLOSED] [[0, 16, 16], [16, 0, 32], [16, 32, 0]]
  witness: 3 roots, squared distances in {0, 8, 16, 24, 32}: 0 on the diagonal, 32 only for antipodes
```

indices is a comma list of root indices: the squared-distance matrix between them.

#### `e8.triangle_geometry(i j k)`

Geometry of r_i+r_j+r_k=0: pairwise dots, side^2, median^2, ratio (JSON dict).
Parameters: i text, j text, k text
Example: `e8.triangle_geometry 0 6 31`

```text
[CLOSED] {"indices": [0, 6, 31], "dot_ij": -4, "dot_ik": -4, "dot_jk": -4, "side2": 24, "median2": 18, "median2_x4": 72, "ratio_x1000": 750, "closure_ok": true}
  witness: r_0 + r_6 + r_31 = 0: true; pairwise dot -4, -4, -4, side^2 = 24, median^2 = 18, median/side = 750/1000
```

i j k are root indices of a triangle (r_i+r_j+r_k = 0): pairwise dots, side^2, median^2 and the median/side ratio; closure_ok is false when they are not a triangle.

#### `e8.duality_check(i)`

Every partner p of a root: r+p is a root aligned with r (JSON dict).
Parameters: i text
Example: `e8.duality_check 0`

```text
[CLOSED] {"checked": 56, "all_ok": true, "expected": "ref + partner → aligned (dot=+4)", "algebraic_proof": "|r|²=8, dot(r,r+p)=8+(-4)=4, |r+p|²=8"}
  witness: for all 56 partners p of root 0: encode(r + p) is a root and dot(r, r + p) = 4
```

i is a root index: for every partner p, r+p is a root aligned with r -- checked for all 56 partners.

#### `e8.address(x y z [depth])`

E8 address (root, depth, debt, octant) of a 3D point and its projected back-point (JSON dict).
Parameters: x text, y text, z text, [depth] optional text
Example: `e8.address 2 2 0 0`

```text
[CLOSED] {"e8_address": {"root_idx": 0, "root_vec": [2, 2, 0, 0, 0, 0, 0, 0], "kind": "D8", "depth": 0, "debt": 0, "phase": 0, "norm2": 8}, "recovered_xyz": [2, 2, 0], "input_xyz": [2, 2, 0]}
  witness: the address keeps root 0, depth 3^0, debt 0 and octant 0: the round trip is a projection, recovered [2, 2, 0] against input [2, 2, 0]
```

x y z is a 3D address; depth (optional) overrides the ternary depth (the level of 3^depth subdivisions, 0 = the root scale; the default is 1). The reply is the nearest root plus depth, debt and phase, and the round trip back to x y z. The round trip is a projection, so it may not return the input: the witness names the recovered address and the verdict is FRACTURED when they differ.

#### `e8.nearest_root(x y [z=0])`

The E8 root nearest to a 3D point zero-padded to 8D (JSON dict).
Parameters: x text, y text, [z=0] optional text
Example: `e8.nearest_root 2 2 0`

```text
[CLOSED] {"root_idx": 0, "root_vec": [2, 2, 0, 0, 0, 0, 0, 0], "dot": 8, "kind": "D8", "input_3d": [2, 2, 0], "input_8d": [2, 2, 0, 0, 0, 0, 0, 0]}
  witness: max dot over all 240 roots = 8; ties go to the first address
```

x y [z] is a 3D address (z defaults to 0, the cube_v5 shape): the root with the maximal dot, ties to the first address. e8.nearest_root_extended takes x y z [e1..e5]; e8.address keeps depth, debt and phase and reports the round-trip projection.

#### `e8.nearest_root_extended(x y z [e1..e5=0])`

Nearest root with up to five extra 8D coordinates (JSON dict).
Parameters: x text, y text, z text, [e1..e5=0] an optional group of texts
Example: `e8.nearest_root_extended 2 2 0 1 0 0 0 0`

```text
[CLOSED] {"root_idx": 0, "root_vec": [2, 2, 0, 0, 0, 0, 0, 0], "dot": 8, "kind": "D8", "input_3d": [2, 2, 0], "input_8d": [2, 2, 0, 1, 0, 0, 0, 0], "extra_dims": [1, 0, 0, 0, 0]}
  witness: max dot over all 240 roots = 8 for the 8D address [2, 2, 0, 1, 0, 0, 0, 0]
```

x y z [e1..e5] is an 8D address: the root with the maximal dot. Missing e1..e5 default to 0. e8.nearest_root takes the first three coordinates only; e8.address keeps depth, debt and phase.

#### `e8.project(value)`

E8 projection of an integer: a direct read of the 240-root table with the gcd fold (JSON dict).
Parameters: value text
Example: `e8.project 250`

```text
[CLOSED] {"vec8": [2, 0, 0, -2, 0, 0, 0, 0], "kind": "D8", "norm2": 8, "parity_even": true, "is_valid_root": true, "seed": [10, 10, 10], "gcd": 25}
  witness: 250 reads root 9 of the 240-root table; fold: gcd(250, 240) = 10 and 250 = 10×25
```

e8 is a legacy runtime alias of e8.project (dropped from the listed surface 2026-12-14): the integer is folded onto the root system by gcd(n, 240) and projected to the nearest root; the reply is the 8D vector with its kind, norm, parity, seed and fold.

#### `e8.batch(values [return_vecs])`

E8 projection of a list of integers with kind census and dot3 per value (JSON dict).
Parameters: values text, [return_vecs] optional text
Example: `e8.batch 1,2,250`

```text
[CLOSED] {"count": 3, "kinds": {"D8": 3, "spinor": 0, "zero": 0}, "is_valid_root_count": 3, "dot3_per_value": [8, 8, 4]}
  witness: 3 values: 3 roots (3 D8 + 0 spinor), 0 zero; every root has norm2 8 and dot3 = x^2 + y^2 + z^2
```

values is a comma-separated list of integers; return_vecs (optional flag: true/True/1/yes, default false) also prints each root vector.

#### `e8.stats(values)`

Summary of the norms of a projected list: sum, mean x1000, variance x1000, kinds (JSON dict).
Parameters: values text
Example: `e8.stats 1,2,250`

```text
[CLOSED] {"count": 3, "sum_norm2": 24, "mean_norm2_x1000": 8000, "variance_norm2_x1000": 0, "min_norm2": 8, "max_norm2": 8, "kinds": {"D8": 3, "spinor": 0, "zero": 0}, "valid_root_ratio_x1000": 1000}
  witness: every projected vector is a root, so all 3 norms are 8: mean 8000 (x1000), variance 0, min = max = 8
```

values is a comma list of integers projected onto E8: count, sum/mean/variance of the norms (x1000), min/max, the kinds and the valid-root ratio.

#### `e8.spectrum_check([ref_value=1] [sample_size=240])`

The declared E8 spectrum with its sum and uniformity note (JSON dict).
Parameters: [ref_value=1] optional text, [sample_size=240] optional text
Example: `e8.spectrum_check`

```text
[CLOSED] {"ref_value": 1, "sample_size": 240, "counts": {"-8": 1, "-4": 56, "0": 126, "4": 56, "8": 1}, "expected_spectrum": {"-8": 1, "-4": 56, "0": 126, "4": 56, "8": 1}, "sum": 240, "exact": true, "off_spectrum": 0}
  witness: root 1 against the first 240 roots: every dot is in {-8,-4,0,4,8} and no count exceeds the declared spectrum; the full set reproduces it exactly
```

ref_value (optional, default 1) is a root index 0..=239 and sample_size (optional, default 240) is a count 0..=240; out-of-range values are refused, never wrapped or clamped. It samples roots: every dot must lie in the declared spectrum {-8:1, -4:56, 0:126, +4:56, +8:1} with no slot over its share. CLOSED only when the full set reproduces the spectrum exactly; a partial sample that stays inside it is UNVERIFIED; an off-spectrum dot or an over-full slot is FRACTURED.

### 9.11 Cayley-Dickson stages (`cd.*`)

#### `cd.stage(n)`

Cayley-Dickson stage n (1,2,4,8,16): which laws hold, with a counterexample witness.
Parameters: n text
Example: `cd.stage 8`

```text
[CLOSED] CD 8D: commutative=false associative=false alternative=true normed=true zero-divisors=false
  witness: e1*e2 = 0,0,0,1,0,0,0,0 but e2*e1 = 0,0,0,-1,0,0,0,0
  witness: (e1*e2)*e4 = 0,0,0,0,0,0,0,1 but e1*(e2*e4) = 0,0,0,0,0,0,0,-1
  witness: norm2(x*y) = 4 = 2 * 2
```

n is the dimension reached by Cayley-Dickson doubling: 1 reals, 2 complex, 4 quaternions, 8 octonions, 16 sedenions. It reports which laws still hold at that stage, with a counterexample witness when one fails.

### 9.12 Octonions (`octonion.*`)

#### `octonion.fano()`

The 7 Fano lines of the octonion multiplication (STS(7)).
Parameters: none
Example: `octonion.fano`

```text
[CLOSED] octonion Fano plane: (1,2,3) (1,4,5) (1,6,7) (2,4,6) (2,5,7) (3,4,7) (3,5,6)
  witness: 7 lines, 21 distinct pairs (each pair once: true), per-point counts [0, 3, 3, 3, 3, 3, 3, 3]
```

No arguments: the seven Fano lines (triples) of the octonion multiplication.

#### `octonion.associator(a b c)`

Associator [a,b,c] = (a*b)*c - a*(b*c) of three octonions (comma literals of 8 ints).
Parameters: a text, b text, c text
Example: `octonion.associator 1,0,0,0,0,0,0,0 0,1,0,0,0,0,0,0 0,0,0,1,0,0,0,0`

```text
[CLOSED] [a,b,c] = (0,0,0,0,0,0,0,0) -- zero: these three associate
  witness: (a*b)*c - a*(b*c), norm2 = 0
```

a, b and c are octonions written as 8 comma-separated integers (`1,0,0,0,0,0,0,0`).

### 9.13 Sedenions (`sedenion.*`)

#### `sedenion.annihilator(a)`

Left annihilator of a 16D sedenion (comma literal): dimension and an exact witness vector.
Parameters: a text
Example: `sedenion.annihilator 0,-1,0,0,0,0,0,0,0,0,-1,0,0,0,0,0`

```text
[CLOSED] a = (0,-1,0,0,0,0,0,0,0,0,-1,0,0,0,0,0) left annihilator dimension = 4, witness w = (0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0)
  witness: a*w = (0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0) == 0 exactly
```

a is one sedenion: 16 comma-separated integers.

### 9.14 Cube-native integers (`cubint.*`)

#### `cubint.cell(a b)`

The address (a,b): stored S = a+b, P = a*b, D = a-b.
Parameters: a text, b text
Example: `cubint.cell 7 3`

```text
[CLOSED] cell(7,3,0): S = 10, P = 21, D = 4
  witness: the address (7,3) stores the sum 10 and the product 21 side by side -- both are read, neither is computed
```

a and b are integers: the stored cell (a,b) with S = a+b, P = a*b and D = a-b.

#### `cubint.add(a b)`

Sum of two digits, read from the cell at address (a,b).
Parameters: a text, b text
Example: `cubint.add 7 3`

```text
[CLOSED] 7 + 3 = 10 (S of the address (7,3))
  witness: cell(7,3,0).s_xy = 10
```

a and b are integers: their sum read as the S of the cell (a,b).

#### `cubint.mul(a b)`

Product of two digits, read from the cell at address (a,b).
Parameters: a text, b text
Example: `cubint.mul 7 3`

```text
[CLOSED] 7 * 3 = 21 (P of the address (7,3))
  witness: cell(7,3,0).p_xy = 21
```

a and b are integers: their product read as the P of the cell (a,b).

#### `cubint.sub(a b)`

Signed difference of two digits, read from the cell at address (a,b).
Parameters: a text, b text
Example: `cubint.sub 3 7`

```text
[CLOSED] 3 - 7 = -4 (D of the address (3,7), signed)
  witness: cell(3,7,0).d_xy = -4
```

a and b are integers: the signed difference read as the D of the cell (a,b).

#### `cubint.neg(a)`

Negation of a digit, read as the signed difference of the cell at address (0,a).
Parameters: a text
Example: `cubint.neg 5`

```text
[CLOSED] -5 = -5 (D of the address (0,5))
  witness: cell(0,5,0).d_xy = 0 - 5 = -5
```

a is an integer: -a read as the D of the cell (0,a).

#### `cubint.canon(a b)`

Canonical address of a signed pair: base u:v (u<=v) + tag (sx, sy, swapped) and the cell read at u:v.
Parameters: a text, b text
Example: `cubint.canon -3 7`

```text
[CLOSED] canon(-3,7) = base 3:7, tag (sx = -1, sy = 1, swapped = false)
  witness: cell(3,7,0): S = 10, P = 21, D = -4
  witness: the tag reconstructs (-3,7) by mirror inversion -- no computation
```

a and b are signed integers: the canonical address base u:v (u <= v) with the tag (sx, sy, swapped) and the cell read at u:v.

#### `cubint.box(a b c)`

3D closure of a 2D product: box a:b:c volume, unit-layer identity, and every 2D address of the volume.
Parameters: a text, b text, c text
Example: `cubint.box 3 4 2`

```text
[CLOSED] box 3:4:2 -> vol = 24; unit layer vol = 12; 2D addresses of the volume: 3:8, 4:6
  witness: cell(3,4,1).vol = 12 == cell(3,4,2).p_xy = 12 -- the 2D product is the unit-layer volume
  witness: cell(3,4,2).vol = 24; every listed 2D address stores the same P
```

a b c are integers: the box volume a*b*c, the unit-layer volume and every 2D address (pair with its sum) of the volume.

#### `cubint.floordiv(a b)`

Floor quotient of two integers through the address (mantissa, debt, phase).
Parameters: a text, b text
Example: `cubint.floordiv 7 2`

```text
[CLOSED] 3
  witness: (7,0,0) // (2,0,0) = (3,0,0): each quotient digit counts exact subtractions of the divisor on D cells
```

a and b are integers (b != 0): floor division through the address (mantissa, debt, phase).

#### `cubint.truediv(a b)`

Exact quotient: a finite base-10 expansion as a decimal, otherwise the fraction.
Parameters: a text, b text
Example: `cubint.truediv 7 2`

```text
[CLOSED] 3.5
  witness: exact rational address: 7/2
  witness: the base-10 expansion is finite, so the decimal is the address itself
```

a and b are integers (b != 0): the exact quotient -- a finite base-10 expansion as a decimal, otherwise the fraction.

#### `cubint.mod(a b)`

Remainder of the address division, with the phase of the dividend.
Parameters: a text, b text
Example: `cubint.mod 7 2`

```text
[CLOSED] 1
  witness: (7,0,0) % (2,0,0) = (1,0,0): the remainder keeps the phase of the dividend
```

a and b are integers (b != 0): the remainder of the address division, carrying the phase of the dividend (so -7 mod 2 = -1).

#### `cubint.pow(a exp)`

Integer power by square-and-multiply over cell products.
Parameters: a text, exp text
Example: `cubint.pow 2 10`

```text
[CLOSED] 1024
  witness: square-and-multiply over cell products: (2,0,0)^10 = (1024,0,0)
```

a and exp are integers (exp >= 0): a^exp by square-and-multiply over cell products; 0^0 = 1.

#### `cubint.abs(a)`

Rotate the phase to POS: the mantissa and the debt are unchanged.
Parameters: a text
Example: `cubint.abs -5`

```text
[CLOSED] 5
  witness: (5,0,2) -> (5,0,0): the phase rotates to POS, the mantissa and the debt are unchanged
```

a is an integer: |a| -- the phase rotated to POS, mantissa and debt unchanged.

#### `cubint.witness(a)`

The address of an integer: mantissa, debt, phase and the text form (JSON).
Parameters: a text
Example: `cubint.witness 250`

```text
[CLOSED] {"mantissa": 25, "debt": 1, "orientation": 0, "value": "25e1"}
  witness: the address is (mantissa, debt, phase) = (25,1,0); its text is 25e1
```

a is an integer: its address as JSON -- mantissa, debt, orientation and the text form.

#### `cubint.validate(a)`

Check that the address is canonical: mantissa >= 0 and phase in Z4.
Parameters: a text
Example: `cubint.validate 250`

```text
[CLOSED] True
  witness: mantissa 25 >= 0 and phase 0 in Z4 = {0, 1, 2, 3}
```

a is an integer: whether its address is canonical (mantissa >= 0, phase in Z4).

### 9.15 Space (`spatial.*`)

#### `spatial.check_support(x y z)`

Is there support below (x,y,z)? The floor supports y <= 0 and the MVP layer y = 1.
Parameters: x text, y text, z text
Example: `spatial.check_support 1 1 2`

```text
[CLOSED] True
  witness: below (1,1,2): y = 1 is above the floor; support is y <= 0 (the floor) or y = 1 (the MVP single layer)
```

x y z is a point: whether something supports it. The floor supports y <= 0 and the MVP has one object layer at y = 1.

#### `spatial.place(x y z [obj_type])`

Place an object: it drops to the floor when unsupported (JSON).
Parameters: x text, y text, z text, [obj_type] optional text
Example: `spatial.place 1 3 2`

```text
[CLOSED] {"x": 1, "y": 0, "z": 2, "placed": true, "obj_type": "object"}
  witness: support at (1,3,2) is false: so gravity drops it to the floor Y=0
```

x y z place an object; obj_type (optional, default `object`) is a free-text label (it does not change the geometry). An unsupported y drops the object to the floor y = 0.

#### `spatial.move(x y z dx dy dz [gravity])`

Move by (dx,dy,dz) with gravity clamping to the floor (JSON).
Parameters: x text, y text, z text, dx text, dy text, dz text, [gravity] optional text
Example: `spatial.move 1 2 0 0 -5 0`

```text
[CLOSED] {"x": 1, "y": 0, "z": 0, "moved": true}
  witness: (1,2,0) + (0,-5,0) = (1,0,0); gravity clamped the fall to the floor Y=0 because nothing supports the landing point
```

x y z plus dx dy dz move a point; gravity (optional, default true) clamps a downward move to the floor. gravity is false only for 0, false, False or no; anything else keeps it on. With gravity off the raw y is kept. moved reports that the move was applied, not that the position changed.

#### `spatial.align_floor(y)`

Align y to the floor: 0 when y > 0, else y.
Parameters: y text
Example: `spatial.align_floor 4`

```text
[CLOSED] 0
  witness: y = 4 is above the floor, so it aligns to 0
```

y is a height: 0 when y > 0, else y.

#### `spatial.distance_xy(x1 y1 z1 x2 y2 z2)`

Distance in the X/Y plane (Z ignored).
Parameters: x1 text, y1 text, z1 text, x2 text, y2 text, z2 text
Example: `spatial.distance_xy 0 0 0 3 4 0`

```text
[CLOSED] 5
  witness: dx = -3, dy = -4, dx^2 + dy^2 = 25, sqrt = 5; z is not part of the X/Y plane
```

Two points (x1,y1,z1) and (x2,y2,z2): the Euclidean distance in the X/Y plane, Z ignored. The square is exact; the printed root is a float when it is not an integer.

#### `spatial.depth_shift(z layers)`

Shift the Z layer index by a number of layers.
Parameters: z text, layers text
Example: `spatial.depth_shift 2 3`

```text
[CLOSED] 5
  witness: layer index 2 shifted by 3 layers = 5; Z is depth, not height
```

z is a layer index and layers the shift: z + layers.

### 9.16 Vector algebra (`vec.*`)

#### `warp.dot(a b)`

Dot product as cell products P summed by S (no host hash shortcut).
Parameters: a text, b text
Example: `warp.dot 1,2,3 4,5,6`

```text
[CLOSED] 32
  witness: 3 cell products P summed pairwise by S = 32; the twist shortcut is not used because it reads a host hash, not an address
```

a and b are equal-length comma-separated lists: the dot product as cell products P summed by S (no host hash shortcut).

#### `vec.add(a b)`

Elementwise sum of two equal-length vectors, one cell read per element.
Parameters: a text, b text
Example: `vec.add 1,2,3 4,5,6`

```text
[CLOSED] [5, 7, 9]
  witness: 3 elements, each one a seed-cell read
```

a and b are equal-length comma lists: the elementwise sum, one cell read per element.

#### `vec.sub(a b)`

Elementwise difference of two equal-length vectors.
Parameters: a text, b text
Example: `vec.sub 4,5,6 1,2,3`

```text
[CLOSED] [3, 3, 3]
  witness: 3 elements, each one a seed-cell read
```

a and b are equal-length comma lists: the elementwise difference.

#### `vec.mul(a b)`

Elementwise product of two equal-length vectors.
Parameters: a text, b text
Example: `vec.mul 1,2,3 4,5,6`

```text
[CLOSED] [4, 10, 18]
  witness: 3 elements, each one a seed-cell read
```

a and b are equal-length comma lists: the elementwise product.

#### `vec.sum(a)`

The vector folded by S into one address.
Parameters: a text
Example: `vec.sum 1,2,3`

```text
[CLOSED] 6
  witness: 3 addresses folded by S
```

a is a comma list: the vector folded by S into one address.

#### `vec.dot(a b)`

Inner product: cell products P, then S.
Parameters: a text, b text
Example: `vec.dot 1,2,3 4,5,6`

```text
[CLOSED] 32
  witness: 3 products P summed by S
```

a and b are comma-separated lists of equal length (`1,2,3`), exactly as in the example.

#### `vec.min(a)`

Least address by value order.
Parameters: a text
Example: `vec.min 3,1,2`

```text
[CLOSED] 1
  witness: 3 addresses compared by value order
```

a is a comma list: the least element by value order.

#### `vec.max(a)`

Greatest address by value order.
Parameters: a text
Example: `vec.max 3,1,2`

```text
[CLOSED] 3
  witness: 3 addresses compared by value order
```

a is a comma list: the greatest element by value order.

#### `vec.scale(a k)`

The vector scaled by k (P on every element).
Parameters: a text, k text
Example: `vec.scale 1,2,3 2`

```text
[CLOSED] [2, 4, 6]
  witness: 3 elements scaled by P
```

a is a comma list and k an integer: every element multiplied by k.

#### `vec.cumsum(a)`

Running prefix sums of the vector.
Parameters: a text
Example: `vec.cumsum 1,2,3`

```text
[CLOSED] [1, 3, 6]
  witness: 3 prefix sums, each a running S
```

a is a comma list: the running prefix sums.

#### `vec.diff(a)`

Consecutive differences (length n-1).
Parameters: a text
Example: `vec.diff 1,4,9`

```text
[CLOSED] [3, 5]
  witness: 2 differences by D
```

a is a comma list: the consecutive differences (length n-1).

#### `vec.clip(a lo hi)`

Clamp every address into [lo, hi].
Parameters: a text, lo text, hi text
Example: `vec.clip 1,5,9 2 6`

```text
[CLOSED] [2, 5, 6]
  witness: 3 addresses clamped into [2, 6]
```

a is a comma list; lo and hi are bounds: every element clamped into [lo, hi].

#### `vec.sort(a [reverse])`

Value order, ascending or reversed.
Parameters: a text, [reverse] optional text
Example: `vec.sort 3,1,2`

```text
[CLOSED] [1, 2, 3]
  witness: 3 addresses in value order
```

a is a comma list; reverse (optional flag: true/True/1/yes) sorts descending; any other text keeps ascending. Ascending is the default. The order is the address order.

#### `vec.unique(a)`

First appearance order, duplicates dropped.
Parameters: a text
Example: `vec.unique 1,2,1,3`

```text
[CLOSED] [1, 2, 3]
  witness: 3 of 4 addresses kept, first appearance order
```

a is a comma list: the first appearances, duplicates dropped.

#### `vec.mean_x1000(a)`

Mean in debt format: (sum * 1000) // n.
Parameters: a text
Example: `vec.mean_x1000 1,2,3`

```text
[CLOSED] 2000
  witness: (sum * 1000) // 3: the debt shift is the SCALE address, the division a path count
```

a is a comma list: (sum * 1000) // n, the mean in debt format.

#### `vec.variance_x1000(a)`

Variance in debt format: Σ((x*1000 - mean)² // 1000) // n.
Parameters: a text
Example: `vec.variance_x1000 1,2,3`

```text
[CLOSED] 666
  witness: Σ((x*1000 - mean)² // 1000) // 3: every step is a debt shift or a path count
```

a is a comma list: the variance in debt format, sum((x*1000 - mean)^2 // 1000) // n.

#### `vec.std_x1000(a)`

Standard deviation in debt format: the integer root of the variance.
Parameters: a text
Example: `vec.std_x1000 1,2,3`

```text
[CLOSED] 25
  witness: sqrt(666) by Newton iteration: the root is an address, not a float
```

a is a comma list: the integer root (floor) of the variance in debt format.

#### `vec.norm(a)`

Euclidean norm: the integer root of Σx².
Parameters: a text
Example: `vec.norm 3,4`

```text
[CLOSED] 5
  witness: sqrt(Σx²) = sqrt(25) by Newton iteration
```

a is a comma list: the integer root of the sum of squares (floor when it is not exact).

#### `vec.norm_x1000(a)`

The norm shifted by the debt scale (deprecated in v5).
Parameters: a text
Example: `vec.norm_x1000 3,4`

```text
[CLOSED] 5000
  witness: sqrt(25) * 1000: the norm shifted by the debt scale
```

a is a comma list: the norm shifted by the debt scale (norm * 1000). Deprecated in v5: prefer vec.norm.

#### `vec.normalize_x1000(a)`

Each element * 1000 // norm.
Parameters: a text
Example: `vec.normalize_x1000 3,4`

```text
[CLOSED] [600, 800]
  witness: each element * 1000 // 5: the norm is the scale
```

a is a comma list: every element * 1000 // norm.

#### `vec.normalize_l1_x1000(a)`

Each element * 1000 // Σ|x|.
Parameters: a text
Example: `vec.normalize_l1_x1000 1,2,3`

```text
[CLOSED] [166, 333, 500]
  witness: each element * 1000 // 6: the L1 norm is the scale
```

a is a comma list: every element * 1000 // sum of absolute values (the zero vector returns zeros).

### 9.17 Tension verification (`tension.*`)

#### `tension.verify(a b [z])`

Stored three-plane tau + face volume + decode residuals of the address (a, b, z).
Parameters: a text, b text, [z] optional text
Example: `tension.verify 3 4 0`

```text
[CLOSED] {"product": 12, "verified": true, "max_tau": 0, "planes": [{"plane": "xy", "ok": true, "s": 7, "p": 12, "d": 1, "lhs": 1, "rhs": 1, "tau": 0}, {"plane": "xz", "ok": true, "s": 3, "p": 0, "d": 3, "lhs": 9, "rhs": 9, "tau": 0}, {"plane": "yz", "ok": true, "s": 4, "p": 0, "d": 4, "lhs": 16, "rhs": 16, "tau": 0}], "cell": {"s_xy": 7, "s_xz": 3, "s_yz": 4, "d_xy_pos": 0, "d_xy_neg": 1, "d_xy_…
  witness: cell(3,4,0): three stored planes, face volume and decode all close
```

a b [z] is a cell (z defaults to 0): the tau invariant per plane (xy, xz, yz) with its product; CLOSED when every plane agrees.

### 9.18 Cascade repair (`cascade.*`)

#### `cascade.fix(a b [z])`

Replace a non-closing stored cell record by the cube's canonical record at the same address.
Parameters: a text, b text, [z] optional text
Example: `cascade.fix 3 4 0`

```text
[CLOSED] {"fixed": false, "reason": "already_consistent", "product": 12, "tau": 0}
  witness: cell(3,4,0) read from the cube: tau 0, volume 0, decode 0
```

a b [z] is a cell (z defaults to 0): if an invariant fails, the reply names the fix; if it is already consistent, fixed is false with reason already_consistent.

### 9.19 Machine-checkable certificates (`cert.*`)

#### `cert.cell(a b [z])`

Machine-checkable cell certificate: statement lock, address, stored claim, residuals, derived verdict.
Parameters: a text, b text, [z] optional text
Example: `cert.cell 3 4 2`

```text
[CLOSED] {"cert": 1, "statement": "cube.cell(3,4,2)", "address": [3, 4, 2], "claim": {"x": 3, "y": 4, "z": 2, "p_xy": 12, "p_xz": 6, "p_yz": 8, "s_xy": 7, "s_xz": 5, "s_yz": 6, "d_xy": -1, "d_xz": 1, "d_yz": 2, "vol": 24}, "residuals": {"tau": 0, "volume": 0, "decode": 0}, "verdict": "CLOSED"}
  witness: statement lock cube.cell(3,4,2): the checker re-derives every claim field from the address alone
```

A certificate for one cell (x, y, z), z defaulting to 0: every derived field (the three products, sums and differences, the volume) restated, plus the residuals of re-deriving them from the address alone. CLOSED means all residuals are 0.

#### `cert.poly(a b c)`

Machine-checkable quadratic certificate: exact roots, Vieta cell address, discriminant, derived verdict.
Parameters: a text, b text, c text
Example: `cert.poly 1 -5 6`

```text
[CLOSED] {"cert": 1, "kind": "poly", "statement": "poly(1,-5,6)", "claim": {"a": 1, "b": -5, "c": 6, "disc": 1, "square": true, "roots": ["3", "2"], "cell": {"S": 5, "P": 6, "D": 1, "tau": 0}, "address": [3, 2], "routes": {"substitution": true, "vieta": true, "cube": true}}, "verdict": "CLOSED"}
  witness: disc = b^2 - 4ac = 1; square: true
  witness: every root is checked by substitution a*r^2 + b*r + c = 0, not by re-using the quadratic formula
  witness: the cell address is the pair route: S = x+y = -b/a, P = xy = c/a, D = x-y; tau = S^2 - 4P - D^2
… (1 more line(s); run the example for the full answer)
```

The certificate of a quadratic ax^2+bx+c: discriminant, whether it is a perfect square, the exact roots, the cell (S, P, D, tau) and the address, and three independent routes -- substitution, the Vieta cell, the stored cube record. CLOSED only when the three agree and the address is inside the readable web; a negative discriminant is UNDEFINED, irrational roots UNVERIFIED.

#### `cert.e8()`

Machine-checkable census of the E8 root system: 240 roots, dot spectrum, 2240 tunnels.
Parameters: none
Example: `cert.e8`

```text
[CLOSED] {"cert": 1, "kind": "e8_system", "statement": "e8.root_system", "claim": {"roots": 240, "d8": 112, "spinor": 128, "norm2": 8, "spectrum": {"-8": 1, "-4": 56, "0": 126, "4": 56, "8": 1}, "tunnels": 2240, "per_root": 28}, "verdict": "CLOSED"}
  witness: by form: 112 D8 + 128 spinor; by address: 112 + 128; split mismatches 0
  witness: every root passes is_root and has norm2 8
  witness: tunnels r+s+t=0: 6720 unordered edges / 3 = 2240, 28 per root
… (1 more line(s); run the example for the full answer)
```

The certificate of the whole E8 root system: 240 roots, the D8/spinor split, norm 8 for every root, the dot spectrum against the strict base root and the tunnel count (unordered triples r+s+t=0, edges/3). CLOSED when every count agrees with the address form.

#### `cert.route(a b [z])`

Route certificate: the address recovered three ways (S/D, product web, volume) must agree.
Parameters: a text, b text, [z] optional text
Example: `cert.route 3 4 2`

```text
[CLOSED] {"cert": 1, "kind": "route", "statement": "cube.route(3,4,2)", "address": [3, 4, 2], "claim": {"sum_diff": {"S": 7, "D": -1, "x": 3, "y": 4}, "product_web": {"P": 12, "pairs": [[1, 12], [2, 6], [3, 4]]}, "volume": {"p_xy_z": 24, "p_xz_y": 24, "p_yz_x": 24, "z": 2, "z_source": "volume"}}, "routes": {"sum_diff": "closed", "product_web": "closed", "volume": "closed"}, "verdict": "CLOSED"}
  witness: sum/difference: S = 7, D = -1 -> (3, 4) must be (3, 4) as a set -> closed
  witness: product web: P = 12, pairs [[1, 12], [2, 6], [3, 4]] must contain {3, 4} -> closed
  witness: volume: P_xy*z = 24, P_xz*y = 24, P_yz*x = 24 against V = 24; z recovered from volume = 2 -> closed
```

A certificate for one address (a, b, z), z defaulting to 0: three independent routes re-derive it from the stored record -- S/D back to the coordinates, the product web containing the pair, the volume faces pinning z. Each route is closed, fractured or line (true on an axis). FRACTURED if any route fractures; a coordinate outside the readable web is UNDEFINED.

### 9.20 Plafal graphs (`plafal.*`)

#### `plafal.tension(a b)`

Symmetric difference of two plafals by object id: 0 = CLOSED, > 0 = FRACTURED (the base tension of the plafal graph).
Parameters: a text, b text
Example: `plafal.tension v1:2,2:3 v1:2,2:4`

```text
[CLOSED] {"object_tension": 0, "only_in_a": [], "only_in_b": []}
  witness: symmetric difference by object id: 0 missing from b, 0 missing from a
  witness: 0 = CLOSED (the object sets agree), > 0 = FRACTURED
```

A plafal is a graph literal like v1:10,2:20;e1:2,2:3;o100,101 -- vertices name:value, edges name:name, objects. object_tension is the symmetric difference of object ids; 0 closes, anything else fractures. Vertex and edge VALUES are not compared here: plafal.compare counts each shared name with a different value (live: tension v1:1 v1:2 = 0, compare v1:1 v1:2 = COMPATIBLE).

#### `plafal.compare(a b)`

Plafal graph tension: vertex-count mismatch, differing shared values, edge-count mismatch -> ISOMORPHIC / COMPATIBLE / INCOMPATIBLE.
Parameters: a text, b text
Example: `plafal.compare v1:2,2:3 v2:3,3:4`

```text
[CLOSED] {"graph_tension": 0, "vertex_count_mismatch": false, "differing": [], "edge_count_mismatch": false, "verdict": "ISOMORPHIC"}
  witness: vertices 2 vs 2, edges 0 vs 0
  witness: tension counts one per reason: vertex-count mismatch, each shared name with a different value, edge-count mismatch
  witness: verdict ISOMORPHIC: 0 = ISOMORPHIC, 1..=2 = COMPATIBLE, > 2 = INCOMPATIBLE
```

Graph tension between two plafals, one point per reason: vertex count mismatch, each shared name with a different value, edge count mismatch. 0 = ISOMORPHIC (CLOSED), 1..2 = COMPATIBLE (UNVERIFIED), more = INCOMPATIBLE (FRACTURED).

#### `plafal.op(op a b)`

Union, intersection or dock of two plafals; dock keeps the order of the common objects.
Parameters: op text, a text, b text
Example: `plafal.op union v1:2,2:3 v2:3,3:4`

```text
[CLOSED] {"op": "union", "plafal": "v1:2,2:3,3:4;e;o", "conflicts": []}
  witness: 0 vertex name(s) carried two values: a's value is kept and every conflict is listed
```

op is union, intersection or dock. union merges (a's value wins, conflicts are listed), intersection keeps the shared names that agree (the discarded ones are listed), dock keeps a's order of the common objects.

### 9.21 Exact Fourier (`fourier.*`)

#### `fourier.dft(n v...)`

Direct DFT as exact integer coefficients on the zeta basis (X[k] = sum_m x[m] zeta^(k*m)).
Parameters: n text, v... one or more texts
Example: `fourier.dft 4 1 2 3 4`

```text
[CLOSED] X[0] = 10; X[1] = 1 + 2*zeta + 3*zeta^2 + 4*zeta^3; X[2] = 4 + 6*zeta^2; X[3] = 1 + 4*zeta + 3*zeta^2 + 2*zeta^3
  witness: zeta = e^(-2*pi*i/4); each X[k] is the integer coefficient vector of zeta^0..zeta^(3)
```

n is the length and v0..v(n-1) are integers: the DFT of x as the integer coefficients of zeta^0..zeta^(n-1) for every output k (zeta = e^(-2*pi*i/n)). The transform is exact: no irrational number is ever evaluated. fourier.fft reaches the same coefficients through the address split N = a*b (a = least prime factor) and certifies equality with the direct DFT. The route N = a*b has the address cell (a, b, 0): doctor.cell a b 0 and tension.verify a b 0 close it when both factors are inside the runtime domain 0..9; the canonical least-factor split can leave the domain (N=20: 2*10 is UNDEFINED, 4*5 is CLOSED). fourier.fft certifies the canonical split only.

#### `fourier.fft(n v...)`

The same DFT through the split N = a*b; witness: every output equals the direct DFT.
Parameters: n text, v... one or more texts
Example: `fourier.fft 10 1 2 3 4 5 6 7 8 9 10`

```text
[CLOSED] X[0] = 55; X[1] = 1 + 2*zeta + 3*zeta^2 + 4*zeta^3 + 5*zeta^4 + 6*zeta^5 + 7*zeta^6 + 8*zeta^7 + 9*zeta^8 + 10*zeta^9; X[2] = 7 + 9*zeta^2 + 11*zeta^4 + 13*zeta^6 + 15*zeta^8; X[3] = 1 + 8*zeta + 5*zeta^2 + 2*zeta^3 + 9*zeta^4 + 6*zeta^5 + 3*zeta^6 + 10*zeta^7 + 7*zeta^8 + 4*zeta^9; X[4] = 7 + 13*zeta^2 + 9*zeta^4 + 15*zeta^6 + 11*zeta^8; X[5] = 25 + 30*zeta^5; X[6] = 7 + 11*zeta^2 + 15*…
  witness: zeta = e^(-2*pi*i/10); each X[k] is the integer coefficient vector of zeta^0..zeta^(9)
  witness: the split N = 2*5 reproduces all 10 outputs of the direct DFT
```

n is the length and v0..v(n-1) are integers: the DFT of x as the integer coefficients of zeta^0..zeta^(n-1) for every output k (zeta = e^(-2*pi*i/n)). The transform is exact: no irrational number is ever evaluated. fourier.fft reaches the same coefficients through the address split N = a*b (a = least prime factor) and certifies equality with the direct DFT. The route N = a*b has the address cell (a, b, 0): doctor.cell a b 0 and tension.verify a b 0 close it when both factors are inside the runtime domain 0..9; the canonical least-factor split can leave the domain (N=20: 2*10 is UNDEFINED, 4*5 is CLOSED). fourier.fft certifies the canonical split only.

#### `fourier.plan(n)`

The radix plan of N and the multiplication count (direct vs split).
Parameters: n text
Example: `fourier.plan 10`

```text
[CLOSED] N = 10: radix plan [2, 5]; multiplications direct 90 vs split 60
  witness: the split is cheaper when N is composite; a prime N keeps the direct count
```

n is the length: its prime factors (the radix plan) and the complex-multiplication count of the direct DFT N*(N-1) against the split FFT (M(p) = p*(p-1), M(N) = b*M(a) + N + a*M(b)).

#### `fourier.address(n k)`

The Z4 phase of zeta^k for N = 4: the cube's own quarter turns.
Parameters: n text, k text
Example: `fourier.address 4 1`

```text
[CLOSED] zeta^1 = -i (quarter turn, Z4 phase 1)
  witness: cubcomplex: i is the quarter turn (Z4 phase 1), i*i = -1 is the half turn (phase 2)
```

n and k: for n = 4 the Z4 phase of zeta^k (zeta = -i): 1, -i, -1, i -- the quarter turns of the cube.

### 9.22 Exact integer matrices (`mat.*`)

#### `mat.mul(a b)`

Product of two integer matrices (row literal "1,2;3,4").
Parameters: a text, b text
Example: `mat.mul 1,2;3,4 5,6;7,8`

```text
[CLOSED] A*B = 19,22;43,50
  witness: entry (i,j) = sum over k of cell(a[i][k], b[k][j]).P -- 2 x 2 result
```

a and b are matrices as row literals "1,2;3,4" (rows by ';', entries by ','): the product, one cell read per entry (entry (i,j) = sum over k of cell(a[i][k], b[k][j]).P).

#### `mat.det(a)`

Determinant of a square integer matrix by cofactor expansion.
Parameters: a text
Example: `mat.det 1,2;3,4`

```text
[CLOSED] det = -2
  witness: cofactor expansion: a signed sum of cell products
```

a is a square matrix (row literal): its determinant by cofactor expansion, exact integer.

#### `mat.transpose(a)`

Transpose: the address (i,j) becomes (j,i).
Parameters: a text
Example: `mat.transpose 1,2;3,4`

```text
[CLOSED] A^T = 1,3;2,4
  witness: 2 x 2 -> 2 x 2
```

a is a matrix (row literal): its transpose -- the address (i,j) becomes (j,i).

### 9.23 Elliptic curves over Z_p (`ec.*`)

#### `ec.discriminant(a b)`

The discriminant -16*(4a^3+27b^2) of a cubic curve y^2 = x^3+ax+b.
Parameters: a text, b text
Example: `ec.discriminant 2 3`

```text
[CLOSED] discriminant = -4400
  witness: -16*(4a^3+27b^2) = -16*(32 + 243) = -16*275 = -4400
```

a and b are integers: the exact discriminant -16*(4a^3+27b^2) of the curve y^2 = x^3+ax+b. A nonzero discriminant mod p makes the curve smooth (the group law is well-defined).

#### `ec.points(a b p)`

All affine points y^2 = x^3+ax+b mod p (prime p): the enumeration of the curve.
Parameters: a text, b text, p text
Example: `ec.points 2 3 7`

```text
[CLOSED] 5 affine points: 2,1; 2,6; 3,1; 3,6; 6,0 (+O = 6 total)
  witness: exhaustive enumeration: x in 0..7, every y in 0..7 with y^2 = x^3 + 2*x + 3 mod 7
```

a and b are integers and p is a prime: every affine point (x,y) with 0 <= x < p, 0 <= y < p and y^2 = x^3+ax+b mod p, in x,y order. Refuses honestly on a non-prime p or a singular curve (discriminant 0 mod p).

#### `ec.add(p1 p2 a b p)`

The group law P+Q on a smooth curve over Z_p (double-and-add base; O for P+(-P)).
Parameters: p1 text, p2 text, a text, b text, p text
Example: `ec.add 2,1 3,1 2 3 7`

```text
[CLOSED] 2,1 + 3,1 = 2,6
  witness: group law P+Q: third intersection of the line through 2,1 and 3,1 with the curve
  witness: the result (2,6) satisfies y^2 = x^3 + 2*x + 3 mod 7 (1 == 1)
```

p1 and p2 are points as "x,y" strings (or O for the point at infinity), a and b the curve coefficients, p a prime: the sum P+Q by the group law -- P+O = P, P+(-P) = O, doubling through the tangent (the third intersection), x1 != x2 through the secant (y2-y1)/(x2-x1) mod p.

#### `ec.mul(point k a b p)`

Scalar multiple k*P on a smooth curve over Z_p (double-and-add).
Parameters: point text, k text, a text, b text, p text
Example: `ec.mul 2,1 3 2 3 7`

```text
[CLOSED] 3*(2,1) = 6,0
  witness: 3*2,1 by double-and-add: the bit expansion of k doubles the base and adds it into the accumulator
  witness: the result (6,0) satisfies y^2 = x^3 + 2*x + 3 mod 7 (0 == 0)
```

point is a "x,y" string (or O), k an integer (negative k negates), a and b the curve coefficients, p a prime: k*P by double-and-add over the group law; k = 0 gives O.

### 9.24 Batch execution (`batch.*`)

#### `batch.run(tool groups)`

One tool over many argument groups: groups split by ';', args by ','.
Parameters: tool text, groups text
Example: `batch.run e8.dot 0,0;0,1`

```text
[CLOSED] [0] [CLOSED] root 0 . root 0 = 8 (same root)
[1] [CLOSED] root 0 . root 1 = 0 (90 degrees (orthogonal))
  witness: group 0 = e8.dot 0,0: decode(0) . decode(0) = 8 (norm^2 = 8 each)
  witness: group 1 = e8.dot 0,1: decode(0) . decode(1) = 0 (norm^2 = 8 each)
```

tool is a registered tool name; groups are argument groups split by ';', each group's arguments by ',' (so no argument inside a group may itself contain ',' or ';'). One call per group, answers in order. batch.run cannot call itself; at most 32 groups.

### 9.25 The claims registry (`claims.*`)

#### `claims.list([name])`

The statement catalog: every certifiable statement with its status tag and the routes that close it.
Parameters: [name] optional text
Example: `claims.list cert.cell`

```text
[CLOSED] {"name": "cert.cell", "statement": "cube.cell(x,y,z)", "status": "[F]", "routes": "tau on three planes, three volume faces, decode of the stored record", "note": "every canonical address accepted by an independent re-derivation of every claim field"}
  witness: status tags: [F] certified fact, [S] symbolic, [U] open goal (unverified), [E] empirical, [I] implicit, [X] contradiction; the verdict mirrors the status: [U] answers UNVERIFIED
```

Without a name: every claim with its status. With a name: statement, status, routes and note. Status tags: [F] certified fact, [S] symbolic, [U] open goal (unverified), [E] empirical, [I] implicit, [X] contradiction; [E], [I] and [X] are reserved and no current claim uses them.

### 9.26 The proof protocol (`proof.*`)

#### `proof.record(plan)`

Fill a plan's steps with the live answers, check it, and return the recorded certificate JSON: ACCEPT or REJECT with the remainders.
Parameters: plan text
Example: `proof.record {"protocol":"cube_v6-proof/1","statement":{"kind":"tau_zero","text":"cell_2:2:0","address":"2:2:0"},"routes":[{"channel":"tension","claims":[{"label":"tau","text":"\"tau\""}],"steps":[{"tool":"tension.verify","args":["2","2","0"]}]},{"channel":"cell","claims":[{"label":"tau","text":"\"tau\""}],"steps":[{"tool":"cert.cell","args":["2","2","0"]}]},{"channel":"route","claims":[{"label":"ok","text":"\"verdict\""}],"steps":[{"tool":"cert.route","args":["2","2","0"]}]}]}`

```text
[CLOSED] ACCEPT; certificate: {"protocol":"cube_v6-proof/1","statement":{"kind":"tau_zero","text":"cell_2:2:0","address":"2:2:0"},"checker":"cube_v6-verify 0.3.0 (engine cube_v6 0.3.0)","routes":[{"channel":"tension","claims":[{"label":"tau","text":"\"tau\""}],"steps":[{"tool":"tension.verify","args":["2","2","0"],"verdict":"CLOSED","output":"{\"product\": 4, \"verified\": true, \"max_tau\": 0, \…
  witness: every route replayed to its recorded answer and the routes agree on their shared claims
```

plan is one compact JSON token: protocol, statement (kind tau_zero|closed, text, address a:b[:c]) and routes, each with a channel, claims (label + text that must appear in the route's last answer) and steps (tool + args). The engine fills every step's verdict, output and witness hash, then checks the certificate: at least three routes on distinct channels, every step replays to the recorded answer and every shared claim agrees. A tau_zero statement is anchored by tension.verify independently of the routes. The reply carries the recorded certificate JSON.

#### `proof.check(certificate)`

Replay a recorded certificate against the live engine: ACCEPT, or REJECT with every remainder.
Parameters: certificate text
Example: `proof.check {"protocol":"cube_v6-proof/1","statement":{"kind":"tau_zero","text":"cell_2:2:0","address":"2:2:0"},"routes":[{"channel":"tension","claims":[{"label":"tau","text":"\"tau\""}],"steps":[{"tool":"tension.verify","args":["2","2","0"]}]},{"channel":"cell","claims":[{"label":"tau","text":"\"tau\""}],"steps":[{"tool":"cert.cell","args":["2","2","0"]}]},{"channel":"route","claims":[{"label":"ok","text":"\"verdict\""}],"steps":[{"tool":"cert.route","args":["2","2","0"]}]}]}`

```text
[FRACTURED] REJECT (10 remainder(s)); certificate: {"protocol":"cube_v6-proof/1","statement":{"kind":"tau_zero","text":"cell_2:2:0","address":"2:2:0"},"checker":"","routes":[{"channel":"tension","claims":[{"label":"tau","text":"\"tau\""}],"steps":[{"tool":"tension.verify","args":["2","2","0"],"verdict":"","output":"","witness_hash":""}]},{"channel":"cell","claims":[{"label":"tau","text":"\"tau\""…
  witness: checker '' is not a cube_v6-verify checker
  witness: remainder at route 'tension' step 'tension.verify 2 2 0': recorded []  / live [CLOSED] {"product": 4, "verified": true, "max_tau": 0, "planes": [{"plane": "xy", "ok": true, "s": 4, "p": 4,…
  witness: route 'tension' step 'tension.verify 2 2 0' ends [], not CLOSED:
… (7 more line(s); run the example for the full answer)
```

certificate is one compact JSON token in the recorded form (as proof.record returns it): the checker replays every step against the live engine and compares verdict, output and witness hash; two replays of a step must agree. A plan whose steps carry no recorded answers is rejected with the remainders -- run proof.record first. The certificate is a route-level argument, not a proof that the engine is correct.

### 9.27 Reset (`reset.*`)

#### `reset.cube()`

Reports ok: v6 is stateless, so there is no mutable space to reset.
Parameters: none
Example: `reset.cube`

```text
[CLOSED] {"status": "ok", "message": "Nothing to reset: cube_v6 is stateless."}
  witness: there is no mutable space to reset: every answer is recomputed from the seed
```

Nothing is kept between calls in cube_v6, so there is no state to reset: every answer is recomputed from the seed.

### 9.28 Deterministic pseudo-random (`random.*`)

#### `random.n(n [seed=42] [bound=0])`

Deterministic LCG sequence: an address walk, not a random fact.
Parameters: n text, [seed=42] optional text, [bound=0] optional text
Example: `random.n 3`

```text
[CLOSED] {"values": [1250496027, 1116302264, 1000676753], "n": 3, "seed": 42, "bound": 0}
  witness: LCG state = (state * 1103515245 + 12345) mod 2^31, 3 values; the sequence is a deterministic address walk, not a random fact
```

n values (at most 100000), with seed 42 and bound 0 by default: bound 0 returns the raw 31-bit state, bound k returns state % k.

### 9.29 Symbolic rewriting (`symbolic.*`)

#### `symbolic.rewrite(expr_type [args...])`

Rewrite an expression to normal form with the default rule database.
Parameters: expr_type text, [args...] zero or more texts
Example: `symbolic.rewrite tau 10 25 0`

```text
[CLOSED] {"normal_form": "τ(10, 25, 0)", "trace": []}
  witness: tau rewrites to τ(10, 25, 0) in 0 steps; each step names the rule that matched. The containment rule never fires: the plane label is not an expression, and the ternary rule only matches a …
```

expr_type is tau (needs S P D), coord (needs x y z), valid (at most one object token) or ternary (a comma-separated list of trits; an optional trailing true keeps the tail marker). The rules are tau_valid (valid(o) -> True), tau_degenerate (τ(0,0,0) -> 0) and ternary_collapse_tail (<d,...> -> <d> when one digit). The reply is the normal form and the trace of the rules that fired: an empty trace means no rule matched, i.e. the expression was already normal. valid does not parse its object: it is the v5 marker rule, and τ = S² - 4P - D² is zero for every cell.

#### `symbolic.invariants()`

The invariant database: coordinate symmetry, tau, E8 self dot.
Parameters: none
Example: `symbolic.invariants`

```text
[CLOSED] {"invariants": {"coord_symmetry": "((?x:?y:?z)[XY] = (?z:?x:?y)[XY])", "tau_invariant": "(τ(?S, ?P, ?D) = (((?S * ?S) - (4 * ?P)) - (?D * ?D)))", "e8_self_dot": "((?r dot ?r) = 8)"}}
  witness: 3 invariants: a statement is an address relation, not a computation
```

No arguments: the invariant database as expressions -- coordinate symmetry, the tau invariant and the E8 self dot.

### 9.30 The Gaussian plane (`cubcomplex.*`)

#### `cubcomplex.add(a_re a_im b_re b_im)`

Gaussian sum (a+bi)+(c+di) in the {1,i} plane of the quaternions.
Parameters: a_re text, a_im text, b_re text, b_im text
Example: `cubcomplex.add 1 2 3 4`

```text
[CLOSED] 4 + 6i
  witness: the plane is two independent axes: translation adds each coordinate -- (1,2) + (3,4) = (4,6)
  witness: cell(1,3,0).s_xy = 4 reads the real-axis sum
```

a_re a_im b_re b_im are integers: the Gaussian sum (a+bi)+(c+di).

#### `cubcomplex.sub(a_re a_im b_re b_im)`

Gaussian difference (a+bi)-(c+di) in the {1,i} plane.
Parameters: a_re text, a_im text, b_re text, b_im text
Example: `cubcomplex.sub 3 4 1 2`

```text
[CLOSED] 2 + 2i
  witness: difference of plane vectors -- (3,4) - (1,2) = (2,2); the sign is a direction, not a magnitude
  witness: cell(3,1,0).d_xy = 2 reads the real-axis difference
```

a_re a_im b_re b_im are integers: the Gaussian difference (a+bi)-(c+di).

#### `cubcomplex.mul(a_re a_im b_re b_im)`

Gaussian product: rotation composed with scaling in the {1,i} plane; the norm multiplies.
Parameters: a_re text, a_im text, b_re text, b_im text
Example: `cubcomplex.mul 3 4 1 -2`

```text
[CLOSED] 11 - 2i
  witness: span{1,i} of the quaternions: i is the quarter turn (Z4 phase 1) and i*i = -1 is the half turn (phase 2), so the product is a rotation composed with a scaling
  witness: norm2 multiplies: (25) * (5) = 125 -- the area scales by |z1|^2*|z2|^2
```

a_re a_im b_re b_im are integers: the Gaussian product (a+bi)(c+di) -- a rotation composed with a scaling, so the norms multiply.

#### `cubcomplex.conj(re im)`

Conjugate a+bi -> a-bi: reflection across the real axis (Z4 phase negated).
Parameters: re text, im text
Example: `cubcomplex.conj 3 4`

```text
[CLOSED] 3 - 4i
  witness: reflection across the real axis: the imaginary phase is negated (Z4: 1 <-> 3, 0 and 2 fixed); norm2 25 is unchanged
```

re im are integers: the conjugate a+bi -> a-bi (the Z4 phase negated).

#### `cubcomplex.abs(re im)`

Magnitude |a+bi| = exact integer square root of a^2+b^2 (floor when not a square).
Parameters: re text, im text
Example: `cubcomplex.abs 3 4`

```text
[CLOSED] 5
  witness: norm2 = 3^2 + 4^2 = 25; isqrt = (5, 0) with 25 = 5^2 + 0
  witness: exact: the magnitude 5 closes the address
```

re im are integers: |a+bi|, the integer square root of a^2+b^2 (floor when it is not a square).

#### `cubcomplex.pow(re im exp)`

Gaussian power (a+bi)^n for n >= 0 by repeated plane rotation.
Parameters: re text, im text, exp text
Example: `cubcomplex.pow 1 1 4`

```text
[CLOSED] -4
  witness: repeated plane rotation: exponent 4; |z|^2 = 2
  witness: norm2(z^4) = 16 == 2^4 = true -- the magnitude is exponentiated, the phase is wrapped in Z4
```

re im exp are integers (exp >= 0): (a+bi)^exp by repeated plane rotation.

#### `cubcomplex.neg(re im)`

Negate a Gaussian integer: the half turn applied to the address.
Parameters: re text, im text
Example: `cubcomplex.neg 3 -4`

```text
[CLOSED] -3 + 4i
  witness: negation is the half turn (phase 2) applied to the address (3,-4) -> (-3,4); norm2 stays 25
```

re im are integers: -(a+bi), the half turn applied to the address.

### 9.31 Exact fixed-point arithmetic (`cubfloat.*`)

#### `cubfloat.add(a b)`

Fixed-point sum: powers of ten aligned on the minimum debt, exact (no float).
Parameters: a text, b text
Example: `cubfloat.add 0.1 0.2`

```text
[CLOSED] 0.3
  witness: powers of ten aligned on the minimum debt: (1,-1) + (2,-1) = (3,-1)
  witness: no rounding: every digit is exact, the debt only places the point
```

a and b are decimal literals: the exact fixed-point sum, aligned on the minimum debt (no float).

#### `cubfloat.sub(a b)`

Fixed-point difference, exact on the debt representation.
Parameters: a text, b text
Example: `cubfloat.sub 1.5 0.75`

```text
[CLOSED] 0.75
  witness: powers of ten aligned on the minimum debt: (15,-1) - (75,-2) = (75,-2)
  witness: no rounding: every digit is exact, the debt only places the point
```

a and b are decimal literals: the exact fixed-point difference.

#### `cubfloat.mul(a b)`

Fixed-point product: mantissas multiply, debts add -- exact.
Parameters: a text, b text
Example: `cubfloat.mul 1.5 0.5`

```text
[CLOSED] 0.75
  witness: debts add and mantissas multiply: (15,-1) * (5,-1) = (75,-2)
  witness: no rounding: every digit is exact, the debt only places the point
```

a and b are decimal literals: mantissas multiply and debts add -- exact.

#### `cubfloat.div(a b)`

Exact rational quotient; a finite base-10 expansion is printed as a decimal, otherwise the fraction stays.
Parameters: a text, b text
Example: `cubfloat.div 1 2`

```text
[CLOSED] 0.5
  witness: exact rational address: 1/2
  witness: the base-10 expansion is finite, so the decimal is the address itself
```

a and b are decimal literals (b != 0): the exact quotient; a finite base-10 expansion is printed as a decimal, otherwise the fraction stays.

#### `cubfloat.neg(a)`

Negate a fixed-point number (sign of the mantissa).
Parameters: a text
Example: `cubfloat.neg 2.5`

```text
[CLOSED] -2.5
  witness: (25,-1) -> (-25,-1): only the sign of the mantissa changes
```

a is a decimal literal: its negation (the sign of the mantissa).

#### `cubfloat.abs(a)`

Absolute value of a fixed-point number.
Parameters: a text
Example: `cubfloat.abs -2.5`

```text
[CLOSED] 2.5
  witness: (-25,-1) -> (25,-1): only the sign of the mantissa changes
```

a is a decimal literal: its absolute value.

### 9.32 Exact rational arithmetic (`rational.*`)

#### `rational.add(a b)`

Exact rational sum of two literals (any accepted form); a finite base-10 result prints as a decimal.
Parameters: a text, b text
Example: `rational.add 1/3 1/6`

```text
[CLOSED] 0.5
  witness: exact rational address: (1/3) + (1/6) = 1/2
  witness: the base-10 expansion is finite, so the decimal is the address itself
```

a and b are literals in any accepted form (42, 0.23, 7/3, 1b3, 23~-2, 243l4): the exact sum as a rational address.

#### `rational.sub(a b)`

Exact rational difference of two literals; a finite base-10 result prints as a decimal.
Parameters: a text, b text
Example: `rational.sub 1 1/3`

```text
[CLOSED] 2/3
  witness: exact rational address: (1) - (1/3) = 2/3
  witness: no finite base-10 expansion: the address stays a fraction (printing a decimal would truncate -- an approximation)
```

a and b are literals in any accepted form: the exact difference a - b.

#### `rational.mul(a b)`

Exact rational product of two literals -- (1/3)*3 = 1 without rounding.
Parameters: a text, b text
Example: `rational.mul 1b3 3`

```text
[CLOSED] 1
  witness: exact rational address: (1/3) * (3) = 1/1
  witness: the base-10 expansion is finite, so the decimal is the address itself
```

a and b are literals in any accepted form: the exact product, so divided values never round.

#### `rational.div(a b)`

Exact rational quotient of two literals (b != 0); a finite base-10 result prints as a decimal.
Parameters: a text, b text
Example: `rational.div 1/3 3`

```text
[CLOSED] 1/9
  witness: exact rational address: (1/3) / (3) = 1/9
  witness: no finite base-10 expansion: the address stays a fraction (printing a decimal would truncate -- an approximation)
```

a and b are literals in any accepted form (b != 0): the exact quotient.


## 10. Practical workflows

Every command below is executed when this document is built, and the answer shown is the engine's real output -- not a copy. Long answer lines are elided with `\u2026`; run the command for the full text.

### 10.1 First call

Discover a tool, then run its example:

```text
$ cube_v6.exe tools.help gcd
[CLOSED] gcd(a b): Greatest common divisor of two integers.
  parameters: a text, b text
  example: gcd 12 18
  a and b are integers: gcd(|a|, |b|), with gcd(0, 0) = 0.
  example answer: [CLOSED] gcd(12, 18) = 6
  witness: tool gcd is registered
```

### 10.2 Exact decimal where IEEE would fail

0.1 + 0.2 is exactly 0.3: the debts add and the mantissas add as integers.

```text
$ cube_v6.exe cubfloat.add 0.1 0.2
[CLOSED] 0.3
  witness: powers of ten aligned on the minimum debt: (1,-1) + (2,-1) = (3,-1)
  witness: no rounding: every digit is exact, the debt only places the point
```

### 10.3 A fraction stays exact

A non-terminating quotient is kept as a fraction -- the bridge -- never truncated.

```text
$ cube_v6.exe cubint.truediv 1 3
[CLOSED] 1/3
  witness: exact rational address: 1/3
  witness: no finite base-10 expansion: the address stays a fraction (printing a decimal would truncate -- an approximation)
```

and exact rational arithmetic carries it further, so a divided value can be multiplied back:

```text
$ cube_v6.exe rational.mul 1b3 3
[CLOSED] 1
  witness: exact rational address: (1/3) * (3) = 1/1
  witness: the base-10 expansion is finite, so the decimal is the address itself
```

### 10.4 Diagnose a number

`doctor` factorizes, finds the divisor structure and reads the cell channels:

```text
$ cube_v6.exe doctor 28
[FRACTURED] {"factors": [2, 2, 7], "divisors": [1, 2, 4, 7, 14, 28], "divisor_count": 6, "is_perfect": true, "is_abundant": false, "is_deficient": false, "closed_count": 3, "tension": 2, "sigma_tension": 0, "route_quality": 185, "pair": {"channels": {"P_XY": "MISMATCH", "P_XZ": "MISMATCH", "P_YZ": "MISMATCH", "S_XY": "MISMATCH", "S_XZ": "MISMATCH", "S_YZ": "MISMATCH", "|D|_XY": "MATCH", "|D|_XZ":…
  witness: 28 read as a volume: the divisor triplet closest to the axis, its ternary stack tension, the 14-channel pair against the axis and the 6-channel axis closure
```

### 10.5 The E8 shell of one root

```text
$ cube_v6.exe e8.partners 0
[CLOSED] root 0: 56 aligned (+4), 56 partners (-4), 126 neutral (0), self 1, antipode 1
  witness: partners (dot = -4) = [6, 7, 10, 11, 14, 15, 18, 19, 22, 23, 26, 27, 30, 31, 34, 35, 38, 39, 42, 43, 46, 47, 50, 51, 113, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 239]
  witness: census covers 240 of 240 roots (an E8 root has 56/56/126 partners)
```

### 10.6 A machine-checkable certificate for a cell

```text
$ cube_v6.exe cert.cell 2 2 0
[CLOSED] {"cert": 1, "statement": "cube.cell(2,2,0)", "address": [2, 2, 0], "claim": {"x": 2, "y": 2, "z": 0, "p_xy": 4, "p_xz": 0, "p_yz": 0, "s_xy": 4, "s_xz": 2, "s_yz": 2, "d_xy": 0, "d_xz": 2, "d_yz": 2, "vol": 0}, "residuals": {"tau": 0, "volume": 0, "decode": 0}, "verdict": "CLOSED"}
  witness: statement lock cube.cell(2,2,0): the checker re-derives every claim field from the address alone
```

### 10.7 The proof protocol round trip

`proof.record` fills a plan from the live engine and checks it; the reply carries the recorded certificate:

```text
$ cube_v6.exe proof.record {"protocol":"cube_v6-proof/1","statement":{"kind":"tau_zero","text":"cell_2:2:0","address":"2:2:0"},"routes":[{"channel":"tension","claims":[{"label":"tau","text":"\"tau\""}],"steps":[{"tool":"tension.verify","args":["2","2","0"]}]},{"channel":"cell","claims":[{"label":"tau","text":"\"tau\""}],"steps":[{"tool":"cert.cell","args":["2","2","0"]}]},{"channel":"route","claims":[{"label":"ok","text":"\"verdict\""}],"steps":[{"tool":"cert.route","args":["2","2","0"]}]}]}
[CLOSED] ACCEPT; certificate: {"protocol":"cube_v6-proof/1","statement":{"kind":"tau_zero","text":"cell_2:2:0","address":"2:2:0"},"checker":"cube_v6-verify 0.3.0 (engine cube_v6 0.3.0)","routes":[{"channel":"tension","claims":[{"label":"tau","text":"\"tau\""}],"steps":[{"tool":"tension.verify","args":["2","2","0"],"verdict":"CLOSED","output":"{\"product\": 4, \"verified\": true, \"max_tau\": 0, \…
  witness: every route replayed to its recorded answer and the routes agree on their shared claims
```

### 10.8 Bulk E8 projection

```text
$ cube_v6.exe e8.batch 1,2,250
[CLOSED] {"count": 3, "kinds": {"D8": 3, "spinor": 0, "zero": 0}, "is_valid_root_count": 3, "dot3_per_value": [8, 8, 4]}
  witness: 3 values: 3 roots (3 D8 + 0 spinor), 0 zero; every root has norm2 8 and dot3 = x^2 + y^2 + z^2
```

### 10.9 Vector pipeline

```text
$ cube_v6.exe vec.dot 1,2,3 4,5,6
[CLOSED] 32
  witness: 3 products P summed by S
```

### 10.10 Matrix product

```text
$ cube_v6.exe mat.mul 1,2;3,4 5,6;7,8
[CLOSED] A*B = 19,22;43,50
  witness: entry (i,j) = sum over k of cell(a[i][k], b[k][j]).P -- 2 x 2 result
```

### 10.11 Elliptic curve points

```text
$ cube_v6.exe ec.points 1 1 17
[CLOSED] 17 affine points: 0,1; 0,16; 4,1; 4,16; 6,6; 6,11; 9,5; 9,12; 10,5; 10,12; 11,0; 13,1; 13,16; 15,5; 15,12; 16,4; 16,13 (+O = 18 total)
  witness: exhaustive enumeration: x in 0..17, every y in 0..17 with y^2 = x^3 + 1*x + 1 mod 17
```

## 11. Data formats and conventions

- **Arguments are text.** Numbers are the accepted literals of section 2; comma lists are one parameter (`1,2,3`); `;` separates groups (`batch.run`) and plafal sections; JSON is one compact token.
- **Answers are text.** The first line is `[VERDICT] payload`; the payload is prose, a scalar, a JSON array or a JSON object. `witness:` lines follow, one per step.
- **JSON answers are compact** (`{"a":1,"b":[2,3]}`), doubles and integers as written -- an exact integer is never shown as a float.
- **Fractions** are `p/q` (reduced, q > 0); a finite decimal is printed as a decimal; the debt form `m e d` appears for a positive debt.
- **Addresses** are slots `a:b[:c]` of non-negative integers; a trailing zero keeps the address (`2:3` == `2:3:0`), and the dimension is the last non-zero slot.
- **Cells** are `(x, y, z)` -- a line is an address with exactly one non-zero coordinate.
- **E8 roots** are indexed `0..=239`.
- Text files are UTF-8; the executable reads UTF-8 stdin.

## 12. Errors and troubleshooting

| what you see | what it means | what to do |
|---|---|---|
| `[ERROR] unknown tool 'x'` | the name is not in the catalog | `tools.list`; dotted names only (a v5 underscore name resolves only when unique) |
| `[ERROR] expected arguments [a b], got N` | wrong arity | `tools.help <tool>` |
| `[ERROR] bad literal = '...'` | not an accepted literal | section 2 lists the forms |
| `[ERROR] ... outside the readable axis` | the coordinate is off the finite web | a coordinate of a stored cell is 0..9; SCALE reaches larger magnitudes |
| `[UNDEFINED] ...` | outside the tool's domain | nothing is guessed; try the certificate route or another address |
| `[UNVERIFIED] ... reason=...` | the route could not decide | read the reason token (section 5) |
| `[FRACTURED] ...` | routes disagree | the witness names the failing channel -- that is the finding |
| `-32602` over MCP | a missing or unknown argument name | send exactly the `inputSchema` names |
| `-32601` over MCP | unknown method | only `initialize`, `notifications/initialized`, `ping`, `tools/list`, `tools/call` |

The exit code separates a verdict from a refused call: `0` for every verdict, `1` for `[ERROR]`.

## 13. Performance characteristics

Measured on the development host (Windows x64, 2026-12-12); reproduce with the commands given:

- **CLI call** (spawn + one tool call): about 6 ms per call -- startup dominates, the work is microseconds.
- **In-process call** through the C ABI (`cube_v6_ffi` + ctypes in the Python facade): about 222 us per call, roughly 27x faster than a subprocess.
- **Catalog**: `tools.list` answers in well under a millisecond in-process; `e8.weyl_depth` (a graph walk from one root) about 306 us.
- **Memory**: no table is stored; a call allocates only its own working values. There is no 272 MB runtime table as in cube_v5.
- **Parallel sessions**: each process is independent and stateless; run as many as you have clients.

## 14. Limitations and honest limits

- Behavioral parity with cube_v5 is partial: 88 of 91 compared calls over 78 name-matched tools match exactly; 3 differ only in shape (float formatting, reset message, spectrum-check fields) and two further calls diverge by design (cube_v5 truncates 1/3 and double-wraps random_n). Of the 9 cube_v5 names without a v6 catalog match, 5 resolve as runtime aliases, `help` differs in shape, 3 accelerator/timing tools are deliberate non-goals, and `e8` is a hidden runtime alias of `e8.project` (v6 catalog: 149 vs 87). The exception matrix is a development document; it is not shipped with the executable.
- The readable axis is finite; larger magnitudes are reached by the SCALE rule, not by widening a table.
- Some statements are goals, not closed routes: `claims.list goal.fermat` returns status `[U]` with no closing route yet.
- Some tools answer with a JSON object on the first line instead of prose; the `witness:` lines explain it either way.
- `spatial.distance_xy` prints the X/Y distance as a host float when the root is not an integer; the squared distance is exact and the witness shows it.
- `e8` is a legacy runtime alias of `e8.project`; both names answer the same, but the catalog lists only `e8.project` (the bare name is hidden, kept for old scripts and v5 clients).
- The exit code separates a verdict from a refused call, not `CLOSED` from `FRACTURED`: a script that needs the verdict reads the first line.
- `vec.norm_x1000` is kept for v5 parity and marked deprecated; it still answers.
- The tool answers in addresses and invariants; it does not print the internal table dimensions. That is deliberate.
- The certificate checker runs on the same engine it checks: independence is at the route level, never at the implementation level (section 16).
- `~d` is the decimal debt, not a complex phase: the phase is the Z4 orientation of an address and lives on the `cubcomplex` surface.
- `doctor` route set: some v5 routes have no v6 read and answer `UNVERIFIED` instead of asserting a verdict.

## 15. Version identification

- Product: `cube_v6` 0.3.0 (engine `opterium_v3_core` 0.3.0).
- Checker identity recorded in certificates: `cube_v6-verify 0.3.0 (engine cube_v6 0.3.0)`.
- Certificate protocol version: `cube_v6-proof/1`.
- The running binary reports itself in the MCP `initialize` reply: `serverInfo {"name":"cube_v6","version":"0.3.0"}`.
- License: MIT.

## 16. Verification and witness-based workflows

### 16.1 Objective

A theorem here is not a string that looks true: it is an address relation established by several independent routes of the same engine, recorded so anyone can replay it.

### 16.2 The statement

A statement is an address relation with a verdict:

```json
{"kind": "tau_zero", "text": "cell 2:2:0 closes", "address": "2:2:0"}
```

`kind` is `tau_zero` (a cell address, anchored by `tension.verify`) or `closed` (a relation whose closure is established by the routes alone); the address is `a:b[:c]` of non-negative integers.

### 16.3 The certificate

A certificate is one compact JSON token:

```json
{"protocol": "cube_v6-proof/1",
 "statement": {...},
 "checker": "cube_v6-verify 0.3.0 (engine cube_v6 0.3.0)",
 "routes": [
   {"channel": "tension",
    "claims": [{"label": "tau", "text": "\"tau\""}],
    "steps": [{"tool": "tension.verify", "args": ["2", "2", "0"],
               "verdict": "CLOSED", "output": "...", "witness_hash": "fnv1a64:..."}]}]}
```

A **route** is one independent channel; a **step** is one replayed tool call with its recorded answer; a **claim** names a substring that the route's last answer must contain. Two routes claiming the same label must claim the same text -- that is the agreement the checker enforces.

### 16.4 Recording and checking

In the shipped executable the protocol is two tools, not a separate binary: `proof.record` (the plan is one compact JSON argument; a plan may omit the step answers) and `proof.check` (a recorded certificate; it may not). A file-based `verify record <plan.json> <cert.json>` / `verify check <cert.json>` exists only in the development build and is not shipped. Both answer `ACCEPT` (`[CLOSED]`) or `REJECT` (`[FRACTURED]`) with every remainder. The certificate round trip is an MCP workflow: the certificate text contains spaces, which the CLI line cannot carry.

### 16.5 What the checker verifies

1. The statement is an address relation: a known kind and an address of non-negative integer slots.
2. At least three routes, all on different channels.
3. Every step replays exactly: same verdict, same output, same witness hash; and twice, to require determinism.
4. Every step is `CLOSED`. `FRACTURED`, `UNDEFINED`, `UNVERIFIED` and `ERROR` are never collapsed into `CLOSED`.
5. Every claim appears in its route's final answer, and shared labels agree.
6. At least one claim label is shared by two routes (the routes agree on something).
7. For `tau_zero`, the checker's own anchor: it runs `tension.verify` on the address itself and requires `CLOSED` with `max_tau = 0`, independently of what the certificate recorded.

Anything else is a remainder: the checker prints the recorded and the live answer, and the certificate is REJECTED.

### 16.6 The independence boundary (stated, not hidden)

The checker is a separate module of the engine, but it runs on the **same engine** as the tools it checks. Independence here is at the **route level**: different tool families, different channels over the same object. It is **not** independence at the implementation level: a wrong engine would replay a wrong certificate consistently.

Therefore a certificate-backed proof means: *three or more independent channels of this engine agree, deterministically, and the route reproduces from the written commands.* It does not mean the engine is correct, and it never makes a theorem true by itself.

## 17. Glossary

- **address** -- a cell `(x, y, z)` of the integer web. A number is the address whose product is that number; `S`, `D`, `P` and the volume are derived from the cell.
- **mantissa / debt / x1000** -- a number is written `m*10^d`: `m` is the mantissa and `d` the debt, so `25e1 = 250`. `x1000` means the value scaled by 1000 (fixed-point thousandths).
- **phase / Z4 / orientation** -- an address carries a phase in `Z4 = {0,1,2,3}`, a quarter-turn orientation; `i` is the phase index, not a magnitude.
- **octant** -- the sign octant of an E8 root (the sign pattern of its coordinates), reported by `e8.address`.
- **mirror** -- the sign pattern that maps a cell's absolute coordinates to the actual roots (`mirror (-,-,+)` in `cubic`).
- **scale** -- the factor `k` at which a cell is read: sums multiply by `k` and products by `k^2`. A witness `address 1:1 at scale 23` means `S = 46` and `P = 529`.
- **readable axis** -- the finite coordinate range of the stored web, shared by every tool that reads a stored cell. Outside it an answer is `UNDEFINED`, never clamped.
- **canonical domain** -- every stored cell of the seed web, once per address; `doctor.all` verifies all of them.
- **canonical address** -- the gcd-reduced address: primitive cell, scale, swap and signs (`dna2 200 300` -> cell (2,3) scale 100 swap F signs (+,+)).
- **certificate** -- a record that re-derives an answer by independent routes and reports each residual; `CLOSED` when every residual is 0.
- **route** -- one derivation path (S/D, the product web, the volume faces); a claim's `routes` are the paths that can close it.
- **E8** -- the 240-root exceptional root system: the norm-8 vectors of 8D in the D8/spinor split. Root indices run 0..=239.
- **CUBE8** -- a 12-root subset of E8 shaped like a cube: 8 tunnels at dot -4, 8 faces at dot +4, 6 axial squares.
- **G2** -- the 12-root G2 system in 3D: 6 short roots (norm 2) and 6 long roots (norm 6), closed under its 144 reflections.
- **Weyl** -- the Weyl graph of E8: 240 roots, an edge when the dot is ±4, degree 112, diameter 2; the Weyl group order is 696729600.
- **KA** -- a 125-point marking whose own certificate compares a BFS with the Gram metric.
- **DoctorPair** -- the 14-channel comparison of two cells (`P`, `S`, `|D|` and the sign per plane, plus volume and shared coordinate); **DoctorSelect** is the nearest-lesson classifier over the 240 axis lessons.
- **PlafalGraph** -- a graph literal `v<name>:<value>`, `e<name>:<name>`, `o<ids>`; quote it in a shell -- `;` separates the sections.
- **Cube27** -- the 3x3x3 ternary cell; `cube27.descent` walks a ternary address to the diagonal by the highest-mismatch rule.
- **Lens** -- the circle inscribed in a d×d box: area `(1/4)*pi*d^2`, kept as an exact rational multiple of pi.
- **OPT-G** -- containment collapse: each step replaces the first mismatched trit by the rounded average, so a step is a power of 3, not a unit.
- **addr3** -- the ternary address stack: each level lists the positions of the non-zero trits of the level below (base 3, least significant first).
- **warp** -- a dot product read as cells: the sum of the pairwise products `P`, with no host hash shortcut.
- **B4** -- the bridge's four axioms; `bridge.run` reports A1..A4, the round trip and `LOSS = scale only` for `k = 10/N`.
- **derive.c** -- the light invariant `c/v0 = pi/tick`: from a tick, an even spinor depth and the Cube27 penetration.
- **symbolic** -- the rewrite rule database (`tau_valid`, `tau_degenerate`, `ternary_collapse_tail`) and the invariant list.
- **Cayley-Dickson** -- the doubling construction: 1 reals, 2 complex, 4 quaternions, 8 octonions, 16 sedenions; `cd.stage` reports which laws survive at each layer.
- **octonion / sedenion** -- the layers 8 and 16 of that construction.
