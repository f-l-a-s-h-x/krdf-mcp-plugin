# Claude Code release checks

The Claude Code package uses `.claude-plugin/plugin.json`, the shared `.mcp.json` remote connection and the `krdf-company-intelligence` skill. Validate the package and load it locally from the repository root.

```sh
claude plugin validate . --strict
claude --plugin-dir .
```

In the running session, open `/mcp`, authorize the KRDF server and invoke `/krdf-mcp:krdf-company-intelligence`. Run the connection test and sample data prompts with an account that has Premium or an eligible Team seat. Check that the free-account result matches the documented access. [Installation](installation.md#claude-code-plugin) · [Test prompts](TEST-PROMPTS.md).

The package's marketplace manifest supports [installation from the project repository](installation.md#claude-code-installation-from-github). For directory submission requirements, refer to the [Anthropic publishing guidance](https://code.claude.com/docs/en/plugins/publish#submit-to-anthropics-directory).
