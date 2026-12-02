#!/usr/bin/env python3
"""SessionStart hook: detect active terminal multiplexer and inject short context."""

import json
import os
import sys


def detect_multiplexer(env: dict[str, str]) -> tuple[str, list[str]] | None:
    term_program = env.get("TERM_PROGRAM", "").lower()

    checks: list[tuple[str, bool, tuple[str, ...]]] = [
        (
            "Rex",
            term_program == "rex" or bool(env.get("REX_BLOCK") or env.get("REX_SERVER")),
            ("TERM_PROGRAM", "REX_BLOCK", "REX_SERVER"),
        ),
        (
            "Herdr Desktop",
            bool(env.get("HC_TERMINAL_ID")),
            ("HC_TERMINAL_ID",),
        ),
        (
            "cmux",
            term_program == "cmux"
            or bool(
                env.get("CMUX_SOCKET_PATH")
                or env.get("CMUX_WORKSPACE_ID")
                or env.get("CMUX_SURFACE_ID")
            ),
            ("TERM_PROGRAM", "CMUX_SOCKET_PATH", "CMUX_WORKSPACE_ID", "CMUX_SURFACE_ID"),
        ),
        (
            "tmux",
            bool(env.get("TMUX") or env.get("TMUX_PANE")),
            ("TMUX", "TMUX_PANE"),
        ),
        (
            "Zellij",
            bool(env.get("ZELLIJ") or env.get("ZELLIJ_SESSION_NAME")),
            ("ZELLIJ", "ZELLIJ_SESSION_NAME"),
        ),
        (
            "WezTerm",
            bool(env.get("WEZTERM_PANE")),
            ("WEZTERM_PANE",),
        ),
        (
            "Kitty",
            bool(env.get("KITTY_WINDOW_ID")),
            ("KITTY_WINDOW_ID",),
        ),
        (
            "GNU Screen",
            bool(env.get("STY")),
            ("STY",),
        ),
    ]

    for name, matched, keys in checks:
        if matched:
            signals = [f"{k}={env[k]}" for k in keys if env.get(k)]
            return name, signals

    return None


def main() -> None:
    # Drain piped stdin cleanly if present (SessionStart passes JSON metadata).
    if not sys.stdin.isatty():
        try:
            sys.stdin.read()
        except Exception:
            pass

    detected = detect_multiplexer(dict(os.environ))
    if not detected:
        print("{}")
        return

    name, signals = detected
    sig_str = ", ".join(signals)
    msg = (
        f"Terminal multiplexer active: {name} ({sig_str}). "
        "Load the `terminal-multiplexers` skill—it applies to this entire session."
    )
    out = {
        "injectSteps": [
            {
                "systemMessage": {
                    "systemMessage": msg,
                }
            }
        ]
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
