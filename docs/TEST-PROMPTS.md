# Test prompts — KRDF MCP (reviewers)

Use with a **Premium** KRDF test account. Free accounts connect but receive `subscription_required` on tool calls.

MCP URL: `https://mcp.krdf.pl/mcp`

---

## Prompt 1 — Search by KRS

**Prompt:** `Find the company with KRS number 0000401308 using KRDF.`

**Expected tool:** `search_companies`  
**Expected:** At least one result with registry identifier and company name.

---

## Prompt 2 — Financials

**Prompt:** `Show me the financial statements for KRS 0000401308 for the last three years.`

**Expected tool:** `get_financials`  
**Expected:** `years[]` with revenue/profit fields; prefer `analyticalSummaryLast3YearsPl` in response.

---

## Prompt 3 — People

**Prompt:** `Who are the board members and shareholders of the company with KRS 0000401308?`

**Expected tool:** `get_company_people`  
**Expected:** `people[]` with names and roles.

---

## Prompt 4 — Full profile

**Prompt:** `Give me a complete company profile for NIP 7740001454 including financials and industry comparison.`

**Expected tools:** `get_company`, `get_financials`, `get_company_industry` (parallel acceptable)  
**Expected:** Identity, PKD, financial years, benchmark section.

---

## Prompt 5 — Counterparty risk

**Prompt:** `Assess counterparty risk for KRS 0000401308 for a 1,000,000 PLN contract.`

**Expected tool:** `assess_counterparty_risk` with `contractValuePln: 1000000`  
**Expected:** Risk verdict and supporting factors.

---

## Prompt 6 — Count

**Prompt:** `How many active companies are registered under PKD 11.05.Z?`

**Expected tool:** `count_companies` with `pkd: "11.05.Z"` and active status filter  
**Expected:** Numeric count in response.

---

## Prompt 7 — Health check

**Prompt:** `Echo test message "krdf-mcp-review" via KRDF MCP demo tool.`

**Expected tool:** `demo_echo`  
**Expected:** Echo of the message in JSON.

---

## Negative test (Free tier)

**Account:** Free KRDF (no Premium)  
**Prompt:** Any tool call above  
**Expected error:**

```json
{
  "error": {
    "code": "subscription_required",
    "message": "Integracja MCP wymaga aktywnej subskrypcji Premium KRDF..."
  }
}
```

Connection should still show as active in https://krdf.pl/account/integrations .
