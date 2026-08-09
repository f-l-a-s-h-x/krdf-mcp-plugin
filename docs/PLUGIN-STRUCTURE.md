# Plugin structure — Cursor + Claude Code

This repository ships **one product** with **two marketplace manifest families**. Both point at the same hosted MCP server and share skills/docs.

## Layout

```
krdf-mcp-plugin/
├── .claude-plugin/plugin.json   # Claude Code manifest (community marketplace)
├── .cursor-plugin/plugin.json   # Cursor branding (logo, primaryColor)
├── .mcp.json                    # Claude Code MCP transport
├── mcp.json                     # Cursor Agent Plugin MCP transport (same endpoint)
├── plugin.json                  # Agent Plugins 1.0.0 root manifest (Cursor)
├── skills/krdf-company-intelligence/
│   ├── SKILL.md
│   └── references/prospecting-playbook.md
├── assets/logo.svg
└── docs/
```

## MCP endpoint (single source of truth)

| Field | Value |
| --- | --- |
| URL | `https://mcp.krdf.pl/mcp` |
| Transport | Streamable HTTP (`type`: `streamable-http`) |
| Auth | OAuth 2.1 + PKCE on first tool use |
| Premium | Required for `tools/call` |

**Keep in sync:** `.mcp.json` and `mcp.json` must declare the same `mcpServers.krdf` entry. When the endpoint changes, update both in one commit.

## Cursor vs Claude Code

| Concern | Cursor | Claude Code |
| --- | --- | --- |
| Manifest | `plugin.json` + `.cursor-plugin/plugin.json` | `.claude-plugin/plugin.json` |
| MCP file | `mcp.json` | `.mcp.json` (auto-discovered at plugin root) |
| Skill invoke | Model-invoked via skill | `/krdf-mcp:krdf-company-intelligence` |
| Default state | Enabled on install | `defaultEnabled: false` — user enables in `/plugin` |
| Submit | [cursor.com/marketplace/publish](https://cursor.com/marketplace/publish) | [platform.claude.com/plugins/submit](https://platform.claude.com/plugins/submit) |

## Claude.ai Connectors (separate path)

Claude **web/desktop Connectors Directory** is not this plugin repo — it registers the remote MCP URL only. See [installation.md](installation.md#claude-web-desktop-mobile).

## Local validation

### Claude Code

```bash
claude plugin validate ./krdf-mcp-plugin --strict
claude --plugin-dir ./krdf-mcp-plugin
```

In session: enable plugin in `/plugin`, authorize **krdf** MCP, run `/krdf-mcp:krdf-company-intelligence` or ask a KRS lookup.

### Cursor

Symlink to `~/.cursor/plugins/local/krdf-mcp` — see [installation.md](installation.md#local-test-before-marketplace).

## Reviewer assets

- Test prompts: [TEST-PROMPTS.md](TEST-PROMPTS.md)
- Submit checklist: [SUBMISSION-CLAUDE.md](SUBMISSION-CLAUDE.md)
