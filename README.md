# KRDF MCP

[Polska wersja](README.pl.md) · [AI data access](https://krdf.pl/en/data-for-ai) · [REST API](https://krdf.pl/en/api) · [MCP tools](docs/tools.md)

KRDF connects your AI assistant to Polish company registry and financial data. Look up a company by KRS, NIP or REGON, review its filings and relationships, compare it with peers, or build a list of companies matching your business criteria.

The hosted, read-only MCP endpoint is `https://mcp.krdf.pl/mcp`. Connect over Streamable HTTP and sign in to KRDF using OAuth with PKCE. Full data access requires KRDF Premium or an eligible Team seat.

KRS is Poland's National Court Register. NIP is the Polish tax identification number, REGON is the business register number and PKD is the Polish classification of economic activities.

## Quickstart

### Cursor

Open `~/.cursor/mcp.json` or create `.cursor/mcp.json` in your project. Add `krdf` under `mcpServers`, keeping any existing entries.

```json
{
  "mcpServers": {
    "krdf": {
      "url": "https://mcp.krdf.pl/mcp"
    }
  }
}
```

Open the MCP settings, connect `krdf` and authorize access in your browser. Try a prompt below in Agent mode.

### Claude Code

Choose one setup. For a direct connection, run the following command in your project. Then open Claude Code, run `/mcp`, select `krdf` and follow the browser sign-in.

```sh
claude mcp add --transport http krdf https://mcp.krdf.pl/mcp
```

To use the bundled server and the [KRDF Company Intelligence skill](skills/krdf-company-intelligence/SKILL.md), load the plugin locally or use the following command in Claude Code 2.1.275 or later. Authorize the bundled server in `/mcp`.

```text
/plugin install krdf-mcp --marketplace f-l-a-s-h-x/krdf-mcp-plugin
```

[Local plugin setup](docs/installation.md#claude-code-plugin) · [GitHub setup and earlier versions](docs/installation.md#claude-code-installation-from-github).

### ChatGPT, Claude and other MCP clients

Add a custom connection named **KRDF** in a client that supports remote Streamable HTTP and OAuth. Enter `https://mcp.krdf.pl/mcp`, authorize the connection in your browser and enable KRDF in the conversation. Availability depends on your client and workspace settings. [Client-by-client setup](docs/installation.md) · [AI data access and examples](https://krdf.pl/en/data-for-ai).

## Try a business question

- **Company lookup.** “Use KRDF to find the company with KRS 0000401308. Show its registered name, KRS, NIP and main PKD code.”
- **Supplier review.** “For KRS 0000401308, summarize key KRS changes from the past year, the latest available financial results and any KRZ proceedings on record. Give the dates and flag gaps.”
- **Sales prospecting.** “Count active manufacturing companies in Mazowieckie with PLN 10–100 million in revenue and positive net profit in their latest indexed statements. Show up to 10 ordered by revenue, with reporting years.”
- **Peer comparison.** “For my company’s NIP [insert NIP], find five companies with similar revenue in the same city and PKD class. Compare recent results and any public aid recorded for the same reporting years.”

[Tool catalog](docs/tools.md) · [Test prompts](docs/TEST-PROMPTS.md)

## Access and limits

A free account can authorize the connection and run the test echo. Premium includes up to **200 MCP data requests per day**. Team has a shared daily pool of **300 requests per paid seat for 2–5 seats** or **400 per paid seat for 6–10 seats**. One conversation prompt can trigger several data requests. The pool resets at midnight UTC. [KRDF pricing](https://krdf.pl/en/premium) · [MCP terms](https://krdf.pl/en/mcp-terms).

## REST API for integrations

Use the separate KRDF REST API to retrieve company profiles, search results and financial statements as JSON in your CRM, ERP or application. The API has its own key and usage plan. [API documentation and pricing](https://krdf.pl/en/api) · [Polish API documentation](https://krdf.pl/api) · [OpenAPI specification](https://api.krdf.pl/openapi.json).

## Support and privacy

[Manage or revoke MCP connections](https://krdf.pl/account/integrations) · [Privacy](PRIVACY.md) · [Contact KRDF](mailto:kontakt@flashx.pl) · [Plugin structure](docs/PLUGIN-STRUCTURE.md) · [MIT license](LICENSE).
