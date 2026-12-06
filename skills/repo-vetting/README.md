# repo-vetting

A read-only checklist skill for Claude Code: before you install the "free open-source clone" from a reel, the agent checks who really owns the repo, what runs at install time, where your API key goes, and who profits. It ends with a verdict (don't use / isolate / fine) and a list of what it did **not** check.

## What it checks
1. Identity: real owner or look-alike fork, account age, followers.
2. Popularity sanity: stars versus forks, followers and commits.
3. Install surface: `postinstall` scripts, submodules, Dockerfile, Actions, release binaries.
4. Runtime: network calls, `exec`/`eval`, where keys are sent and stored, telemetry, auto-update, Electron flags.
5. Commercial angle: affiliate links, a paid API hidden behind "free".

It also warns about a quieter risk: a page can write to your clipboard, so every command is read as text before it is pasted.

## Requirements
- Claude Code with web access (WebFetch or a browser tool) to read the repo pages. No clone or install is needed.

## Install
```bash
cp -r skills/repo-vetting ~/.claude/skills/
```

## Example (illustrative, shaped like a real run)
> **You:** Is github.com/someone/free-ai-video-clone safe to install?

```markdown
# free-ai-video-clone: vetting (2026-10-03)
Verdict: test only in isolation (VM, pinned commit, npm ci --ignore-scripts, capped key)
- Identity: personal fork; the product's site links a different org [read]
- Install surface: 3 git submodules from other owners; no postinstall [read]
- Runtime: the API key is sent to a third-party pay-per-use API, not the vendor [read in code]
- Commercial: "no credits" in the post vs pay-per-use in the code
Not checked: the submodules' code, release binaries, behaviour at run time
```

## Picture
Text-only skill; the report above is its output.
