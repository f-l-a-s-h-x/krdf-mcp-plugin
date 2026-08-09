---
name: krdf-company-intelligence
description: >-
  KRDF MCP for Polish company data: prospecting segments, KRS/NIP lookup, financials,
  people, KRS events, PKD benchmarks, connections, counterparty risk. Use for ICP lists,
  demo samples (10-20 firms), enrichment, and due diligence. https://mcp.krdf.pl/mcp.
  OAuth + Premium for data calls. Claude Code: /krdf-mcp:krdf-company-intelligence. Read references/prospecting-playbook.md for segment paths.
---

# KRDF Company Intelligence (MCP)

Read-only hosted MCP at **`https://mcp.krdf.pl/mcp`**.

**Claude Code:** install plugin `krdf-mcp`, enable in `/plugin`, invoke skill as `/krdf-mcp:krdf-company-intelligence`.

## When to use

- **Prospecting / ICP lists** — count matching firms, sample 10–20, enrich with people or events
- **Single company** — profile, financials, people, events, industry benchmark
- **Event-based leads** — static search first, then `get_company_events` on shortlist
- **Due diligence** — counterparty risk, KRZ, connections (not the same as prospecting outreach)

Deep segment recipes: [references/prospecting-playbook.md](references/prospecting-playbook.md)

## Auth and quota

OAuth in the AI client. Premium required for `tools/call`. **50 requests/day UTC** shared across clients — plan batches (count + search + selective enrich).

Revoke: https://krdf.pl/account/integrations

## Company identifier

| Param | When |
| --- | --- |
| `registryIdentifier` | User gave KRS or NIP — prefer this |
| `companyId` | From `search_companies` results |

---

## Decision flow

```
User intent
  ├─ "ile firm" / segment size / ICP count → count_companies (then search if sample needed)
  ├─ lista / próbka / demo / prospecting / segment → PROSPECTING PATH (below)
  ├─ find / KRS / NIP / name → search_companies
  ├─ one company deep dive → FULL REPORT (below)
  ├─ financials only → get_financials
  ├─ zarząd / wspólnicy → get_company_people
  ├─ zmiany KRS / zdarzenia → get_company_events
  ├─ branża / benchmark PKD → get_company_industry
  ├─ powiązania / grupa kapitałowa → get_company_connections
  ├─ upadłość / KRZ → get_company_krz
  ├─ ryzyko kontrahenta → assess_counterparty_risk
  ├─ statystyki sektora → get_sector_statistics
  ├─ dashboard województwa → get_regional_dashboard
  └─ szybka tożsamość → get_company_overview
```

---

## Prospecting path (default for segment / demo / outreach prep)

Improve existing workflows — do not force a fixed email or slide format.

1. **Clarify ICP** in plain filters: branża (PKD), region, przychód/zysk, rok sprawozdania, status `active`
2. **`count_companies`** — same filters → headline number („438 firm spełnia kryteria”)
3. **`search_companies`** — identical filters, `sort` e.g. `totalIncome:desc` or `netProfit:desc`, `limit` 10–20 → sample table
4. **Enrich sample** (quota-aware):
   - Reprezentacja: `get_company_people` on top rows (5–10 max)
   - Event-led segment: `get_company_events` on shortlist — highlight `importance >= 70`, recent management/capital/PKD changes
   - Growth narrative: `get_financials` only when user needs YoY — gate on `hasMetrics` per year
5. **Present** filters + `meta.asOf` + statement year + table. Frame as **qualification list**, not confirmed leads

Vertical starting points (leasing, software house, agencja B2B, księgowość): see playbook.

### `search_companies` / `count_companies` filters (prospecting)

| Goal | Params |
| --- | --- |
| Produkcja, skala | `pkd: "C"`, `minTotalIncome`, `maxTotalIncome`, `minNetProfit: 1` |
| Region | `voivodeship`, `city` |
| Aktualne dane fin. | `financialStatementsOnly: true`, `financialStatementYear` |
| Leaderboard | `query: ""`, `sort: "netProfit:desc"`, filters above |
| Branża słowna | `query: "leasing"` + financial filters |
| Status | `status: "active"` |

Empty `query` with `sort` + filters is valid for ranked segments.

---

## Full company report (single KRS/NIP — not a prospecting list)

Parallel when user wants pełny profil one company:

1. `get_company`
2. `get_financials`
3. `get_company_people`
4. `get_company_industry`
5. `get_company_krz`
6. `get_company_connections` (`expandDepth: 0`)
7. `get_company_events` (`limit: 20`)

Optional: `assess_counterparty_risk` for B2B context.

Synthesis: identity → people → financials → industry → KRZ → events → connections.

Skip `get_company_overview` if already calling `get_company`.

---

## Agent rules

- Read **`data`**; cite **`meta.asOf`** and **financial statement year** in prospecting outputs
- **`null` stays null** — no invented benchmarks, zeros, or growth rates
- YoY / growth only when **`hasMetrics: true`** on comparable years in `get_financials`
- Prefer Polish narrative fields (`*Pl`, `executiveSummaryPl`, `executiveSummaryPl` in industry)
- **Events** = signals for manual qualification, not proof of purchase intent
- **Do not** claim KRDF knows what a company needs without contact
- Read-only — no writes
- Batch parallel calls when independent; respect daily quota

---

## Tool quick reference

| Tool | Prospecting use |
| --- | --- |
| `count_companies` | Headline segment size |
| `search_companies` | Sample list, leaderboards, filters |
| `get_company_people` | Reprezentacja on sample rows |
| `get_company_events` | Event-based qualification |
| `get_financials` | YoY / scale on shortlist |
| `get_company` | Enrich one prospect before building their demo segment |
| `get_company_connections` | Groups / related entities (księgowość) |
| `get_regional_dashboard` | Regional market context |
| `assess_counterparty_risk` | Due diligence (not outreach list) |
| `get_company_krz` | Risk exclusion if user asks |
| `demo_echo` | Health check only |

Full param list: [docs/tools.md](../../docs/tools.md)
