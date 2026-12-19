# Kernel Browser Rule

- Before calling any tool on the `kernel` MCP server (`https://mcp.onkernel.com/mcp`) for interactive browsing, load and follow the `kernel-browser` skill (`headless: false`, `timeout_seconds` 300–600s, Live View HITL handoff on anti-bot/login gates, explicit browser deletion when done, and public/semi-public browsing only).
- Never write or commit a Kernel Live View URL (`browser_live_view_url` / `live_view_url`) into workspace files or logs — share it only in chat when human verification is needed.
