# Privacy — KRDF MCP Plugin

This plugin connects your AI client to the KRDF MCP server at `https://mcp.krdf.pl/mcp`.

## What data is processed

When you authorize via OAuth, KRDF processes:

- Your KRDF account identity (for authentication and consent)
- MCP tool requests you make through the AI client (tool name, company identifiers such as KRS/NIP)
- Usage metadata for Premium quota (50 requests per UTC day, shared across connected AI clients)

KRDF does not receive your AI chat content directly — only MCP tool calls initiated by the client.

## Data controller

FlashX — operator of KRDF (https://krdf.pl)

## Full privacy policy

https://krdf.pl/privacy-policy

## Revoke access

Sign in at https://krdf.pl/account/integrations and revoke the MCP connection for your AI client.

## Contact

kontakt@flashx.pl
