# Changelog

What changed in the Cadette plugin and this listing. Versions are the plugin's, and follow
[Semantic Versioning](https://semver.org): a major version means you must reconnect or change a name, a
minor one adds something, a patch fixes something.

The hosted tools update on their own, without a plugin release. The [tool reference](docs/tools/README.md)
is regenerated from the live server every day, and its
[history](https://github.com/genmnz/cadette-mcp/commits/main/docs/tools) shows which tools changed and when.

## [4.0.0] - Unreleased

### Changed

- **The server moved to `https://cadette.by-pm.workers.dev/mcp`.** Enter the new address if you added
  Cadette by hand. If you installed the plugin, update it. The `vercel.app` addresses no longer run the
  tools.

## [3.0.0] - 2026-12-25

### Changed

- **Cadet is now Cadette.** The plugin, its skill and its server are all named `cadette`.
- The server is at `https://cadette.vercel.app/mcp`. The earlier address, `https://cadett.vercel.app/mcp`,
  redirects there. If your client does not follow redirects, enter the new address.
- If you installed the plugin under the name `cadet`, remove it and install `cadette`.

## [2.5.0] - 2026-12-25

### Added

- The skill explains how one tool's typed output feeds the next, and how to export a session as a record
  that can be run again.
- A plain [list of every tool](docs/tool-list.md), and a [task index](docs/task-index.md) that covers all of them.

### Changed

- The skill says when a tool passes a contact email on to EMBL-EBI.

## [2.4.0] - 2026-12-24

### Added

- A [quickstart](docs/quickstart.md) for bench scientists, and an index from everyday tasks to tools.
- A marketplace file, so Claude Code can install the plugin from this repository.
- A daily check that one tool's output still works as the next one's input.

## [2.3.0] - 2026-12-21

### Added

- The skill covers the discovery tools, and reports each result with its conclusion, caveats and method.

## [2.2.0] - 2026-12-19

### Changed

- The server moved to a new address.

## [2.1.0] - 2026-12-19

### Added

- First release as a Claude plugin: the remote server, and a skill that teaches Claude to use it.
