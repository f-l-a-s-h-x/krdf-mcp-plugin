# KRDF MCP tool catalog

The hosted endpoint is `https://mcp.krdf.pl/mcp`. The catalog below applies to Premium and eligible Team seats. Each data tool call uses one request from the daily pool. [Setup](installation.md) · [Plan limits](../README.md#access-and-limits).

## Company identifiers

Use `registryIdentifier` for a known KRS or NIP on most company tools. Use `companyId` for the encoded identifier returned by `search_companies`. The company analysis tools accept a KRS or `companyId`. For a REGON or company name, start with `search_companies`.

## Discovery and benchmarking

| Tool | Purpose and key arguments |
| --- | --- |
| `search_companies` | Find companies by name, KRS, NIP or REGON. Filter by PKD, status, location, financial statement year, revenue and net profit. Use `limit` and `offset` to page results. |
| `count_companies` | Count matches using the same cohort filters as search. |
| `get_company_peers` | Find companies with similar revenue in the same city and PKD, with optional `revenueBandPercent` and `limit`. |
| `get_company_ranking` | Find a company's rank and percentile in its PKD cohort for a statement `year`. Set `scope` to `city`, `voivodeship` or `country`. |
| `get_company_industry` | Compare financial metrics against PKD benchmarks at section, division, group and class levels when available. |
| `get_sector_statistics` | Retrieve aggregate financial statistics for a PKD sector or code and a statement year. |
| `get_regional_dashboard` | Retrieve economic indicators for a voivodeship and year, with an optional PKD section filter and map data. |

For a ranked search, use an empty `query` and a sort such as `totalIncome:desc` or `netProfit:desc`. `financialStatementYear` in search and count matches the year of the company's **latest indexed** statement. Use `get_company_ranking` with `year` for a cohort that includes companies with a statement in the specified year, including companies that have filed newer statements.

## Company records, finance and risk

| Tool | Purpose and key arguments |
| --- | --- |
| `get_company` | Retrieve registry identity, primary PKD, profile details and stored VAT and SUDOP public aid data where available. |
| `get_financials` | Retrieve available multiyear statements and financial KPIs, with Polish analytical summaries when available. |
| `get_company_analysis` | Retrieve reported periods, default financial scenarios, 30-day trade credit estimates, PKD comparisons and illustrative EV/EBITDA valuations. |
| `calculate_company_analysis` | Calculate a financial scenario, an illustrative EV/EBITDA valuation or trade credit exposure with the assumptions supplied in `request`. |
| `get_company_people` | Retrieve KRS board members, shareholders, commercial proxies and supervisory board members. Set `includeFormer` to include ended roles. |
| `get_company_events` | Retrieve the paginated KRS event timeline, starting with the newest entries. |
| `get_company_addresses` | Retrieve the current registered office, registered branches and available address history. |
| `get_company_connections` | Explore direct relationships with `expandDepth: 0` or include companies linked through key people with `expandDepth: 1`. |
| `get_company_group` | Look up KRS-evidenced investments and formal group membership where documented, alongside companies linked by people. |
| `get_person_companies` | Look up companies linked to a `personId` returned by `get_company_people` or `get_company_connections`. |
| `get_company_krz` | Retrieve recorded proceedings from Poland's National Register of Debtors (KRZ). |
| `assess_counterparty_risk` | Review risk factors for B2B cooperation, optionally with `contractValuePln` and comma-separated `alternativeRegistryIdentifiers`. |
| `demo_echo` | Check connectivity by echoing a supplied message. Available after authorization, including with a free account. |

## Read the result

- Use the `data` payload. Give `meta.asOf` where present and state the actual reporting year or registry entry date.
- Compare financial figures from comparable reporting periods. Preserve missing values and state the assumptions used for scenario, valuation and credit calculations. Use `hasMetrics` and the available field values when making comparisons.
- Preserve the stored VAT snapshot date and follow `vatRegister.nextAccountsOffset` and `publicAid.nextOffset` when you need all stored records. Use `nextOffset` for the KRS timeline.
- Describe formal group evidence, shareholdings and person-linked companies on their own terms. Identify the coverage of any aggregated figures and use consolidated figures only when sourced from a consolidated report.
- For a broad company report, start with `get_company`, then use `get_financials`, `get_company_people`, `get_company_events` and any other tools the question requires. For prospecting, count the cohort first and enrich a shortlist. [Agent skill](../skills/krdf-company-intelligence/SKILL.md) · [Prospecting playbook](../skills/krdf-company-intelligence/references/prospecting-playbook.md).

## Example arguments

Company profile using `get_company`.

```json
{ "registryIdentifier": "0000401308" }
```

Counterparty review using `assess_counterparty_risk`.

```json
{ "registryIdentifier": "0000401308", "contractValuePln": 1000000 }
```

Manufacturing companies using `search_companies`.

```json
{
  "query": "",
  "status": "active",
  "pkd": "C",
  "voivodeship": "MAZOWIECKIE",
  "financialStatementsOnly": true,
  "minTotalIncome": 10000000,
  "maxTotalIncome": 100000000,
  "minNetProfit": 1,
  "sort": "totalIncome:desc",
  "limit": 10
}
```

[Example prompts for client testing](TEST-PROMPTS.md).
