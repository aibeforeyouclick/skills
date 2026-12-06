---
name: safe-push
description: Use before ANY git commit/push to any repository. Scans staged changes for secrets and blocks the push if anything suspicious is found. Trigger on "push", "commit and push", "upload to GitHub", or at the end of any task that changed files in a git repo.
---

# safe-push: scan for secrets before you push

A secret pushed to GitHub stays in the history even after you delete it. The goal is to stop it before that.

## Steps
1. `git add` only the files the task changed. No blind `git add -A` in folders with system or tool files.
2. Check that `.gitignore` exists and covers: `.env*`, `*.pem`, `*.key`, `*.pfx`, `*.p12`, `id_*`, `*credential*`, `*token*`, `*secret*`.
3. Scan:
   - If `gitleaks` is installed: `gitleaks protect --staged --redact -v`
   - Always, in addition:
     ```bash
     git diff --cached | grep '^+' | grep -inE 'sk-[A-Za-z0-9]{10,}|ghp_|gho_|github_pat_|xox[bp]-|AIza[0-9A-Za-z_-]{20,}|BEGIN .*PRIVATE KEY|client_?secret|(password|passwd|pwd|token|secret|api_?key)\s*[:=]\s*["'"'"']?[^\s"'"'"'<$]{6,}|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'
     ```
     (The GUID at the end catches cloud tenant and client IDs; check by hand whether it is a secret or a public identifier.)
4. **If anything matches:** do not commit. Show the user **the file name and line number only, never the value**. Offer to replace it with a placeholder (`<TENANT_ID>`, `${API_PASSWORD}`) and to create a `*.example` file.
5. **If clean:** commit with a clear message, `git pull --rebase`, `git push`.
6. Report: the commit hash and `git status -sb`.

## Never
- Weaken `.gitignore` so a file gets in. If a file is blocked, rename it or take the secret out of it.
- `--force` push without explicit permission.
- Print secret values in output, even partly.
