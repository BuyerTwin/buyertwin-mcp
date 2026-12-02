# Skills and workflow documentation

BuyerTwin's hosted MCP connection and its plugin skills have separate release histories.

- **MCP tools** expose capabilities available to the signed-in user in the selected workspace. The live service determines the available tools.
- **Plugin skills** guide an AI assistant through workflows using those tools. Skill availability depends on the package installed in the host application.
- **Example prompts** in this repository illustrate intended workflows. They are not installable skill files or an exhaustive tool catalog.

## Source of truth

Detailed skill documentation must be based on the exact released plugin package, with its version, release date, and authoritative source recorded alongside the documentation. Local development copies and private test connections do not establish what customers have installed.

No release-specific skill catalog is included yet. Before adding one:

1. Identify the current maintained source repository and the released package or artifact.
2. Confirm which release is actually published and available to users.
3. Review that release's manifest and skill instructions.
4. Verify described workflows against an authorized test workspace on the deployed service.
5. Add a dated capability summary, package version, source reference, and any host-specific limitations.

Do not copy an old local skills directory into this repository. Keep this public repository focused on documentation unless the product owner explicitly decides to distribute installable skills here. If skills are distributed later, generate them from the maintained release source rather than keeping a second manually edited copy.
