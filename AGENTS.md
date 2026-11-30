# Agent Guidelines (`agent-plugins`)

## Using Plugins on a Local Machine

1. **Enable the repo git hooks** once per clone:
   ```sh
   git config core.hooksPath .githooks
   ```
2. **Create a local branch** named `local` (or `local/<role>`, e.g., `local/laptop`, `local/workstation` — never a hostname or username) before making machine-specific modifications (if any are needed).
3. **Document local setup & modifications under `docs/local/`**: Create or update a local file under `docs/local/` (for example, `docs/local/<user>@<hostname>.md`) explaining how the plugins are integrated into that machine and any local modifications made.
4. Files under `docs/local/` (other than `.gitignore`) are intentionally gitignored so machine-specific context stays local. Shared, portable repo-wide docs can still be tracked elsewhere under `docs/`.
5. **Never push `local` or `local/*` branches to `origin`**. After a PR merges to `main`, sync your local branch by rebasing it onto `origin/main` (`git fetch origin && git rebase origin/main`).

## Privacy: Never Expose Machine IDs or Sensitive Information

- **Never include machine IDs or sensitive information in anything that will be committed** — including tracked files, commit messages, author metadata, PR descriptions, or branch names pushed to a remote.
- **Verify git author identity before committing**: Ensure `git config user.name` and `git config user.email` are explicitly set to non-hostname values (e.g., a GitHub noreply email) so git never synthesizes `<user>@<hostname>`.
- Avoid committing hostnames, local usernames, absolute home directory paths (`/home/<user>`, `/Users/<user>`), hardware/OS identifiers, API keys, tokens, credentials, private URLs, and personal/internal metadata. Use `~` or generic placeholders in tracked docs and configs.
- Never force-add (`git add -f`) ignored files under `docs/local/`.

## Pull Requests to `main`

- When creating a PR targeting `main`, **always create a new branch named `pr/**`** (e.g., `pr/add-terminal-multiplexers`, `pr/fix-hook-timeout`).
- With proper `.gitignore` hygiene, machine-specific notes stay untracked. If `local` does carry machine-specific commits, **branch `pr/**` cleanly from `main` and cherry-pick (or copy) only clean, portable changes** rather than carrying `local`'s machine-specific history.
- **Clean every `pr/**` branch of sensitive information before pushing or opening a PR**:
  - Audit both the final diff and the **full commit history** of the branch (`git log -p main..HEAD`) for secrets, credentials, tokens, machine IDs, hostnames, local paths, or machine-specific notes.
  - If sensitive data or machine-specific edits ever appeared in an intermediate commit, rewrite/squash the branch cleanly before pushing (do not merely delete them in a follow-up commit).
- Before opening a PR that adds or modifies a plugin, validate it with:
  ```sh
  agy plugin validate plugins/<plugin-name> --strict
  ```

## Git Hooks (`.githooks/`)

Enabling `git config core.hooksPath .githooks` activates:

- **`.githooks/pre-commit`**: Blocks unset or hostname-based `git user.email`, blocks staged files under `docs/local/` other than `docs/local/.gitignore`, and scans added lines for the local hostname or `$HOME` path.
- **`.githooks/pre-push`**: Blocks pushing `local` / `local/*` branches and validates all plugins under `plugins/` via `agy plugin validate --strict` when `agy` is available.
