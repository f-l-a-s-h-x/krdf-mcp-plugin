# Prospecting with KRDF MCP

Use these recipes to turn a target customer profile into a company count and a shortlist for qualification. Adapt the filters and sample size to the user's needs.

## Search and count filters

| Filter | Parameter | Example |
| --- | --- | --- |
| PKD activity | `pkd` | `11.05.Z` or section `C` |
| Voivodeship or city | `voivodeship`, `city` | `MAZOWIECKIE`, `Warszawa` |
| Company status | `status` | `active` |
| Financial statement availability | `financialStatementsOnly` | `true` |
| Year of latest indexed statement | `financialStatementYear` | `2024` |
| Earliest allowed latest statement year | `minFinancialStatementYear` | `2023` |
| Revenue range in PLN | `minTotalIncome`, `maxTotalIncome` | `10000000`, `100000000` |
| Net profit range in PLN | `minNetProfit`, `maxNetProfit` | `1`, `500000` |
| Company name or registry identifier | `query` | Name, KRS, NIP or REGON |
| Result ordering | `sort` | `netProfit:desc`, `totalIncome:desc` |

For a ranked segment, use an empty `query` with the cohort filters and a `sort`. A filter on the latest statement year can exclude firms with more recent statements. If the task is to rank a company against all available reports from one year, use `get_company_ranking` with that year.

## Build and enrich a shortlist

1. Use `count_companies` to size the target cohort.
2. Use `search_companies` with the same filters and a relevant sort to get a sample. Choose a sample size and follow `offset` when you need more rows.
3. Use `get_company_people` for the companies whose registered representatives matter. Use `get_financials` to compare revenue or profit over available comparable reporting periods.
4. For an event-led shortlist, narrow the cohort by static filters first, then use `get_company_events` for shortlisted companies. Use the event dates and the requested time window. Follow `nextOffset` when the first page leaves coverage incomplete.
5. Present the total, filters, retrieval date, statement years and rows. Treat the list as input for qualification. Describe shared-person links and other registry events as observations that may warrant follow-up.

For a demo built around one prospect, start with `get_company`, then use `get_company_people`, `get_financials` and `get_company_industry` as relevant. Use the resulting business context to tune the prospect's target segment. For a supplier review, use `assess_counterparty_risk`, `get_company_krz` and `get_company_connections` as relevant to the specific question.

## Starting filters by use case

| Use case | Suggested starting point |
| --- | --- |
| A leasing provider’s target customers | Active manufacturing firms in Mazowieckie with PLN 10–100 million in revenue, positive net profit and a recent statement. Use `pkd: "C"` or a narrower code. |
| ERP or manufacturing software buyers | Active manufacturers with PLN 20–200 million in revenue and positive net profit. Run a separate cohort for each target voivodeship if regional counts are needed. |
| Business services in Warsaw | Active Warsaw companies with PLN 5–50 million in revenue, at least PLN 500,000 in net profit and a recent statement. Apply the customer's target PKD codes. |
| Accounting or tax advisory | Active companies with PLN 5–50 million in revenue. Look for reported growth or relevant management changes on the shortlist if the user requests those signals. |
| Regional market context | Use `get_regional_dashboard` with the voivodeship, year and optional PKD section. Pair it with a segment search when the user also needs company names. |

Each data tool call uses one request. A count and a sample generally use two requests, and an individual enrichment step uses one more request per company. [KRDF plan limits](../../../README.md#access-and-limits).

Keep missing fields visible and use the financial year attached to each row. Include the relevant evidence and dates for registry events. State assumptions when relating a company characteristic to potential demand.
