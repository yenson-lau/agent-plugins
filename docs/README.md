# docs/

This directory tracks notes that fall **outside of plugin scope** — for example, how a specific machine integrates plugins from this repository into its local environment (symlinks, local tool installs, removed standalone duplicates, or machine-specific branch modifications).

## Privacy Principle: No Machine IDs in Version Control

**Do not expose machine IDs in anything committed to this repository.**

Machine-specific notes often include hostnames, local usernames, absolute paths, OS/hardware details, or local setup quirks. To prevent these from leaking into git history:

- `docs/.gitignore` ignores everything in this directory except `README.md` and `.gitignore` itself.
- Keep machine-specific documentation as local, untracked files here (e.g., `<user>@<hostname>.md`).
- Never force-add (`git add -f`) machine-specific files under `docs/`.
