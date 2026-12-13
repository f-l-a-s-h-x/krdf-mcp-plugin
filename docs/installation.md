# Connect KRDF MCP

Use the remote Streamable HTTP endpoint `https://mcp.krdf.pl/mcp` and authorize access through your KRDF account in the browser. OAuth with PKCE handles the connection. Full company data access requires Premium or an eligible Team seat. Custom connections may depend on your AI service plan or workspace permissions. [Plans and limits](../README.md#access-and-limits).

## Cursor

1. Open `~/.cursor/mcp.json` for all projects or `.cursor/mcp.json` for the current project.
2. Add the `krdf` entry below under `mcpServers`. This is the complete minimal file if you are starting from scratch. Cursor needs the URL only for this direct configuration.
3. In Cursor's MCP settings, enable `krdf` and select **Connect**. Sign in to KRDF and approve access in the browser.
4. Return to Cursor, open Agent mode and use one of the [test prompts](TEST-PROMPTS.md).

```json
{
  "mcpServers": {
    "krdf": {
      "url": "https://mcp.krdf.pl/mcp"
    }
  }
}
```

### Cursor plugin

To load the bundled skill and server in Cursor, place a copy of the repository at `~/.cursor/plugins/local/krdf-mcp/`. Keep the `.cursor-plugin` directory in that copy, restart Cursor and connect the plugin's KRDF server in MCP settings. [Cursor local plugin guidance](https://forum.cursor.com/t/unable-to-test-or-publish-the-cursor-plugin-for-scalekit/153341/9).

## Claude Code

Run the following command in your project. Add `--scope user` before the server name to make the connection available across your projects.

```sh
claude mcp add --transport http krdf https://mcp.krdf.pl/mcp
```

In a Claude Code session, run `/mcp`, select `krdf` and choose **Authenticate**. Approve access on the KRDF page, then check the connection status in `/mcp`. [Claude Code MCP documentation](https://code.claude.com/docs/en/mcp#authenticate-with-remote-mcp-servers).

### Claude Code plugin

Download or clone this repository. From the repository directory, run the commands below to validate the manifest and load the bundled skill and server for the session.

```sh
claude plugin validate . --strict
claude --plugin-dir .
```

Open `/mcp` and authorize the KRDF server provided by the plugin. Run `/krdf-mcp:krdf-company-intelligence` to invoke the skill. Choose the direct server setup above or the bundled plugin for a given session to avoid duplicate server entries. [Claude Code plugin development](https://code.claude.com/docs/en/plugins/create).

### Claude Code installation from GitHub

Run this command inside Claude Code 2.1.275 or later. Then use `/mcp` to authorize the bundled KRDF connection.

```text
/plugin install krdf-mcp --marketplace f-l-a-s-h-x/krdf-mcp-plugin
```

On earlier versions, add the project marketplace and install the plugin in two steps.

```text
/plugin marketplace add f-l-a-s-h-x/krdf-mcp-plugin
/plugin install krdf-mcp@krdf-mcp-plugin
```

[Claude Code install documentation](https://code.claude.com/docs/en/plugins/install).

## Claude

1. In Claude, open **Customize → Connectors → Add → Add custom connector**.
2. Set the name to **KRDF**, enter `https://mcp.krdf.pl/mcp` and choose **Sign in now** to authorize it.
3. In a conversation, open the connectors menu and enable KRDF. A workspace admin may need to add the connection for work accounts. [KRDF setup for Claude](https://krdf.pl/en/data-for-ai).

## ChatGPT

1. Open [ChatGPT Plugins](https://chatgpt.com/plugins), select **+** and choose **Add custom MCP server**.
2. Enter **KRDF** as the name and `https://mcp.krdf.pl/mcp` as the server URL. Select OAuth, review the connection details and create the plugin.
3. Sign in to KRDF and authorize access when prompted. In a new conversation, type `@`, select KRDF and try a prompt. [ChatGPT setup documentation](https://developers.openai.com/plugins/build/plugins#create-and-test-a-plugin-locally-with-an-mcp-server).

## Other remote MCP clients

Add `https://mcp.krdf.pl/mcp` in your client and select **Streamable HTTP** and **OAuth** if asked. Use the browser sign-in flow. The [OAuth discovery metadata](https://mcp.krdf.pl/.well-known/oauth-authorization-server) advertises dynamic client registration and S256 PKCE.

## Verify the connection

Once connected, ask “Use KRDF MCP to echo the message `krdf-connection-test`.” This checks authorization and tool execution. With Premium or Team, use the [company lookup prompt](TEST-PROMPTS.md#company-lookup) to check data access.

| Issue | What to check |
| --- | --- |
| The client shows **Needs authentication**, `authentication_required` or HTTP 401 | Open the MCP connection settings and repeat browser authorization. In Claude Code, use `/mcp`. |
| The server responds with `subscription_required` | Check your active Premium plan or eligible Team seat. [KRDF pricing](https://krdf.pl/en/premium) |
| The server responds with `rate_limit_exceeded` | The daily pool renews at midnight UTC. [MCP terms](https://krdf.pl/en/mcp-terms) |
| The custom connection option is missing | Check your client’s plan and workspace settings. A workspace admin may need to enable custom connections. |
| The server connects but the assistant skips its tools | Enable KRDF in the current conversation, use Agent mode in Cursor and explicitly ask to use KRDF. |

[Manage or revoke connections in KRDF](https://krdf.pl/account/integrations).
