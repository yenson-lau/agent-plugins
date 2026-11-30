# agent-plugins

A collection of plugins (skills, hooks, rules, and MCP configurations) for AI coding agents such as Antigravity.

## Plugins

| Plugin | Description |
| --- | --- |
| [`terminal-multiplexers`](./plugins/terminal-multiplexers/) | Auto-detects active terminal multiplexers on session start and teaches agents to collaborate via shared panes and clean up ephemeral workflow panes. |

## Installation

### Antigravity

Symlink an individual plugin directory into `~/.gemini/config/plugins/` (global) or `.agents/plugins/` (workspace):

```sh
ln -s ~/Dev/agent-plugins/plugins/terminal-multiplexers ~/.gemini/config/plugins/terminal-multiplexers
```

Or register the `plugins/` directory via `~/.gemini/config/plugins.json`:

```json
{
  "entries": [
    {
      "path": "~/Dev/agent-plugins/plugins"
    }
  ]
}
```

To enable or disable a specific plugin, use `agy plugin enable <name>` / `agy plugin disable <name>` or set it in `~/.gemini/config/config.json`.
