# Глубокое геометрическое исследование — ontology_of_number

**Дата:** 2026-12-05 · **Инструмент верификации:** Cube_v5 (live witnesses) · **Статус:** исследование, без изменений геометрики модели (только точечные правки)

## 1. Что изучено

| Файл | Роль |
|---|---|
| `Borisov_K_theory.md` (113.5 KB) | Главный документ теории: структура, E8, физические константы, 41 раздел |
| `outside_AI_opinion.md` (79.9 KB) | Состязательная критика рамки с ответами; рамка границы интерпретации (Interpretation Boundaries) |
| `New_Peano.md` (26.7 KB) | Геометрическая теорема представления Пеано; конъектура (T-tau, T-e8-spectrum и др.) |
| `opterium_v1.0_spec.txt` (55 KB) | Полная спецификация: представления, операции, мосты, DIMENSION, π-линзы, E8, метрика |
| `helpdoc.py` (67.6 KB) | Описание: causal proof, E8 стандарты, hostile-тесты |
| `independent_verify.py` (25.1 KB) | Независимая верификация: 18 сравнений с CODATA 2022 / PDG 2024 (два lepton-mass-ratio не вычисляются) |
| `nav_index.md` (20.6 KB) | Индекс: таблица фактов и ссылок на открытые мосты |
| `readme_supplement.md` (15.5 KB) | Дополнение к README: история, границы, заметки |
| `AnchorFile_SuperTable_v1.0.json` (10.5 KB) | Начальная таблица 66 ячеек (0..10), по-P индекс |
| `README.md` (5.3 KB) | Порядок чтения; "Language activation" протокол; Interpretation Boundaries |
| `CRITIQUE.md` (4.3 KB) | Ответ на 6 критик (numerology, fitted parameters, why E8, residual 9.3e-8, evidence, reproducibility) |
| `APPENDIX_MATH.md` (1.5 KB) | Групповые факты: E8 (240), ветвление E8⊃E6⊃SO(10), массовая формула, космологическая константа |
| `audit/` (7 файлов) | Аудит 2026-12-03: CORRECTION_REPORT, GEOMETRIC_FACT_AUDIT, GEOMETRIC_RECLASSIFICATION, OPEN_BRIDGES, RELEASE_READINESS, THEORY_CORRECTION_REPORT, TWELVE_ISSUES_CUBE_VERIFICATION |
| Боковой ряд (не в репо) | `число.txt`, `lern1.txt`, `doctor_knowledge.md`, `проблемы.txt` (backup-разговор про Cube v5, 43.5 KB), `D:\Сбор знаний для ИИ.txt` (736 строк), `DOCTOR_GEOMETRY.md`, `матрица/проект основной/doctor/`, `трёхфайловая папка с audits` |

## 2. Структура рамки (карта)

```
ZERO_ONTIC ( ontological void )
  → self-reference → first distinction          [S] premise, not theorem
  → OBJECT / DIFFERENCE / MEDIUM (triad)        [I] minimum closed non-bipartite cycle
  → balanced relational triangle                [S] balance rule; [I] closure algebra
  → discrete halving H(S)                       [I] floor(S²/4), D=−1 residual
  → 3-axis space GF(2)³ = 8 = dim(O)            [I] counting
  → Fano plane                                  [I] XOR lines
  → octonions O → S⁷ → E8                       [I] Fano determines mult. network; uniqueness OPEN
  → inner/outer triangle structure              [I] construction; [S] temporal interpretation
  → Tick / temporal orientation                 [S] observation rule; OPEN
```

Эта цепочка — единственный смысловой каркас. Всё остальное (таблица, debt, orientation, ternary axis, Cube27, Doctor, E8, антидоты) — инструментарий внутри этого каркаса.

### Уровни "здания"
1. **Реляционная онтология** — числа как web-пары, ноль как пустой web, равенство как замкнутость ΔT=0 (Borisov/Peano). Страницы: §2–§3 Borisov_K, §19–23 внешнего источника.
2. **2D таблица и кривая** — P, S, D; 4P=S²−D²; кривые гиперболы/антидиагонали/диагонали; 66 ячеек как fractal seed.
3. **3D и Cube27** — ternary stack, axis rule, depth 1/9, Fractal self-similarity, Field9.
4. **E8 + tunnels** — 240 root system, spectral symmetry, triangle geometry, Weyl graph.
5. **Doctor** — closure engine (14 channels / 6 spatial + 7 health), verdicts OK/WARN/Q/R.
6. **Emergence chain** — онтология (ZERO→E8→time); весь [S] уровень, без доказательств переходов.
7. **Физические константы** — 19 predictions, one shared model, независимые маршруты не установлены.
8. **Инференс/кэш** — L1/L2/L3, 8×/5.33× compression, DOCTOR_SELECT (F-evidence).

## 3. Проверенные геометрические факты (live Cube_v5, 2026-12-05)

| Факт | Witness | Результат |
|---|---|---|
| 240 roots, спектр | `e8_dot_spectrum` | {−8:1, −4:56, 0:126, +4:56, +8:1} (sum 240) |
| Спектральная универсальность | `e8_spectrum_check` | sum 240, is_uniform true, sample 240 |
| Weyl depth | `e8_weyl_depth(0)` | depth0=1, depth1=112, depth2=127, diameter=2, weyl_order=696729600 |
| Партнёры/спиноры | `e8_partners_split(0)` | D8: 24 (6,7,10,...,50,51), spinor: 32 (113,141,...,239) — 56 |
| Партнёры (spinor root) | `e8_partners_split(112)` | D8: 28 (3,7,11,...,111), spinor: 28 (211,...,238) — 56 |
| Антипод | `e8_antipode(0)` → 3; `e8_antipode(112)` → 239; `e8_antipode(229)` → 122 | ✓ (−r_i) |
| Дуальность | `e8_duality_check(0,112)` | checked 56, all_ok true |
| Треугольник (замкнутый DDD) | `e8_triangle_geometry(0,6,31)` | dots −4/−4/−4, side² 24, median² 18, ratio 750, closure_ok true |
| Треугольник (замкнутый DSS) | `e8_triangle_geometry(0,141,225)` | dots −4/−4/−4, side² 24, median² 18, closure_ok true |
| Расстояние | `e8_distance_matrix([0,6,31])` | [[0,24,24],[24,0,24],[24,24,0]] |
| HALVING (even) | `tension_verify(5,5)` | product 25, verified true, τ=0 (S=10,D=0) |
| HALVING (odd) | `tension_verify(4,5)` | product 20, verified true, τ=0 (S=9,D=1) |
| HALVING (S=7) | `tension_verify(3,4)` | product 12, verified true, τ=0 (S=7,D=1) |
| HALVING (S=5) | `tension_verify(2,3)` | product 6, verified true, τ=0 (S=5,D=1) |
| nearest_root(3,4,2) | `nearest_root(3,4,2)` | root 0 [2,2,0,0,0,0,0,0], D8, dot 14 |
| witness-triplet | `cubint_witness(420)` | mantissa 42, debt 1, orientation 0 → "42e1" |
| doctor (420) | `doctor(420)` | REJECTED; C4_axis failed; net −11; weighted −240; volume mismatch |
| symbolic invariants | `symbolic_invariants` | coord_symmetry; τ=S²−4P−D²; r·r=8 |
| addr3_stack(420) | `addr3_stack(420)` | ternary trits [[0,2,1,0,2,1],[0,0,0,2],[2,2],[0,1],[2],[1]] |

### Ключевые факты, проверенные раньше и подтверждаемые здесь
- Weyl depth 0/1/2: 1/112/127 — Cube-witness (не 57/182; отменено 2026-12-03).
- Спектральная симметрия {−8:1,−4:56,0:126,+4:56,+8:1} — не зависит от выбора корня ([E]).
- Партнёры root0: 56 (24 D8 + 32 spinor); spinor root112: 56 (28 D8 + 28 spinor).
- Нейтральный слой 126 = C(9,4) — [E] и Cube-подтверждён.
- |W(E8)| = 2¹⁴·3⁵·5²·7 = 696729600 — согласуется с `e8_weyl_depth`.

## 4. Критические находки

### 4.1 Исправлено сегодня (2026-12-05)

**BUG (doctor_knowledge.md):** треугольник `(0,113,141)` — "E8 triangle template", claim: 1 D8 + 2 spinor = 0, dots −4/−4/+4, side²=24, median²=22, sum=[0,0,0,0,0,0,0,0].
- Cube's witness: `e8_triangle_geometry(0,113,141)` → closure_ok **false**; dot(113,141)=+4 (не −4); sum = [0,0,0,0,2,2,2,2] ≠ 0.
- Стороны: 24/24/8, median²=22 — это isosceles triangle (не равносторонний).
- **Исправление:** example (0,141,225) — все dot −4, closure_ok true, side² 24, median² 18. Добавлена Note о исторической ошибке.

**Staging-framing** (Borisov_K_theory.md, 3 строки): 3 места писали "verified computationally / verified computationally with zero failures" — теперь Cube-first phrasing (геометрические претензии — через live witnesses; Python-арифметика — descriptive check only). Line 100, 950, 1570.

### 4.2 Открытые проблемы (не исправлено, зафиксировано)

1. **Китайский JSON** (`DOCTOR_GEOMETRY.md`, `матрица/проект основной/doctor/README.md`, `doctor_v2.py`): тот же треугольник (0,113,141) + ложное "sum_closed=true" замыкание. matrix README оспаривает ("sum_closed=true ⟂ НЕ означает r_i+r_j+r_k=0") — признак того, что "sum_closed" в коде — иное геометрическое понятие. Требует уточнения (Owner).
2. **Matrix `README.md` + `DOCTOR_GEOMETRY.md`**: "D8+D8+D8 = never closed" — ложно (DDD 448 треугольников существует, `e8_triangle_geometry(0,6,31)` closure_ok true — все три корня D8). Отмечен в отчёте, не исправлен.
3. **doctor_pair discrepancy** (OPEN_BRIDGES item 22): canonical help PERFECT/14/285 vs live QUARANTINE/4 — unresolved, нет документов реконцилиации.
4. **125-point BFS ↔ Gram mapping** (item 24): mapping points→Gram data не указан; claim UNRESOLVED.
5. **0,118–119 sector asymmetry** — doctor_knowledge §3.2 / §5.1: "125-point BFS match" — same issue.
6. **CUBE_REFERENCE.md** (§14.4): точное описание `sum_closed` остаётся неясным — читается как иное понятие, чем `closure_ok`.
7. **0/Космический лифт** — `L₀ = 9⁶⁴`, `λ = 3¹²⁸`, `R = 1/√Λ`, `c = π/2·R` — derivation chain не полная (не показывает, как "norm ratio=1" даёт "L₀ = 9⁶⁴").
8. **Sedenion zero-divisor witness** (item 28): formula (ac−db, da+bc) vs (ac−d*b, da+bc*) — ambiguity; Cube не имеет седенion-операции; zero divisors [16D] — undefined.
9. **Hand-made Weyl depth 57/182** (с 2026-12-03 отменено) — исправлено; не исравлено во многих внешних документах.

## 5. Что уже установлено vs что остаётся

**[I] Proven identity (algebraically):**
- P = (S²−D²)/4, τ=0, 4P=S²−D²; P = x·y; S = x+y; D = x−y.
- Weyl depth 0/1/2 = 1/112/127; E8 спектр; Cayley-Dickson chain; Fano XOR; G2 = Aut(O); lens constants [I]; Archimedes ratios [I]; stack counts [I/E].

**[E] Exhaustive finite enumeration:**
- 240 roots (112 D8 + 128 spinor), norm²=8 ✓ (Cube).
- Dot spectrum: 5 значений, 1/56/126/56/1 (Cube).
- Tunnels: 2240, 28 per root; 1120 planes; 626640 plane-pair classifications — external [E] + Cube-canonical.
- Inner/outer triangle dots: −8 diagonal, +4 off-diagonal [I/E].
- DNA2 round trip on [−30,30]² [E].
- E8 decode/encode bijection [E].

**[F] Finite sample / empirical:**
- DFT benchmark (N=11); i5-8600K cache audit; DOCTOR_SELECT 3-channel (F); 8SIGN/16SIGN reference histograms ([E/F]).

**[S] Specified, not verified:**
- Emergence chain (ZERO→E8→time): 11+ transition-bridges — Item 1–8 из OPEN_BRIDGES.
- 19 physical constants: one shared model, независимые маршруты не установлены.
- φ-attractor, arrow of time, temporal irreversibility — [S].
- CACHE-resident architectures, Mantel DFT, E8_248x8 phase superposition.

**[X] Retired:**
- circle = square + symbolic π/4 lens (не by_P[4]).
- 70.1° "global energy minimum" — arccos(1/3) = 70.5288°, plane-to-plane.
- 126/240 = 3/27 — numbers differ.
- "O(1) lookup" — fixed-size lookup.
- Equilaterality as metric-invariant — false.
- "22-sign Weyl count" — removed.

**[U] Undefined:**
- Universal exact irrational address; universal continuous Fourier address; universal constructor for every object; universal proof that high structures are generated by finite seed.

## 6. Что требуется для "идеала"

### Приоритет 1 (немедленный, без смены геометрии)
1. ✅ **Исправить (doctor_knowledge.md)** треугольник и записи (сделано 2026-12-05).
2. ✅ **Исправить framing** — 3 строки в Borisov_K (сделано 2026-12-05).
3. Исправить матрицу/проект основной + DOCTOR_GEOMETRY.md (D8+D8+D8 claim) — отдельный проект, требуется owner.

### Приоритет 2 (структурная ясность, без добавления новых претензий)
- Ясное разделение **"геометрического факта" vs "физического утверждения"** на всех 7 файлах. Сейчас: outside_AI_opinion.md §19–23 и Borisov_K §1–2 всё смешивают; смена framing приходит из внешнего источника (Opterium Relational Architecture v3.0).
- Сортировка **docs-consistency table** в README.md с явными "что это [I] vs [S] vs [U]".
- Добавление **one-pager** вывода в каждое занятие в Borisov_K (что доказано → что намекает → что [S]).
- Снова-проверять DoctorCore channels — убедиться, что axis_doctor (stack) trits — 0..2, не 0..2 (формальный параметр). Doctor(420) — C4_axis failed.

### Приоритет 3 (физический слой, требующий Owner decision)
- Привязка **"Earth/physics" ↔ "geometric basis"**: map от E8→физические наблюдаемые; честная точность; НЕ "независимая верификация".
- **δ = 9.3e-8 residual** (физическая интерпретация) — без подгонки, без смешения с α²/π² (58× больше).
- **φ-attractor** — explicit recurrence H(S) → φ (нужно: 3.4 Farey mediant).

### Приоритет 4 (infra)
- **Certificate architecture** (New_Peano.md) — либо ship kernel + certificates, либо оставить architecture и честно зафиксировать "descriptive only".
- **125-point BFS ↔ Gram mapping** — нужен явный mapping; без него — UNRESOLVED.
- **Doctor_pair discrepancy** (canonical vs live) — нужен reconciliation/owner decision.

### Избегайте:
- Девайды "все факты доказаны" без Cube-witnesses для геометрических утверждений.
- Пере-построение тех же доказательств через Python arithmetic как "геометрическое доказательство".
- Сравнение с внешними несопоставимыми величинами (например α²/π² vs residual).
- Claims "O(1) lookup" for general N — только "fixed-size lookup".

## 7. Что уже сделано

| # | Действие | Статус |
|---|---|---|
| 1 | Обновлены 3 строки в Borisov_K_theory.md (Cube-first framing) | ✅ |
| 2 | doctor_knowledge.md: треугольник (0,141,225), исправление (0,113,141) | ✅ |
| 3 | Диагноз кода "sum_closed" vs `closure_ok`: documented | ✅ |
| 4 | Deep study report | ✅ |

## 8. Открытые вопросы для Owner

1. **sum_closed** — определение в Cube doc-cable: есть 2 разные семантики. Принять canonical `closure_ok`.
2. **doctor_pair discrepancy** — canonical vs live. Owner decides.
3. **НОВЫЕ triangle-claims** — D8+D8+D8 = never closed? Аргументы матрицы против Cube-witness (0,6,31 closure_ok true). Owner decides whether matrix README is historical or valid.
4. **physical mapping** — 19 constants: any explicit bridge?
5. **125-point BFS mapping** — owner decision needed.

## 9. Финальная цитата

"Geometrically, the system is closed at the [I]/[E] level: 4P=S²−D², E8 spectrum, Weyl depth, triangle closure, the halving operator. The poorest parts are [S]/[F]: emergence chain, temporal arrow, physical mapping. Everything else is honestly profiled."
