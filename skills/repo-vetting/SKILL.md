---
name: repo-vetting
description: Use when the user points to a GitHub repo, npm package, installer or "free open-source clone" (often from an Instagram/YouTube post) and wants to know if it is safe or worth installing. Runs a read-only vetting checklist and writes a short report. Trigger on "vet this repo", "is this repo safe", "is this repo malicious", "should I install this", or any github.com/<owner>/<repo> link before an install.
---

# repo-vetting: check a repo before you install it

Iron rule: **read only.** No clone-and-run, no install, no `curl | bash`, no downloading binaries (Releases, DMG/EXE/MSI) on your main machine.

## The clipboard does not trust the page
A web page can write to your clipboard without you meaning it to (seen during browser work). So: before pasting any command, show it and read it as text. Never paste into a terminal a command that came from the clipboard without reading it. A command with `curl | bash`, `iex`, `Invoke-WebRequest`, base64 or an unknown host = stop. Take install commands from the README you read yourself, not from whatever the browser put on the clipboard.

## Checklist
1. **Identity:** owner type (user or organisation), account age, followers, verification. Is the "official" repo really official (linked from the product's own site), or a fork or look-alike name? Who is the original author?
2. **Popularity sanity:** stars versus forks, followers and commits. Two sources giving different numbers = check by hand in a browser. Many stars on an account with no followers = flag.
3. **Install surface:** `preinstall` / `postinstall` / `prepare` scripts in `package.json`, `.gitmodules` (more outside code), Dockerfile, install scripts, GitHub Actions, binaries in Releases.
4. **Runtime behaviour:** which hosts it calls, `child_process` / `eval` / `exec`, where the API key is sent and where it is stored, telemetry, auto-update, Electron settings (`nodeIntegration`, `contextIsolation`).
5. **Commercial angle:** who profits (UTM or affiliate links, a paid API behind "free"). The claims in the post versus what the code does.
6. **Verdict**, one of: don't use / test only in isolation (VM, pinned commit, `npm ci --ignore-scripts`, no binaries, a separate key with a spending cap) / fine. **Say what was not checked.** Never write "safe"; write "no red flags in what was read".

## Output
A file `research/YYYY-MM-DD-<name>-vetting.md` (or wherever your project keeps research) with the findings, what was not checked, and the recommendation. If it changes your install policy, record that decision where your project keeps decisions.

## Example
A "free open-source clone" of a paid AI video tool, shared in a reel: the "official" repo turned out to be a personal fork; "no credits needed" turned out to be pay-per-use through a third-party API; and it pulled in 3 outside git submodules. Verdict: test only in isolation, with a capped key.
