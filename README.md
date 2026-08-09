# KRDF MCP Plugin

Connect Claude, ChatGPT, and Cursor to **Polish company registry and financial data** via MCP — including **prospecting segments** (ICP lists, demo samples, enrichment) and single-company intelligence.

- **MCP server:** `https://mcp.krdf.pl/mcp`
- **Auth:** OAuth 2.1 + PKCE (no API keys to copy)
- **Requires:** KRDF account + **Premium** plan for data tool calls

## What you get

| Tool | Purpose |
| --- | --- |
| `search_companies` | Search by name, KRS, NIP, REGON; leaderboards and filters |
| `get_financials` | Multi-year statements, KPIs, Polish analytical summaries |
| `get_company_people` | Shareholders, board, supervisory board |
| `get_company_events` | KRS change timeline |
| `get_company_industry` | PKD benchmarks and sector comparison |
| `get_company_connections` | Ownership and person-company graph |
| `get_company_krz` | Insolvency proceedings (KRZ) |
| `assess_counterparty_risk` | B2B counterparty due diligence |
| `get_sector_statistics` | PKD sector aggregates |
| `get_regional_dashboard` | Voivodeship business dashboard |

See [docs/tools.md](docs/tools.md) for details.

## Install

### Cursor (Marketplace or local)

1. Install this plugin from **Customize** (Cursor Marketplace) or load locally — see [docs/installation.md](docs/installation.md)
2. Enable MCP server **krdf**
3. **Connect / Authorize** with your KRDF account (OAuth)

### Claude Code (CLI — community marketplace)

1. Install from **claude-plugins-community** after publication — see [docs/installation.md](docs/installation.md#claude-code-cli)
2. Enable plugin **krdf-mcp** in `/plugin`
3. Authorize MCP server **krdf** (OAuth)
4. Skill: `/krdf-mcp:krdf-company-intelligence`

### Claude (web, desktop, mobile — Connectors)

1. **Customize → Connectors → Add custom connector** (or find **KRDF MCP** in Connectors Directory after publication)
2. URL: `https://mcp.krdf.pl/mcp`
3. Complete OAuth sign-in

### ChatGPT (web + desktop)

1. **Settings → Plugins** (or Connectors in developer mode)
2. Add MCP server URL: `https://mcp.krdf.pl/mcp`
3. Complete OAuth sign-in

Full per-client steps: [docs/installation.md](docs/installation.md)

## Premium and limits

- **Free accounts:** OAuth connection works; `tools/call` returns `subscription_required`
- **Premium:** Up to **50 MCP requests per UTC day**, shared across all connected AI clients
- Manage connections: https://krdf.pl/account/integrations

## Privacy

[PRIVACY.md](PRIVACY.md) — full policy at https://krdf.pl/privacy-policy

## Development

Dual manifest repo: [Agent Plugin](https://agent-plugins.org) (Cursor) + [Claude Code plugin](https://code.claude.com/docs/en/plugins) (CLI marketplace). Structure: [docs/PLUGIN-STRUCTURE.md](docs/PLUGIN-STRUCTURE.md). Submit Claude Code: [docs/SUBMISSION-CLAUDE.md](docs/SUBMISSION-CLAUDE.md).

### Local test — Cursor

```powershell
git clone https://github.com/f-l-a-s-h-x/krdf-mcp-plugin.git
New-Item -ItemType SymbolicLink -Path "$env:USERPROFILE\.cursor\plugins\local\krdf-mcp" -Target "C:\path\to\krdf-mcp-plugin"
```

Then reload Cursor.

### Local test — Claude Code

```bash
git clone https://github.com/f-l-a-s-h-x/krdf-mcp-plugin.git
claude plugin validate ./krdf-mcp-plugin --strict
claude --plugin-dir ./krdf-mcp-plugin
```

Enable **krdf-mcp** in `/plugin`, connect MCP **krdf**, run prompts from [docs/TEST-PROMPTS.md](docs/TEST-PROMPTS.md).

## License

MIT — see [LICENSE](LICENSE)

## Links

- Product: https://krdf.pl
- Documentation: https://github.com/f-l-a-s-h-x/krdf-mcp-plugin
- MCP endpoint: https://mcp.krdf.pl/mcp
- Privacy policy: https://krdf.pl/privacy-policy
- Support: kontakt@flashx.pl

## Marketplace metadata

| Field | Value |
| --- | --- |
| Plugin / connector name | KRDF MCP |
| Universal MCP URL | `https://mcp.krdf.pl/mcp` |
| Company URL | https://krdf.pl |
| Privacy policy URL | https://krdf.pl/privacy-policy |
| Documentation URL | https://github.com/f-l-a-s-h-x/krdf-mcp-plugin |
| Auth | OAuth 2.1 + PKCE |
| License | MIT (open source) |
