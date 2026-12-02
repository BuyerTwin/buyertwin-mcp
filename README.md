# BuyerTwin MCP

Bring your shared buyer intelligence and company knowledge into your AI assistant.

BuyerTwin connects supported AI assistants to the knowledge in your BuyerTwin workspace. Use that context to understand buyers, develop messaging, evaluate content, and prepare for sales conversations.

This repository contains public connection documentation and the Official MCP Registry record. BuyerTwin operates the hosted service; there is no server package to install from this repository.

## Connect BuyerTwin

You need a BuyerTwin account with access to a workspace, plus an AI client that supports remote MCP servers and OAuth.

| Setting | Value |
| --- | --- |
| Name | BuyerTwin |
| Server URL | `https://mcp.buyertwin.com/mcp` |
| Transport | Streamable HTTP |
| Authentication | OAuth |
| Registry name | `com.buyertwin/buyertwin` |

1. Open your AI assistant's MCP, connector, or integration settings.
2. Add a remote MCP server using the URL above.
3. Complete BuyerTwin sign-in and approve access.
4. Select the workspace you want to use.
5. Return to your assistant and ask it to use BuyerTwin.

No API key is needed. Menu names and connection options vary by client.

[Full setup guide and troubleshooting](https://buyertwin.com/platform/ai-mcp-integration/connect-buyertwin-to-your-ai-assistant-with-mcp/)

## Try it

- “Using BuyerTwin, list the buyers available in my selected workspace and summarize their priorities.”
- “Compare the priorities of our technical buyer and business buyer for this purchase.”
- “Evaluate this message against what BuyerTwin knows about our primary buyer.”
- “Create a landing-page brief for this offer using BuyerTwin.”
- “Prepare me for a sales conversation and flag likely objections.”

Available capabilities depend on your workspace, permissions, and AI client. Ask your assistant which BuyerTwin tools are available for your connection.

## MCP tools and plugin skills

MCP tools provide access to BuyerTwin through the hosted connection. Plugin skills provide instructions that guide an assistant through particular workflows. Adding an MCP connection does not itself install a plugin's skills.

This repository currently documents the connection and example workflows. It does not distribute installable skills or claim a specific published plugin version. [How skill documentation is maintained](docs/skills.md).

## Registry listing

[`server.json`](server.json) contains the public metadata for `com.buyertwin/buyertwin`.

[Look up BuyerTwin in the Official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=com.buyertwin%2Fbuyertwin)

## Help

- [BuyerTwin](https://buyertwin.com/)
- [Support](https://buyertwin.com/support/)
- [Privacy policy](https://buyertwin.com/privacy-policy/)
- [Terms](https://buyertwin.com/terms/)

Public issues can be used for documentation problems. Use BuyerTwin support for account access or private workspace matters. Do not include credentials, tokens, or private buyer information in public issues.

## Maintaining this repository

See the [maintenance guide](docs/maintenance.md) and [contribution guidelines](CONTRIBUTING.md).
