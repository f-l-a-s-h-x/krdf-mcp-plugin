# Installation — KRDF MCP

Universal MCP URL: **`https://mcp.krdf.pl/mcp`**

All clients use OAuth. You need a KRDF account. **Premium** is required for data tool calls.

---

## Cursor

### From Marketplace (after publication)

1. Open **Customize** in the sidebar
2. Search **KRDF MCP**
3. Click **Install**
4. Enable MCP server **krdf**
5. **Settings → MCP → krdf → Connect / Authorize**
6. Use **Agent mode** for MCP tools

### Local test (before marketplace)

```powershell
$target = "C:\path\to\krdf-mcp-plugin"   # clone or use your local checkout
$link = "$env:USERPROFILE\.cursor\plugins\local\krdf-mcp"
New-Item -ItemType Directory -Force -Path (Split-Path $link) | Out-Null
if (Test-Path $link) { Remove-Item $link -Recurse -Force }
New-Item -ItemType SymbolicLink -Path $link -Target $target
```

Reload Cursor → Customize → enable **krdf** → OAuth Connect.

### Manual mcp.json (without plugin)

Add to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "KRDF-MCP": {
      "url": "https://mcp.krdf.pl/mcp"
    }
  }
}
```

---

## Claude Code (CLI)

Plugin marketplace path: skill + bundled remote MCP (`.claude-plugin/plugin.json`, `.mcp.json`). Submit: [docs/SUBMISSION-CLAUDE.md](SUBMISSION-CLAUDE.md).

### From community marketplace (after publication)

1. In Claude Code: `/plugin marketplace add anthropics/claude-plugins-community`
2. `/plugin install krdf-mcp@claude-community`
3. `/plugin` → enable **KRDF MCP**
4. Authorize MCP server **krdf** when prompted (OAuth)
5. Optional skill: `/krdf-mcp:krdf-company-intelligence`

### Local test (before marketplace)

```bash
git clone https://github.com/f-l-a-s-h-x/krdf-mcp-plugin.git
cd krdf-mcp-plugin
claude plugin validate . --strict
claude --plugin-dir .
```

Enable plugin in `/plugin`, connect **krdf**, try [TEST-PROMPTS.md](TEST-PROMPTS.md).

---

## Claude (web, desktop, mobile)

Connectors Directory — remote MCP only (no plugin repo install).

### Connectors Directory (after publication)

1. **Customize → Connectors**
2. Find **KRDF MCP** → **Connect**
3. OAuth with KRDF account

### Custom connector (now)

1. **Customize → Connectors → Add custom connector**
2. URL: `https://mcp.krdf.pl/mcp`
3. Transport: Streamable HTTP
4. **Connect** → OAuth

Works on claude.ai, Claude Desktop, mobile, and Cowork.

---

## ChatGPT (web + desktop)

### Plugin Portal (after publication)

Install from the ChatGPT plugin directory when listed.

### Developer mode (now)

1. **Settings → Security and login → Developer mode** (ON)
2. **Settings → Plugins** (or chatgpt.com/plugins)
3. Add connector / MCP server URL: `https://mcp.krdf.pl/mcp`
4. Complete OAuth

ChatGPT Desktop shares configuration with the web app.

---

## After connecting

- Manage connections: https://krdf.pl/account/integrations
- Revoke access anytime from your KRDF profile
- Premium: 50 MCP requests per UTC day (shared across clients)

## Troubleshooting

| Issue | Action |
| --- | --- |
| `authentication_required` | Re-run OAuth Connect in your AI client |
| `subscription_required` | Activate KRDF Premium at https://krdf.pl/account/subscribe |
| `rate_limit_exceeded` | Wait until midnight UTC or upgrade plan when available |
| Cursor tools not visible | Switch to **Agent mode** |
