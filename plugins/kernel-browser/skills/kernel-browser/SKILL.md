---
name: kernel-browser
description: >-
  Browse JS-heavy, tabbed, or interactive web pages using Kernel's hosted cloud
  Chromium MCP server (https://mcp.onkernel.com/mcp) with short-burst cost
  discipline, server-side Playwright extraction, and human-in-the-loop Live View
  handoff for Cloudflare, CAPTCHA, or login gates. Use when static search/fetch
  tools fail (e.g. HTTP 403 or incomplete JS/tabbed DOM) or when interactive
  browser navigation is needed in a harness without a local browser.
---

# Kernel Browser (`kernel` MCP)

Interactive cloud Chromium browsing via Kernel's hosted MCP server (`https://mcp.onkernel.com/mcp`). Designed for **short-burst** interactive browsing with minimal token usage and human-in-the-loop (HITL) takeover via Live View.

---

## 1. Tiered Escalation (When to Use Kernel)

1. **Try lightweight tools first:** Use web search, static page fetch (`fetch_content`, `curl`, etc.), or repo/API tools first for documentation, wikis, and plain articles.
2. **Escalate to Kernel only when needed:** Spin up a Kernel browser when a target requires:
   - Client-side JavaScript rendering or interactive DOM state (clickable tabs, variant dropdowns, accordions, pagination, dynamic tooltips),
   - Visual verification (layout/screenshots), or
   - Human-in-the-loop (HITL) verification after a static fetch returns HTTP 403 or hits a WAF gate.
3. **Respect harness-native browsers:** If the current harness already provides a dedicated local/native interactive browser and the user did not ask for Kernel, prefer the harness's native browser. Use Kernel when it is the harness's configured interactive browser (such as headless or sandboxed setups).

---

## 2. Session Lifecycle & Short-Burst Cost Discipline

1. **Inspect live tool signatures first:** Before calling Kernel tools for the first time in a session, inspect the `kernel` MCP namespace (for example, `api("mcp__kernel")` in Pi `codemode` or your harness's MCP tool list) rather than assuming exact parameter names.
2. **One headed browser per task:** Create a single headed cloud browser (`headless: false` so Live View is interactive) and reuse it across steps/tabs. Do not spawn parallel browsers unless genuinely necessary.
3. **Set an explicit standby timeout:** Pass `timeout_seconds` between `300` and `600` (5–10 minutes) when creating the browser. Kernel pauses compute billing while a browser is idle/in standby, and a 5–10 minute window prevents the session from expiring during a human-in-the-loop pause.
4. **Record `session_id` and the Live View URL immediately:** Kernel returns the Live View link as `browser_live_view_url` or `live_view_url` in the creation response. Keep both in memory for the turn so you can reuse the session or hand it off to the user at any moment. Treat the Live View URL as a live session bearer credential — share it only in chat with the user, and **never** write or commit it into workspace files or logs.
5. **Always delete the browser when finished:** Explicitly delete/terminate the browser via Kernel's browser-management tool as soon as extraction is complete (or on an unrecoverable error). Calling `browser.close()` inside Playwright only closes the CDP connection — it does **not** terminate the Kernel VM or release the concurrency slot.

---

## 3. Human-in-the-Loop (HITL) Policy for Anti-Bot & Login Gates

- **Never enable automated CAPTCHA or anti-bot bypasses:** Do not enable automated challenge-solving / bypass flags (such as stealth auto-solve modes) to defeat verification walls.
- **Stop immediately on any gate:** If a page shows Cloudflare ("Just a moment..."), Turnstile, reCAPTCHA/hCaptcha, "verify you are human", or a login wall:
  1. **Stop browsing immediately.** Never attempt to click through, wait out, or script around the gate.
  2. **Share the Live View URL (`browser_live_view_url` / `live_view_url`)** in chat as a clickable link, state clearly what is blocking the page, and ask the user to complete verification directly in Live View (works on desktop and mobile) and reply when ready.
  3. **Keep the session alive** while waiting — do not delete or recreate the browser.
  4. **Resume in the exact same `session_id`** once the user confirms, preserving the verified cookies and tab state.

---

## 4. Fast Extraction & Context Hygiene

- **Batch work inside remote Playwright scripts:** Prefer Kernel's server-side Playwright execution (`execute_playwright_code` or `browser_repl`) over dozens of granular click/screenshot round-trips. In one script, navigate, wait for the main container, switch through tabs/dropdowns, strip boilerplate (`nav`, `footer`, ads, `script`, `style`), and return compact structured text or JSON.
- **Keep context clean:** Never dump raw full-page HTML or giant unfiltered accessibility trees into the conversation. Extract only the sections needed for the user's question.
- **Use visual/coordinate tools only as fallback:** Reach for `computer_action` (mouse, keyboard, screenshots) only when DOM selectors fail or visual inspection is actually required.
- **Persist reusable extractions:** For large guides, multi-tab build pages, or specs you will reference again, save structured markdown to the workspace (following any repo-specific skill, e.g., `extract-build-guide`) so future turns read the local file instead of re-browsing.

---

## 5. Privacy & Trust Boundary

- **Public and semi-public browsing only:** Use Kernel cloud browsers for public documentation, guides, wikis, changelogs, and public web apps.
- **No sensitive accounts or secrets:** Never enter personal passwords, API tokens, or log into private accounts (email, banking, cloud consoles, internal admin panels) inside a third-party cloud browser, as provider-side session logs or replays may be retained temporarily.
