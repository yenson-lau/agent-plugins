# docs/

This directory holds repository-wide documentation outside the scope of any single plugin, organized by type:

- **Shared docs** (`docs/*.md`, subdirectories other than `local/`): Tracked, portable documentation such as plugin authoring guides, conventions, or architecture notes. Must never contain machine IDs or sensitive information.
- **`docs/local/`**: Gitignored, machine-specific notes documenting how individual machines integrate these plugins into their local environments (symlinks, companion CLI tools, removed standalone duplicates, or local branch modifications).

## Privacy Principle: No Machine IDs in Version Control

**Do not expose machine IDs in anything committed to this repository.**

Machine-specific notes often include hostnames, local usernames, absolute paths, OS/hardware details, or local setup quirks. To prevent these from leaking into git history:

- `docs/local/.gitignore` ignores everything in `docs/local/` except `.gitignore` itself.
- Keep machine-specific documentation as local, untracked files under `docs/local/` (e.g., `docs/local/<user>@<hostname>.md`).
- Never force-add (`git add -f`) files under `docs/local/`.
