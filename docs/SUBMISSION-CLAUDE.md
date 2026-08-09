# Submit — Claude Code community marketplace

Target catalog: [`anthropics/claude-plugins-community`](https://github.com/anthropics/claude-plugins-community) (review → pinned commit SHA → nightly sync).

**Not** the Claude.ai Connectors Directory — that is a separate submission for chat-only MCP. This doc is for **Claude Code plugins** (skill + bundled MCP).

Official guide: [Create plugins — Submit to community marketplace](https://code.claude.com/docs/en/plugins#submit-your-plugin-to-the-official-marketplace)

---

## Pre-submit checklist

- [ ] Public repo: https://github.com/f-l-a-s-h-x/krdf-mcp-plugin
- [ ] `.claude-plugin/plugin.json` present
- [ ] `.mcp.json` at plugin root (same URL as `mcp.json`)
- [ ] `skills/krdf-company-intelligence/SKILL.md` present
- [ ] `claude plugin validate ./krdf-mcp-plugin --strict` passes locally
- [ ] MCP prod deployed (`title`, `readOnlyHint`, server instructions on `mcp.krdf.pl`)
- [ ] OAuth smoke: connect **krdf** server, one TEST-PROMPTS call succeeds on Premium account
- [ ] Premium reviewer credentials ready (private — not in git)

---

## Submit URLs

| Who | Form |
| --- | --- |
| **Individual** (no Team/Enterprise org) | https://platform.claude.com/plugins/submit |
| **Team / Enterprise** (directory admin) | https://claude.ai/admin-settings/directory/submissions/plugins/new |

Questions: marketplace process via Anthropic; product support: kontakt@flashx.pl

---

## Form fields (copy-paste)

| Field | Value |
| --- | --- |
| GitHub repository | `https://github.com/f-l-a-s-h-x/krdf-mcp-plugin` |
| Plugin name (`name` in manifest) | `krdf-mcp` |
| Display name | `KRDF MCP` |
| Website | `https://krdf.pl` |
| Privacy policy | `https://krdf.pl/privacy-policy` |
| Documentation | `https://github.com/f-l-a-s-h-x/krdf-mcp-plugin` |
| Logo URL | `https://raw.githubusercontent.com/f-l-a-s-h-x/krdf-mcp-plugin/main/assets/logo.svg` |
| MCP URL (for reviewers) | `https://mcp.krdf.pl/mcp` |

### Description (PL)

```
KRDF MCP podłącza Claude Code do polskich danych rejestrowych i finansowych firm przez hostowany serwer MCP (OAuth, bez kluczy API). Wyszukuj po KRS/NIP, buduj segmenty ICP, pobieraj wieloletnie finanse, zarząd i wspólników, zdarzenia KRS, benchmarki PKD i ocenę ryzyka kontrahenta. Skill z playbookami prospectingu i due diligence. Wymaga konta KRDF i planu Premium do wywołań narzędzi.
```

### Description (EN)

```
KRDF MCP connects Claude Code to Polish company registry and financial data via a hosted MCP server (OAuth, no API keys). Search by KRS/NIP, build ICP segments, fetch multi-year financials, board and shareholders, KRS events, PKD benchmarks, and counterparty risk. Includes a prospecting and due diligence skill. Requires a KRDF account and Premium plan for data tool calls.
```

### Reviewer note (private field if available)

```
OAuth connects at first MCP use. Free KRDF accounts receive subscription_required on tools/call.
Premium test account provided separately. See docs/TEST-PROMPTS.md in repo.
```

---

## After approval

Users install from community marketplace:

```
/plugin marketplace add anthropics/claude-plugins-community
/plugin install krdf-mcp@claude-community
```

Then enable in `/plugin`, authorize OAuth for server **krdf**.

Catalog pin updates automatically when you push to `main`; public listing may lag until nightly sync. Check [marketplace.json](https://github.com/anthropics/claude-plugins-community/blob/main/.claude-plugin/marketplace.json) for your plugin name.

---

## Also submit (optional, separate forms)

| Surface | Submit |
| --- | --- |
| Claude.ai Connectors (chat) | https://claude.ai/admin-settings/directory/submissions/new |
| Cursor Marketplace | https://cursor.com/marketplace/publish |
| ChatGPT | https://developers.openai.com/plugins/deploy/app-review |
