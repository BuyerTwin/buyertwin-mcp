"""Basic repository consistency checks; run the official validator before publishing."""

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def check():
    record = json.loads((ROOT / "server.json").read_text())
    assert record["$schema"] == "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json"
    assert record["name"] == "com.buyertwin/buyertwin", "Preserve the verified registry identity"
    assert record["title"] == "BuyerTwin"
    assert 1 <= len(record["description"]) <= 100, "Registry description must be 1–100 characters"
    assert re.fullmatch(r"\d+\.\d+\.\d+", record["version"]), "Use a semantic listing version"
    assert record["remotes"] == [{"type": "streamable-http", "url": "https://mcp.buyertwin.com/mcp"}]
    assert "packages" not in record, "This listing describes a hosted service"
    assert record["websiteUrl"].startswith("https://buyertwin.com/")
    assert record["remotes"][0]["url"] in (ROOT / "README.md").read_text()

    for path in ROOT.rglob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            if ":" in target or target.startswith("#"):
                continue
            local = target.split("#", 1)[0]
            assert (path.parent / local).resolve().is_file(), f"Broken local link in {path.name}: {target}"

    print("Basic metadata and documentation checks passed. Use mcp-publisher for full registry validation.")


if __name__ == "__main__":
    check()
