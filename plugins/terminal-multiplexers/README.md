# terminal-multiplexers

An Antigravity plugin that detects the active terminal multiplexer on session startup and teaches agents how to collaborate with you inside a shared multiplexer workspace.

## Supported Multiplexers

- **Rex** (`TERM_PROGRAM=rex`, `$REX_BLOCK`, `$REX_SERVER`)
- **Herdr Desktop** (`$HC_TERMINAL_ID`)
- **cmux** (`TERM_PROGRAM=cmux`, `$CMUX_SOCKET_PATH`, `$CMUX_WORKSPACE_ID`, `$CMUX_SURFACE_ID`)
- **tmux** (`$TMUX`, `$TMUX_PANE`)
- **Zellij** (`$ZELLIJ`, `$ZELLIJ_SESSION_NAME`)
- **WezTerm** (`$WEZTERM_PANE`)
- **Kitty** (`$KITTY_WINDOW_ID`)
- **GNU Screen** (`$STY`)

## What's Included

```text
terminal-multiplexers/
├── plugin.json                              # Plugin manifest
├── hooks.json                               # SessionStart hook registration
├── scripts/
│   └── detect-mux.py                        # Multiplexer env detector
└── skills/
    └── terminal-multiplexers/
        └── SKILL.md                         # Core principles, CLI reference, safety rules
```

### Startup Hook (`SessionStart`)

At the start of each new conversation, `scripts/detect-mux.py` inspects the environment for multiplexer variables and injects a short system message when one is active — for example:

```text
Terminal multiplexer active: Rex (TERM_PROGRAM=rex, REX_BLOCK=block:...). Load the `terminal-multiplexers` skill—it applies to this entire session.
```

Outside of a multiplexer, it outputs `{}` and injects nothing.

### Skill (`terminal-multiplexers`)

Encodes four core principles for agents running alongside a user in a multiplexer:

1. **Always check for a multiplexer environment** — knowing you share a multiplexer changes how you interact throughout the whole session.
2. **Treat the session/space as a shared communication surface** — freely use or create readable panes side by side (e.g., `leaf --watch` for markdown, `delta` for diffs, `bat` for files, `terminal-browser` for web views), proactively display plans, markdown files, and documents you expect the user to review, and keep open display panes up to date as you iterate.
3. **Design for split-pane column limits** -- keep Mermaid diagrams simple and vertical (or use compact Unicode box diagrams), keep preformatted blocks narrow (`<= ~60` columns), and verify split-width rendering or open wide views in a full-width tab or window.
4. **Clean up ephemeral workflow panes** — close/remove panes, tabs/windows, or sessions created for internal workflow tasks once finished.

## Recommended Companion Tools

For readable side-by-side panes:

- [`leaf`](https://leaf.rivolink.mg/) (`leaf-markdown-viewer`) — terminal markdown viewer with `--watch` live auto-reload
- [`delta`](https://github.com/dandavison/delta) — syntax-highlighted diffs with word-level inline highlights
- [`bat`](https://github.com/sharkdp/bat) — syntax-highlighted file viewer with paging

## Installation

Symlink into your Antigravity plugins directory:

```sh
ln -s ~/Dev/agent-plugins/plugins/terminal-multiplexers ~/.gemini/config/plugins/terminal-multiplexers
```

Or register the parent `plugins/` directory in `~/.gemini/config/plugins.json`:

```json
{
  "entries": [
    {
      "path": "~/Dev/agent-plugins/plugins"
    }
  ]
}
```
