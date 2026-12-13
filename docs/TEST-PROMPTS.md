# KRDF MCP test prompts

Connect to `https://mcp.krdf.pl/mcp` and enable KRDF in your conversation. Use an account with Premium or an eligible Team seat for the data scenarios. The example identifiers are public registry identifiers. Actual results vary with data availability and reporting dates. [Connection setup](installation.md).

| Scenario | Prompt | What to check |
| --- | --- | --- |
| Authorization | Use the KRDF demo echo tool to echo the message `krdf-connection-test`. | `demo_echo` returns the message. An authorized free account can run this check. |
| Financial history | Use KRDF to compare revenue and net profit for KRS 0000401308 over the latest three available reporting periods. Show the years and flag gaps. | `get_financials` returns the available periods and values. The response preserves missing figures. |
| Representation | Who are the registered board members and shareholders for KRS 0000401308? Show current roles and mention former roles when they are available. | `get_company_people` with `includeFormer: true` preserves the distinction between current and former roles. |
| Supplier review | Use KRDF to assess KRS 0000401308 for a PLN 1 million contract. Summarize the supporting factors and what needs verification. | `assess_counterparty_risk` receives `contractValuePln: 1000000`. The response reports supported risk factors and gaps. |
| Group structure | Use KRDF to look for formal group membership, investments and other related entities for KRS 0000401308. Show the evidence for each relationship. | `get_company_group` reports available KRS evidence and distinguishes formal membership, investments and person-linked companies. |
| Prospecting | Count active manufacturers in Mazowieckie with PLN 10–100 million in revenue and positive net profit in their latest indexed statements. Show the ten highest-revenue matches with statement years. | `count_companies` and `search_companies` use the same cohort filters. The sample is ordered by revenue. |
| Financial scenario | For KRS 0000401308, use KRDF to estimate a financial scenario with 10% revenue growth and a 5% target margin. Show the reporting period used and label the estimate. | `calculate_company_analysis` receives the scenario assumptions and returns a calculated estimate or a reason it is unavailable. |
| Peer ranking | Rank the company with KRS 0000401308 by revenue within its national PKD cohort for its latest available statement year. | `get_company_ranking` receives `scope: "country"` and the response gives the ranking year and cohort. |

## Company lookup

> Use KRDF to find the company with KRS number 0000401308. Show the registered name, KRS, NIP and main PKD code.

Expect `search_companies` or `get_company` to identify the matching company. The response should reflect the registry data returned.

## Free account access

With an authorized free account, run the echo prompt and then the company lookup prompt. Echo should succeed. A standard company data call should return `subscription_required`. [Manage connections](https://krdf.pl/account/integrations) · [Plans](https://krdf.pl/en/premium).
