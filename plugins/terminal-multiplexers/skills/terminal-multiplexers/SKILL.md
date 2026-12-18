---
name: terminal-multiplexers
description: >-
  ALWAYS check whether you are running inside a terminal multiplexer (Rex,
  Herdr Desktop, cmux, tmux, zellij, WezTerm, Kitty, screen) — being in one
  changes how you interact with the user throughout the session. When you and
  the user share a multiplexer environment, use this skill to detect it,
  proactively display plans, markdown docs, artifacts, or diffs in side panes as
  a live collaborative surface, and clean up any ephemeral workflow panes you
  open.
---

# Terminal Multiplexers (Auto-Detect)

Multiple terminal multiplexers may be installed on this machine (Rex, Herdr Desktop, cmux, tmux, etc.). **Always check whether you are inside a multiplexer environment** — knowing you share a multiplexer with the user changes how you should interact throughout the session.

## 1. Core Principles

1. **Always check for a multiplexer environment**: Check early as a baseline habit, not only when you are about to show a diff or asked to touch a pane. Being in a shared multiplexer changes how you interact with the user across the whole session.
2. **Treat the session/space as a shared communication surface**: When both you and the user are in the same multiplexer environment, freely use or create panes within that same session/space to communicate and collaborate side by side — rather than forcing everything through linear chat text. Whenever you draft a plan, markdown file, artifact, or other document you expect the user to review, **proactively display it in a pane** in the same session/space instead of just dropping a file path and waiting to be asked, and **keep open display panes up to date** as you iterate:
   - **Markdown / plans / artifacts**: Prefer `leaf --watch <file>` (reloads automatically on edits, so only open a pane once per file); fall back to `bat --paging=always` or `less` if `leaf` is unavailable.
   - **Code / plain files**: `bat --paging=always <file>` (or `less`).
   - **Diffs**: `delta --paging=always`.
   - **Web views / interactive pages**: `terminal-browser`.
3. **Design for split-pane column limits**: A side-by-side split pane is typically narrow (~65–85 columns), and TUI viewers like `leaf` use additional columns for borders, line-number gutters, padding, and scrollbars.
   - **Mermaid diagrams in `leaf`**: `leaf` renders Mermaid natively, **but falls back to raw source** (`mermaid · not rendered, needs N columns, has M`) when the rendered width exceeds the pane's columns, and adds heavy vertical padding around edge labels. Keep Mermaid diagrams simple and vertical (`flowchart TD`, concise single-line labels, no literal `\n`, no wide parallel branches) — or use a compact Unicode box-drawing diagram (≤ ~60 columns) when you need nested boundaries or denser layout in a split pane.
   - **Code blocks, ASCII diagrams, and wide tables**: Keep preformatted blocks compact (≤ ~60 columns for half-width splits) so lines aren't clipped.
   - **Verify or widen**: Check how a doc renders at split width (`leaf --inline plain:70 <file>` or capturing the side pane). If a wide diagram/table is unavoidable, open it in a full-width tab/window (e.g., `rex window new`) instead of a narrow split.
4. **Clean up ephemeral workflow panes**: If you open panes, tabs/windows, or sessions for internal workflow purposes (e.g., downloading files, running a one-off script, or background helpers) rather than to display results to the user, **close/remove them once you are done**. Only leave open panes that are meant for the user to view or interact with.

---

## 2. Detect the Active Multiplexer

Check environment variables first (fast and authoritative):

```sh
env | grep -iE '^(TERM_PROGRAM|REX_|HC_TERMINAL_ID|CMUX_|TMUX|ZELLIJ|WEZTERM_PANE|KITTY_WINDOW_ID|STY)'
```

| Signal | Active Multiplexer | Primary CLI |
| --- | --- | --- |
| `TERM_PROGRAM=rex`, `$REX_BLOCK`, or `$REX_SERVER` | **Rex** | `rex` |
| `$HC_TERMINAL_ID` | **Herdr Desktop** | `hc` + `herdr-app` |
| `TERM_PROGRAM=cmux`, `$CMUX_SOCKET_PATH`, `$CMUX_WORKSPACE_ID`, or `$CMUX_SURFACE_ID` | **cmux** | `cmux` |
| `$TMUX` or `$TMUX_PANE` | **tmux** | `tmux` |
| `$ZELLIJ` | **Zellij** | `zellij` |
| `$WEZTERM_PANE` | **WezTerm** | `wezterm cli` |
| `$KITTY_WINDOW_ID` | **Kitty** | `kitty @` |
| `$STY` | **GNU Screen** | `screen` |

If the user explicitly names a multiplexer (e.g. "in the neighboring rex pane"), use that one. If env vars are not inherited in a subshell, probe running servers with `rex whoami`, `cmux identify --json`, `hc ls`, or `tmux list-sessions`.

---

## 3. Quick Reference by Multiplexer

### Rex (`rex`)
Your current pane ID is `$REX_BLOCK`. Most commands default to your session.

```sh
rex ls                                            # List sessions
rex block ls                                      # List panes/blocks in current session
rex capture -b <id> --trim                        # Read a pane screen & scrollback
rex send -b <id> "<text>"                         # Send text to a pane (use send-key for enter)
rex send-key -b <id> enter                        # Send key press (enter, esc, ctrl+c, etc.)
rex split -b "$REX_BLOCK" --split=right -- <cmd>  # Split beside current pane
rex window new <name> -- <cmd>                    # Open a new tab with a command
rex block close <id>                              # Close an ephemeral pane/block
rex hosts                                         # List remote hosts
```
- Full up-to-date guide: `rex skill show` (or `rex <cmd> --help`).

### Herdr Desktop (`hc` & `herdr-app`)
Your current terminal ID is `$HC_TERMINAL_ID`.

> **Important:** Never use legacy `herdr` CLI — it talks to a separate socket. Always use `hc` (herdr-core) and `herdr-app`.

```sh
hc ls                          # List all live terminals (IDs, agents, WHERE labels)
hc get "$HC_TERMINAL_ID"       # Inspect your own terminal
hc read <t>                    # Read screen + history of terminal <t>
hc send <t> "<command>"        # Send text + Enter to terminal <t>
hc keys <t> <keys...>          # Send key presses (enter, esc, ctrl+c, etc.)
hc kill <t> && hc rm <t>       # Stop and remove an ephemeral terminal
herdr-app ls                   # Spaces > tabs > terminals with pane IDs
herdr-app status               # Current layout, focus, zoom
```
- Full up-to-date guides: `hc --skill` and `herdr-app --skill`.

### cmux (`cmux`)
```sh
cmux identify --json           # Identify current window/workspace/pane/surface
cmux sessions                  # List sessions
cmux open <path-or-url>        # Open in workspace/pane/surface
cmux new-workspace --name ...  # Create a new workspace
```
- Full up-to-date guide: `cmux --skill` (or `cmux guide`).

### tmux (`tmux`)
Your current pane ID is `$TMUX_PANE`.

```sh
tmux list-panes -a                      # List all panes across sessions/windows
tmux capture-pane -p -t <target>        # Read pane contents
tmux send-keys -t <target> "<cmd>" Enter # Send command + Enter
tmux split-window -h "<cmd>"            # Split right
tmux new-window -n <name> "<cmd>"       # Open new window/tab
tmux kill-pane -t <target>              # Close an ephemeral pane
```

---

## 4. Universal Safety Rules

- **Always read/capture before sending commands** (`rex capture`, `hc read`, `tmux capture-pane`, etc.) to confirm the target pane is idle at a shell prompt and not inside an interactive program or editor.
- **Only clean up what you opened**: Close ephemeral panes/tabs/sessions that you created for workflow tasks, but never close the user's pre-existing panes or sessions unless explicitly asked.
- **Never stop or restart multiplexer servers/daemons** (`rex server`, `hc server stop/restart`, `herdr-app`, `tmux kill-server`) unless the user explicitly asks.
- **Side-by-side browsing**: When a workflow needs a web page or interactive login, you can open a `terminal-browser` instance in a neighboring pane (see the `terminal-browser` skill).
