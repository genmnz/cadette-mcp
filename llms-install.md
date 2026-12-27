# Installing Cadette (for AI agents)

Cadette is a **remote** MCP server. There is nothing to download, build or run, and no API key.

1. Add a remote MCP server named `cadette` with the URL `https://cadette.by-pm.workers.dev/mcp`
   (transport: Streamable HTTP; authentication: none).
2. For clients configured by JSON, the entry is:

   ```json
   { "mcpServers": { "cadette": { "url": "https://cadette.by-pm.workers.dev/mcp" } } }
   ```

   A plugin that adds the same server plus a skill on calling it is in [`plugin/`](plugin).

   To hold fewer tools in context, use `https://cadette.by-pm.workers.dev/mcp/discover` (search with
   `find_tools`, run with `call_tool`), one section such as `https://cadette.by-pm.workers.dev/mcp/cloning`, or one
   domain such as `https://cadette.by-pm.workers.dev/mcp/qpcr`;
   see [docs/protocol.md](docs/protocol.md#smaller-listings-mcpdiscover-and-sections).

3. Verify: call `find_restriction_sites` with
   `{"_subject": {"sequence": "GGATCCAAAA"}, "enzymes": ["BamHI"]}`. It returns BamHI cutting
   the sequence; any error means the server was not added.

Tools take the molecule to act on as `_subject`: exactly one of `sequence`, `accession` (+ `source`),
`sample` (an id from `list_samples`) or `file` (`{name, text}` or `{name, base64}`). The server is
stateless, so pass it with every call. Three worked examples that run against the live server, written for a bench scientist:
[docs/quickstart.md](docs/quickstart.md). An index from an everyday bench task to
the tool that answers it: [docs/task-index.md](docs/task-index.md). The calling contract, results and errors:
[docs/protocol.md](docs/protocol.md). Every tool's arguments and outputs: [docs/tools/](docs/tools/README.md).
