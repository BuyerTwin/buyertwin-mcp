# Maintenance guide

## Ownership

Keep the repository in the BuyerTwin GitHub organization. Give maintainers access through their individual GitHub accounts. Maintain at least two trusted organization owners when the team has a suitable second owner; avoid sharing a login.

## What owns each kind of information

| Information | Authoritative source |
| --- | --- |
| Public MCP listing metadata | This repository's `server.json` after initial publication |
| Live tools, authentication, workspace behavior | Deployed BuyerTwin MCP service and its maintained release source |
| Plugin skill instructions | Exact published plugin package and its maintained Bitbucket source |
| Public connection instructions | Reviewed documentation in this repository, aligned with BuyerTwin's website setup guide |

The registry is a published copy of the listing metadata. Editing this repository does not update the registry automatically.

## Update with each relevant release

1. Identify the deployed service release or published plugin package being documented. Link to its authoritative release evidence in the pull request. Keep private evidence in the private source project.
2. Update the connection guide, examples, or verified skills summary affected by that release.
3. If registry metadata changes, edit `server.json`, increment its version, and update `CHANGELOG.md`. Registry metadata versions are independent of plugin package versions.
4. Run `python3 scripts/check.py`. GitHub Actions also runs this basic consistency check on pushes and pull requests; it is not a replacement for the official registry validator.
5. Have a maintainer review the pull request and merge it.
6. For registry changes, an authorized publisher validates and publishes the new `server.json` using the official `mcp-publisher` tool. Authenticate through BuyerTwin's existing domain verification. Keep publishing credentials outside this repository.
7. Read the registry's public API back and confirm the version, endpoint, and active status. Record that publication in the release notes.

Documentation-only changes do not require a registry publication. Updating a hosted MCP service does not imply a new plugin package has been released.

## Routine review

At each product release and during a monthly maintenance review:

- Check the public setup link, MCP endpoint, and OAuth discovery response.
- Confirm the registry matches the latest intentionally published listing version.
- Check installation instructions against supported clients.
- Confirm any documented skills match the currently published package.
- Review public issues and downstream directory listings.

This checklist does not set up an automatic recurring task.

## Automation

The included workflow checks documentation and metadata on pushes, pull requests, and manual runs. It has read-only repository permissions and does not publish anything.

Once the maintained private source and release process are confirmed, add a release step there that proposes documentation updates here through a pull request. Include the source release/version and a summary of capability changes. A maintainer should review generated updates before merging.

Keep registry publication as an explicit release step initially. If automated later, use a protected publishing environment with a required reviewer and a narrowly scoped credential. Never expose domain signing keys to public pull-request workflows.
