# Agent Guidelines (`agent-plugins`)

## Using Plugins on a Local Machine

1. **Enable the repo git hooks** once per clone:
   ```sh
   git config core.hooksPath .githooks
   ```
2. **Keep the primary checkout parked on a local branch** named `local` (or `local/<role>`, e.g., `local/laptop`, `local/workstation` — never a hostname or username). Keeping the primary checkout on `local` ensures live symlinked plugins never churn across running agent sessions when creating PRs.
3. **Document local setup & modifications under `docs/local/`**: Create or update a local file under `docs/local/` (for example, `docs/local/<user>@<hostname>.md`) explaining how the plugins are integrated into that machine and any local modifications made.
4. Files under `docs/local/` (other than `.gitignore`) are intentionally gitignored so machine-specific context stays local. Shared, portable repo-wide docs can still be tracked elsewhere under `docs/`.
5. **Never push `local` or `local/*` branches to `origin`**.
6. **Sync before starting new work or cutting a PR** (without leaving `local`):
   ```sh
   git fetch origin --prune && git fetch origin main:main && git rebase origin/main
   ```

## Privacy: Never Expose Machine IDs or Sensitive Information

- **Never include machine IDs or sensitive information in anything that will be committed** — including tracked files, commit messages, author metadata, PR descriptions, or branch names pushed to a remote.
- **Verify git author identity before committing**: Ensure `git config user.name` and `git config user.email` are explicitly set to non-hostname values so git never synthesizes `<user>@<hostname>`.
- Avoid committing hostnames, local usernames, absolute home directory paths (`/home/<user>`, `/Users/<user>`), hardware/OS identifiers, API keys, tokens, credentials, private URLs, and personal/internal metadata. Use `~` or generic placeholders in tracked docs and configs.
- Never force-add (`git add -f`) ignored files under `docs/local/`.

## Pull Requests to `main`

- When creating a PR targeting `main`, **always create a new branch named `pr/**`** (e.g., `pr/add-terminal-multiplexers`, `pr/fix-hook-timeout`).
- **Use a temporary `git worktree` for `pr/**` branches** so the main checkout stays on `local` and live symlinked plugins are untouched:
  ```sh
  WT="$(mktemp -d /tmp/agent-plugins-pr.XXXXXX)"
  git worktree add -b pr/<topic> "$WT" origin/main
  git -C "$WT" cherry-pick <commit-sha>...
  git -C "$WT" log -p origin/main..HEAD   # audit full diff & history
  git -C "$WT" push -u origin pr/<topic>
  # If gh CLI is authenticated:
  # gh pr create --repo yenson-lau/agent-plugins --head pr/<topic> --base main --fill
  git worktree remove "$WT"
  git branch -D pr/<topic>
  ```
- **Clean every `pr/**` branch of sensitive information before pushing or opening a PR**:
  - Audit both the final diff and the **full commit history** of the branch (`git log -p origin/main..HEAD`) for secrets, credentials, tokens, machine IDs, hostnames, local paths, or machine-specific notes.
  - If sensitive data or machine-specific edits ever appeared in an intermediate commit, rewrite/squash the branch cleanly before pushing (do not merely delete them in a follow-up commit).
- **Ask about version bumps for modified plugins**: Before pushing a PR that modifies an existing plugin under `plugins/<plugin-name>/`, ask the user whether and how to bump `version` in `plugins/<plugin-name>/plugin.json` (SemVer: patch for fixes/docs, minor for new features/behaviors, major for breaking changes).
- Before opening a PR that adds or modifies a plugin, validate it with:
  ```sh
  agy plugin validate plugins/<plugin-name> --strict
  ```

## Git Hooks (`.githooks/`)

Enabling `git config core.hooksPath .githooks` activates:

- **`.githooks/pre-commit`**: Blocks unset or hostname-based `git user.email`, blocks staged files under `docs/local/` other than `docs/local/.gitignore`, and scans added lines for the local hostname, `$HOME`, generic absolute home paths, and common secret/token patterns.
- **`.githooks/commit-msg`**: Blocks commit messages containing local hostnames, absolute home paths, or common secret/token patterns.
- **`.githooks/pre-push`**: Restricts pushes strictly to `pr/**` branches (blocking `main`, `local`, `local/*`, and any other non-`pr/**` ref), warns (non-blocking) if an existing plugin changed relative to `origin/main` without bumping `version` in `plugin.json`, and validates all plugins under `plugins/` via `agy plugin validate --strict` when `agy` is available.
