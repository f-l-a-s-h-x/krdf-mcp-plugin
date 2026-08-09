# Tools — KRDF MCP

Hosted at `https://mcp.krdf.pl/mcp`. Read-only. **1 request = 1 quota unit** (Premium).

## Company identifier

Most tools accept either:

| Parameter | When |
| --- | --- |
| `registryIdentifier` | User gave **KRS** or **NIP** — prefer this |
| `companyId` | Encoded id from `search_companies` results |

KRS may be passed with or without leading zeros.

---

## Tool catalog

| Tool | Purpose |
| --- | --- |
| `search_companies` | Search and leaderboards by name, KRS, NIP, PKD, region, financial filters |
| `count_companies` | Count matches without returning rows |
| `get_company` | Full profile, available views, signals |
| `get_company_overview` | Identity subset only |
| `get_financials` | Multi-year statements, KPIs, `analyticalSummaryLast3YearsPl` |
| `get_company_people` | Shareholders, board, supervisory board |
| `get_company_events` | KRS timeline (newest first) |
| `get_company_industry` | PKD benchmarks section through class |
| `get_company_krz` | KRZ insolvency proceedings |
| `get_company_connections` | Person/entity graph (`expandDepth` 0 or 1) |
| `assess_counterparty_risk` | B2B risk with optional alternatives |
| `get_sector_statistics` | PKD sector aggregates for a year |
| `get_regional_dashboard` | Voivodeship ecosystem dashboard |
| `demo_echo` | Health check |

---

## Decision flow (for AI agents)

See **[skills/krdf-company-intelligence/SKILL.md](../skills/krdf-company-intelligence/SKILL.md)** and **[references/prospecting-playbook.md](../skills/krdf-company-intelligence/references/prospecting-playbook.md)** for prospecting paths.

Plugin layout (Cursor + Claude Code): **[PLUGIN-STRUCTURE.md](PLUGIN-STRUCTURE.md)**.

```
User intent
  ├─ find company / KRS / NIP → search_companies
  ├─ prospecting / ICP / demo sample / ile firm → count_companies, then search_companies
  ├─ enrich sample → get_company_people, get_company_events, get_financials
  ├─ full company report → get_company + get_financials + get_company_people + ...
  ├─ financials → get_financials
  ├─ board / shareholders → get_company_people
  ├─ KRS history → get_company_events
  ├─ industry benchmark → get_company_industry
  ├─ connections graph → get_company_connections
  ├─ insolvency → get_company_krz
  ├─ counterparty risk → assess_counterparty_risk
  ├─ sector stats → get_sector_statistics
  ├─ regional dashboard → get_regional_dashboard
  └─ quick identity → get_company_overview
```

---

## Full report recipe

For deep dive on one company (parallel calls):

1. `get_company`
2. `get_financials`
3. `get_company_people`
4. `get_company_industry`
5. `get_company_krz`
6. `get_company_connections` (`expandDepth: 0`)
7. `get_company_events` (`limit: 20`)
8. Optional: `assess_counterparty_risk` for B2B context

---

## Response rules

- Read **`data`** for answers; cite **`meta.asOf`** when freshness matters
- **`null` stays null** — do not invent missing benchmark values
- Gate YoY and derived metrics on **`hasMetrics: true`**
- Polish narrative fields (`*Pl`, `executiveSummaryPl`) are ready to quote

---

## Examples

**Search by KRS:**

```json
{ "query": "0000401308", "limit": 5 }
```

**Financials:**

```json
{ "registryIdentifier": "0000401308" }
```

**Counterparty risk:**

```json
{
  "registryIdentifier": "0000401308",
  "contractValuePln": 1000000,
  "alternativeRegistryIdentifiers": "0000123456,5250001234"
}
```

See [TEST-PROMPTS.md](TEST-PROMPTS.md) for reviewer scenarios.
