# kernel-browser

A portable plugin and skill bundle that connects AI coding agents to **[Kernel](https://www.onkernel.com/)'s hosted cloud Chromium MCP server** (`https://mcp.onkernel.com/mcp`) with short-burst cost discipline, server-side Playwright extraction, and human-in-the-loop (HITL) Live View verification.

## Why Kernel?

- **Recurring $0 free tier:** Monthly free credits with idle/standby time unbilled — well suited for occasional, short-burst interactive browsing.
- **Zero local browser infra:** Runs over public HTTPS (Streamable HTTP MCP + OAuth 2.1), requiring no local Chromium binary, Xvfb, or VNC setup inside headless or sandboxed agent harnesses.
- **Fast multi-tab extraction:** Executes Playwright code server-side (`execute_playwright_code` / `browser_repl`) inside the browser VM instead of burning dozens of click/snapshot round-trips.
- **Desktop & mobile HITL:** Every headed session returns a `live_view_url` so you can manually complete Cloudflare, Turnstile, or login checks from any device and hand the same session back to the agent.

## What's Included

```text
kernel-browser/
├── plugin.json                     # Antigravity plugin manifest
├── mcp_config.json                 # Hosted Kernel MCP endpoint (Streamable HTTP)
├── rules/
│   └── AGENTS.md                   # Always-on reminder to load the skill before calling Kernel MCP
└── skills/
    └── kernel-browser/
        └── SKILL.md                # Escalation, lifecycle, HITL, extraction, and privacy policy
```

## Prerequisites

- A free [Kernel](https://www.onkernel.com/) account (sign in via OAuth 2.1 when your MCP client first connects to `https://mcp.onkernel.com/mcp`).

## Installation

### Antigravity

Symlink the plugin directory into `~/.gemini/config/plugins/` (or register the parent `plugins/` directory in `~/.gemini/config/plugins.json`):

```sh
ln -s ~/Dev/agent-plugins/plugins/kernel-browser ~/.gemini/config/plugins/kernel-browser
```

*(Note: If you already use Antigravity's native browser on desktop, you only need to enable this plugin when you specifically want cloud browsing.)*

### Pi / `pi-chat`

1. Add the `kernel` MCP server to `~/.pi/agent/mcp.json` (or your sandbox's `~/.pi/agent/mcp.json`):

   ```json
   {
     "mcpServers": {
       "kernel": {
         "type": "http",
         "url": "https://mcp.onkernel.com/mcp"
       }
     }
   }
   ```

2. Expose `skills/kernel-browser` to Pi:
   - **Standard Pi:** symlink into `~/.pi/agent/skills/kernel-browser`.
   - **Sandboxed `pi-chat` (`bwrap`):** symlink into `sandbox/restricted/skills/kernel-browser` (bind-mounted read-only into `~/.pi/agent/skills/kernel-browser`) or copy into the sandbox's `~/.pi/agent/skills/kernel-browser`.

3. Optionally copy the short reminder from `rules/AGENTS.md` into `~/.pi/agent/AGENTS.md` so Pi always loads the `kernel-browser` skill before invoking the `kernel` MCP.

4. Open **Settings → MCP** in Pi Web (or run `/mcp` in Pi CLI) and complete the OAuth 2.1 sign-in for `kernel`.

### Other Agents (Claude Code, Codex, Cursor, etc.)

1. Symlink or copy the skill into your shared skills directory:

   ```sh
   ln -s ~/Dev/agent-plugins/plugins/kernel-browser/skills/kernel-browser ~/.agents/skills/kernel-browser
   ```

2. Add the Streamable HTTP MCP endpoint from `mcp_config.json` (`https://mcp.onkernel.com/mcp`) to your client's MCP config and complete OAuth sign-in.
