import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
ENDPOINT = "https://mcp.krdf.pl/mcp"
AI_DOCS = "https://krdf.pl/dane-dla-ai"
API_DOCS = "https://krdf.pl/api"
OPENAPI = "https://api.krdf.pl/openapi.json"
PLUGIN_MANIFESTS = ("plugin.json", ".cursor-plugin/plugin.json", ".claude-plugin/plugin.json")
TOOL_CATALOG = "docs/tools.md"
TOOL_NAME = r"(?:get|assess|count|calculate|search|demo)_[a-z0-9_]+"


def read_json(path):
    with (ROOT / path).open(encoding="utf-8") as file:
        return json.load(file)


def validate_manifests():
    plugin = read_json("plugin.json")
    semver = r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}"
    if not re.fullmatch(semver, plugin["version"]):
        yield "plugin.json must have a release version in major.minor.patch format."

    for path in PLUGIN_MANIFESTS:
        manifest = read_json(path)
        if manifest["name"] != "krdf-mcp":
            yield f"{path} must use the krdf-mcp plugin identifier."
        for field in ("version", "repository", "homepage"):
            if manifest[field] != plugin[field]:
                yield f"{path} {field} must match plugin.json."
    cursor = read_json(".cursor-plugin/plugin.json")
    if cursor["mcpServers"] != "./.mcp.json":
        yield ".cursor-plugin/plugin.json must point to .mcp.json."
    if not (ROOT / cursor["logo"]).is_file():
        yield ".cursor-plugin/plugin.json logo file is missing."

    claude = read_json(".claude-plugin/plugin.json")
    if claude["privacyPolicyUrl"] != "https://krdf.pl/privacy-policy":
        yield ".claude-plugin/plugin.json must link to the public privacy policy."
    marketplace = read_json(".claude-plugin/marketplace.json")
    if marketplace["name"] != "krdf-mcp-plugin" or marketplace["plugins"] != [
        {"name": claude["name"], "source": "./"}
    ]:
        yield ".claude-plugin/marketplace.json must list the root plugin under its manifest name."

    for path, transport in ((".mcp.json", "http"), ("mcp.json", "streamable-http")):
        expected = {"krdf": {"type": transport, "url": ENDPOINT}}
        if read_json(path)["mcpServers"] != expected:
            yield f"{path} must declare the hosted krdf MCP server using {transport}."

    server = read_json("server.json")
    if server["name"] != "pl.krdf/mcp" or server["version"] != plugin["version"]:
        yield "server.json must use pl.krdf/mcp and match the plugin version."
    if not 1 <= len(server["description"]) <= 100:
        yield "server.json description must be between 1 and 100 characters."
    if server["repository"]["url"] != plugin["repository"] or server["websiteUrl"] != AI_DOCS:
        yield "server.json must link to the plugin repository and the KRDF data-for-AI page."
    if server["remotes"] != [{"type": "streamable-http", "url": ENDPOINT}] or server.get("packages"):
        yield "server.json must declare the single hosted Streamable HTTP MCP remote."

    apis = read_json("apis.json")["apis"]
    if not any(
        entry["humanURL"] == API_DOCS
        and {("OpenAPI", OPENAPI), ("Documentation", AI_DOCS)}
        <= {(prop["type"], prop["url"]) for prop in entry["properties"]}
        for entry in apis
    ):
        yield "apis.json must link to the KRDF API page, OpenAPI spec and data-for-AI page."
    if read_json("glama.json")["maintainers"] != ["f-l-a-s-h-x"]:
        yield "glama.json must list the repository owner as its sole maintainer."


def validate_docs(markdown, tools):
    if not tools:
        yield f"{TOOL_CATALOG} must contain a tool table."
    if len(set(tools)) != len(tools):
        yield f"{TOOL_CATALOG} contains duplicate tool names."

    for path, content in markdown.items():
        prose = re.sub(r"^ *(`{3,}|~{3,})[^\n]*\n.*?^ *\1[ \t]*$", "", content, flags=re.M | re.S)
        for link in re.findall(r"\[[^\]\n]+\]\(([^()\s]+)\)", prose):
            target = urlsplit(link)
            if not (target.scheme or target.netloc) and target.path:
                relative_path = (ROOT / path.parent / unquote(target.path)).resolve()
                if not relative_path.is_relative_to(ROOT) or not relative_path.exists():
                    yield f"{path}: broken repository link {link!r}."
        names = set(re.findall(rf"(?<!`)`({TOOL_NAME})`(?!`)", prose))
        unknown = names.difference(tools)
        if unknown:
            yield f"{path}: tools absent from {TOOL_CATALOG}: {', '.join(sorted(unknown))}."


def compare_backend_tools(paths, documented):
    names = set()
    for path in paths:
        source = path.read_text(encoding="utf-8-sig")
        constants = dict(re.findall(r'\bconst\s+string\s+(\w+)\s*=\s*"([a-z][a-z0-9_]*)"', source))
        declarations = re.findall(
            r'\[\s*McpServerTool\s*\([^)]*?\bName\s*=\s*(?:"([a-z][a-z0-9_]*)"|(\w+))',
            source,
        )
        if not declarations:
            yield f"No MCP tool declarations found in {path.name}."
        for name, constant in declarations:
            if name or constant in constants:
                names.add(name or constants[constant])
            else:
                yield f"Unresolved MCP tool name {constant} in {path.name}."
    if missing := names.difference(documented):
        yield f"Backend tools missing from {TOOL_CATALOG}: {', '.join(sorted(missing))}."
    if stale := set(documented).difference(names):
        yield f"{TOOL_CATALOG} tools absent from the supplied backend files: {', '.join(sorted(stale))}."


def main():
    parser = argparse.ArgumentParser(description="Validate KRDF plugin manifests and Markdown.")
    parser.add_argument(
        "--backend-tool-sources",
        nargs="+",
        type=Path,
        metavar="FILE",
        help="Compare the catalog with local C# files defining the exposed MCP tools.",
    )
    args = parser.parse_args()

    try:
        markdown_files = (
            *ROOT.glob("*.md"),
            *(ROOT / "docs").rglob("*.md"),
            *(ROOT / "skills").rglob("*.md"),
        )
        markdown = {path.relative_to(ROOT): path.read_text(encoding="utf-8") for path in markdown_files}
        tool_table = markdown[Path(TOOL_CATALOG)]
        tools = re.findall(r"^\|\s*`([a-z][a-z0-9_]*_[a-z0-9_]+)`\s*\|", tool_table, re.M)
        errors = [*validate_manifests(), *validate_docs(markdown, tools)]
        if args.backend_tool_sources:
            errors.extend(compare_backend_tools(args.backend_tool_sources, tools))
    except (OSError, KeyError, TypeError, ValueError) as error:
        print(f"Validation could not read the inputs: {error}", file=sys.stderr)
        return 1

    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1

    print(f"Validated manifests, documentation links and {len(tools)} documented MCP tools.")
    if args.backend_tool_sources:
        print("Documented MCP tools match the supplied backend declarations.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
