# safe-push

A pre-push secret scan as a Claude Code skill. Before any commit or push, the agent stages only the files it changed, checks `.gitignore`, runs `gitleaks` if you have it plus a regex sweep for common key formats, and **stops** if anything matches, reporting the file and line, never the value.

## What it catches
OpenAI-style `sk-` keys, GitHub tokens (`ghp_`, `gho_`, `github_pat_`), Slack tokens, Google API keys, private key blocks, `password=` / `api_key:` style assignments, and GUIDs (cloud tenant and client IDs) for a manual look.

## Requirements
- git. [gitleaks](https://github.com/gitleaks/gitleaks) is optional but recommended.

## Install
```bash
cp -r skills/safe-push ~/.claude/skills/
```
For a hard block that doesn't depend on the agent remembering, pair it with a hook; see our [hooks-kit](https://github.com/aibeforeyouclick/hooks-kit).

## Example (illustrative, shaped like a real run)
> **You:** Commit and push the config changes.

```text
safe-push: STOPPED, 1 possible secret in the staged changes
- config/app.yaml line 14 (pattern: api_key assignment)
Suggestion: move it to an environment variable, commit config/app.example.yaml with <API_KEY>.
Nothing was committed.
```

## Picture
Text-only skill; the report above is its output.
