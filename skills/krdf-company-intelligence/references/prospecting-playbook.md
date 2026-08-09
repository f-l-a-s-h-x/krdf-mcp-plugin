# Prospecting playbook — KRDF MCP

Derived from KRDF whitebook *Prospecting własnym produktem*. These are **improvement paths**, not fixed templates. Adapt filters and sample size to the user's ICP.

Core loop:

**ICP → count (headline) → search (sample) → enrich (people/events/financials) → present as qualification list**

---

## Available filters today (`search_companies` / `count_companies`)

| Filter | Parameter | Example |
| --- | --- | --- |
| Branża PKD | `pkd` | `11.05.Z`, `C` (sekcja) |
| Województwo | `voivodeship` | `mazowieckie` |
| Miasto | `city` | `Warszawa` |
| Status | `status` | `active` |
| Tylko ze sprawozdaniami | `financialStatementsOnly` | `true` |
| Rok sprawozdania | `financialStatementYear` | `2024` |
| Min. rok sprawozdania | `minFinancialStatementYear` | `2023` |
| Przychód min/max PLN | `minTotalIncome`, `maxTotalIncome` | `10000000`, `100000000` |
| Zysk netto min/max PLN | `minNetProfit`, `maxNetProfit` | `1`, `500000` |
| Sort (leaderboard) | `sort` | `netProfit:desc`, `totalIncome:desc` |
| Tekst (nazwa/branża) | `query` | `leasing` |

YoY growth filters are **not** a dedicated search param — derive from `get_financials` when `hasMetrics` spans comparable years.

Event filters (zmiana zarządu, kapitał, PKD) are **not** search params — use `get_company_events` on sample companies or after a broad segment search.

---

## Path A — Segment list for outreach (most common)

**When:** user needs „ile firm spełnia kryteria” + próbka 10–20 do demo/maila.

1. `count_companies` — same filters as final segment → **headline number** for outreach
2. `search_companies` — same filters, `sort` by scale, `limit` 10–20 → **sample table**
3. For each row in sample (or top 5 only if quota tight): `get_company_people` → reprezentacja

**Present:** liczba z kroku 1, filtry w plain language, tabela z kroku 2 + rok sprawozdania + `meta.asOf`.

**Do not** claim purchase intent. Frame as „lista do kwalifikacji handlowej”.

---

## Path B — Enrich one prospect company (KRDF customer candidate)

**When:** user picked one firm (leasing, software house, agencja) and needs demo segment **for them**.

1. `get_company` — PKD, region, skala, `availableViews`
2. `get_financials` — ostatnie lata, `analyticalSummaryLast3YearsPl`
3. `get_company_people` — kto reprezentuje
4. `get_company_industry` — kontekst branży odbiorcy (optional, 1 credit)
5. Build ICP filters matching whitebook logic for that vertical (see recipes below)
6. Run Path A with those filters

---

## Path C — Event-based prospecting (agencja B2B, księgowość)

**When:** user wants firms with **recent change**, not only static filters.

1. Start with Path A static segment (smaller region/branża) OR `search_companies` with `query` + financial filters, `limit` 30–50
2. `get_company_events` on shortlisted companies (`limit` 20)
3. Surface events with `importance >= 70` or categories: `management_join`, `management_leave`, `share_capital_change`, address/name/PKD changes
4. Keep only companies with relevant recent signal for the user's window (e.g. last 6–12 months — check event dates)

**Do not** treat an event as proof of buying intent — „sygnał do ręcznej kwalifikacji”.

---

## Path D — Counterparty / due diligence

**When:** B2B cooperation, supplier check, not prospecting list.

→ `assess_counterparty_risk` (+ optional `get_company_krz`, `get_company_connections`)

Separate from prospecting — do not mix with outreach sample unless user asks.

---

## Vertical recipes (starting filters — adjust with user)

### Leasing — demo segment for a leasing firm

Target **their** end customers (producenci, transport), not other leasing companies.

```
status: active
pkd: C                    # sekcja produkcyjna — refine to division/group if user specifies
voivodeship: mazowieckie  # add second search for podlaskie if needed (2 calls)
financialStatementsOnly: true
financialStatementYear: <latest complete year>
minTotalIncome: 10000000
maxTotalIncome: 100000000
minNetProfit: 1
sort: totalIncome:desc
limit: 20
query: ""                 # empty query + sort = leaderboard
```

Headline: `count_companies` with identical filters.

### Leasing — find leasing firms as KRDF customers

```
query: leasing
status: active
financialStatementsOnly: true
minTotalIncome: 5000000
sort: totalIncome:desc
limit: 20
```

Then Path B on 1–2 picks to build demo segment for outreach.

### Software house (ERP/MES for production)

```
status: active
pkd: C
minTotalIncome: 20000000
maxTotalIncome: 200000000
minNetProfit: 1
financialStatementsOnly: true
financialStatementYear: <year>
voivodeship: mazowieckie | śląskie | wielkopolskie  # one call per region or pick one
sort: totalIncome:desc
limit: 20
```

Sample columns: firma, miasto, PKD, przychód, wynik netto, rok danych → then `get_company_people` for reprezentacja.

### Agencja B2B — segment statyczny

```
status: active
city: Warszawa          # or voivodeship
minTotalIncome: 5000000
maxTotalIncome: 50000000
minNetProfit: 500000
financialStatementsOnly: true
financialStatementYear: <year>
pkd: <user branże>
limit: 20
```

Optional Path C for „firmy po zmianie w KRS”.

### Księgowość / doradztwo podatkowe

Static base:

```
status: active
minTotalIncome: 5000000
maxTotalIncome: 50000000
financialStatementsOnly: true
sort: totalIncome:desc
limit: 30
```

Enrich shortlisted with:

- `get_financials` — wzrost przychodów YoY only when `hasMetrics` on ≥2 comparable years (gate on `HasData`, not flags)
- `get_company_events` — zmiana zarządu/wspólników
- `get_company_connections` (`expandDepth: 0`) — kilka powiązanych podmiotów

---

## Quota-conscious execution

Premium: **50 calls/day UTC** shared across clients.

| Task | Typical calls |
| --- | --- |
| Headline + sample 20 | 2 (`count` + `search`) |
| + people on 5 sample rows | +5 |
| Full enrich one prospect | 4–8 |
| Event scan 10 companies | +10 |

Prefer `count_companies` before large `limit`. For people enrichment, top 5–10 rows usually enough for demo.

---

## Output quality (whitebook rules)

- Every number in outreach must trace to the **exact filter set** and **`meta.asOf`**
- Always show **financial statement year** used (`financialStatementYear` param)
- Label registry data vs financial statement data vs contact enrichment
- Missing fields → `null`, never substitute zero
- Results = **qualification list**, not confirmed leads
- Events = **signals to verify**, not automatic sales arguments
- Never imply KRDF knows a company's needs without contact

---

## Regional context (optional)

When user asks about ecosystem / market size in a voivodeship:

→ `get_regional_dashboard` with `region`, `year`, optional `pkdSection`

Use for narrative around a segment, not as replacement for company list.
