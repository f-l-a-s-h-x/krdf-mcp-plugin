# KRDF MCP plugin structure

The `krdf-mcp` plugin bundles a company intelligence skill and a connection to the hosted KRDF MCP server. The plugin configuration, direct client setup and discovery metadata use the same endpoint, `https://mcp.krdf.pl/mcp`.

| Path | Purpose |
| --- | --- |
| [plugin.json](../plugin.json) | Portable [Agent Plugins](https://agent-plugins.org) package manifest. |
| [mcp.json](../mcp.json) | Portable MCP configuration with the `streamable-http` transport. |
| [.cursor-plugin/plugin.json](../.cursor-plugin/plugin.json) | Cursor manifest with a reference to the shared client configuration. |
| [.claude-plugin/plugin.json](../.claude-plugin/plugin.json) | Claude Code manifest. |
| [.claude-plugin/marketplace.json](../.claude-plugin/marketplace.json) | Project-maintained Claude Code marketplace configuration. |
| [.mcp.json](../.mcp.json) | Shared Cursor and Claude Code plugin configuration with the `http` transport. |
| [server.json](../server.json) | MCP discovery metadata for the remote server. |
| [apis.json](../apis.json) | Discovery metadata for the separate KRDF REST API, linking to its hosted OpenAPI specification. |
| [skills/krdf-company-intelligence](../skills/krdf-company-intelligence/SKILL.md) | Skill and reference material for working with KRDF data. |
| [glama.json](../glama.json) | Maintainer metadata for a Glama source repository claim. |
| [assets/logo.svg](../assets/logo.svg) | Plugin artwork. |

Direct Cursor setup uses a URL-only server entry in `~/.cursor/mcp.json` or `.cursor/mcp.json`. Claude Code uses `--transport http` for its direct CLI setup. All MCP connection paths use the same browser OAuth flow. [Connection and local testing steps](installation.md) · [Test prompts](TEST-PROMPTS.md).

The plugin and MCP discovery metadata are at version **1.1.0**. Keep the endpoint and plugin versions aligned when editing the manifests and discovery metadata. [Package validation and distribution](DISTRIBUTION.md) · [Claude Code release checks](SUBMISSION-CLAUDE.md).
