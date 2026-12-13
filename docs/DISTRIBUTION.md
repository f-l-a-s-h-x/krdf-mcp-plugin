# KRDF MCP distribution

## Validate the package

From the repository root, run the repository checks. If you have Claude Code and the MCP Registry publisher CLI installed, run their package checks too.

```sh
python scripts/validate.py
claude plugin validate . --strict
mcp-publisher validate
```

To verify the documented tool catalog against the backend, run `python scripts/validate.py --backend-tool-sources <path-to-KrdfMcpPremiumCompanyTools.cs> <path-to-KrdfMcpDemoTools.cs>` with the two source files from a KRDF backend checkout.

Connect a client to the hosted endpoint and test OAuth, the echo tool and Premium or Team data access. [Client setup](installation.md) · [Test prompts](TEST-PROMPTS.md) · [Publisher CLI installation](https://modelcontextprotocol.io/registry/quickstart#step-3-install-mcp-publisher).

## Official MCP Registry

[server.json](../server.json) describes `pl.krdf/mcp` as a remote Streamable HTTP server. A maintainer can publish that entry using proof of control of `krdf.pl`.

1. Choose HTTP or DNS verification. For HTTP, serve the public-key proof at `https://krdf.pl/.well-known/mcp-registry-auth`. For DNS, add the public-key TXT record for `krdf.pl`. Keep the signing key and publisher credentials outside the repository. [Registry authentication](https://modelcontextprotocol.io/registry/authentication).
2. Follow the registry's corresponding `mcp-publisher login http` or `mcp-publisher login dns` procedure for `krdf.pl`. After authorization, run `mcp-publisher publish` from the directory containing `server.json`. [Registry quickstart](https://modelcontextprotocol.io/registry/quickstart#step-6-publish-to-the-mcp-registry).
3. Confirm the published name, version and remote endpoint in the [Registry API search for pl.krdf/mcp](https://registry.modelcontextprotocol.io/v0.1/servers?search=pl.krdf%2Fmcp).

## Third-party directories

- **Glama.** Allow Glama to import the published Registry entry during its hourly sync. For direct submission, use **Add Server → Hosted endpoint** and provide `https://mcp.krdf.pl/mcp` with Streamable HTTP. After claiming the connector, configure its OAuth test profile with a dedicated account through Glama's private settings. [Glama connectors](https://glama.ai/mcp/connectors) · [Glama submission and authentication FAQ](https://glama.ai/mcp/faq).
- **MCP.so.** Use its remote MCP server submission route and the hosted endpoint. Review the current submission options before choosing a listing. [MCP.so submissions](https://mcp.so/submit).

For testing and direct distribution, users can [connect in Cursor](installation.md#cursor), [load the Claude Code plugin locally](installation.md#claude-code-plugin), [install the plugin from the project marketplace](installation.md#claude-code-installation-from-github) or [connect remotely](installation.md#other-remote-mcp-clients). For vendor-specific submissions, see [Cursor plugin publishing](https://cursor.com/marketplace/publish), [Claude Code release checks](SUBMISSION-CLAUDE.md) and [OpenAI remote MCP review](https://developers.openai.com/plugins/deploy/app-review).
