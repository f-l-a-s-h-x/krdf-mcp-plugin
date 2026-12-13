---
name: krdf-company-intelligence
description: >-
  Use KRDF MCP to look up Polish companies by KRS, NIP, REGON or name, build
  prospecting segments, review filings and financials, compare peers and public
  aid, trace company relationships, or assess counterparty risk. Full company
  data access requires KRDF Premium or an eligible Team seat.
---

# KRDF Company Intelligence

Use the read-only KRDF server at `https://mcp.krdf.pl/mcp`. If KRDF cannot be reached or needs authorization, direct the user to the client's MCP settings and the [setup guide](../../docs/installation.md).

## Select tools for the question

| Task | Tools |
| --- | --- |
| Identify a company | `search_companies` for names or REGON, or `get_company` for a known KRS or NIP. |
| Count or list companies matching buyer criteria | `count_companies`, then `search_companies`. See [the prospecting playbook](references/prospecting-playbook.md). |
| Review reported financial results | `get_financials` for multiyear statements and KPIs. |
| Model a scenario, review trade credit exposure or explore a valuation | `get_company_analysis` for the published analysis and `calculate_company_analysis` for assumptions supplied by the user. Both accept KRS or `companyId`. |
| Review KRS entries, representatives and addresses | `get_company_events`, `get_company_people` and `get_company_addresses`. Set `includeFormer` to true for ended people roles. |
| Compare peers, a ranking or the wider industry | `get_company_peers` for locally comparable firms, `get_company_ranking` for a PKD cohort in a specific year, or `get_company_industry` for aggregate benchmarks. |
| Trace shareholdings and other relationships | `get_company_group` for investments and formal group membership, `get_company_connections` to explore relationships, and `get_person_companies` to follow an encoded `personId`. |
| Review a counterparty | `assess_counterparty_risk` and `get_company_krz`. If provided, pass the planned contract value in PLN. |
| Compare recorded public aid | `get_company` for SUDOP and `get_financials` for financial scale in the same year. Compare like aid values and show coverage. |
| Describe a sector or region | `get_sector_statistics` or `get_regional_dashboard`. |

Use `registryIdentifier` for KRS or NIP on most company tools. Use the encoded `companyId` from `search_companies` when continuing from its results. [Full tool catalog](../../docs/tools.md).

## Prospecting workflow

1. Translate the target segment into filters such as PKD, status, voivodeship, revenue or profit in PLN, and the financial statement year. Identify which filters came from the user and state any assumptions.
2. Count the cohort with `count_companies`, then pass the same cohort filters to `search_companies`. For a representative shortlist, fetch a relevant sample of up to 10–20 companies. Use an empty query and sort by `totalIncome:desc` or `netProfit:desc` when the user asks for a leaderboard.
3. Enrich only the relevant rows. Use `get_company_people` for representatives, `get_company_events` for registry signals and `get_financials` to compare reported years when needed.
4. Return the matching count, filters, statement years, retrieval date and a qualification list. Describe registry events as signals for follow-up and label any hypotheses.

The search filter `financialStatementYear` matches the year of the latest indexed filing. For a ranking by financial statement year that includes companies with newer filings, use `get_company_ranking`.

## Single-company workflow

Start with `get_company` for identity and available registry facts. Add the tools needed to answer the question, such as `get_financials`, `get_company_people`, `get_company_events`, `get_company_industry`, `get_company_krz` or `get_company_connections` with `expandDepth: 0` for direct connections. Run independent calls in parallel when the client supports it and the available quota covers them.

## Report findings

- Read `data` and cite `meta.asOf` where present. Include report periods, KRS entry dates and source details when returned.
- Preserve missing values. Use comparable periods and available metrics for financial comparisons. Label reported figures, scenario assumptions and calculated estimates in the answer.
- State the VAT snapshot date. For a complete set of stored records, follow the returned offsets for VAT accounts, public aid and KRS events. Present aid totals and amounts with their form and basis, including nominal amounts and gross grant equivalents where available.
- Describe formal KRS membership, investments and shared-person relationships using the evidence returned. Confirm the source and coverage before using aggregated or consolidated financial figures.
- Premium includes 200 data requests per day. Team uses a shared daily pool. Check `meta.requestsRemainingToday` when planning larger batches and select only the tools needed for the question. [Plan limits](../../README.md#access-and-limits).
