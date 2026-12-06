# security-audit-team

A security review of **your own code**, run by a small team of Claude Code subagents instead of one pass: **recon** maps the attack surface, one **reviewer** per surface records findings with `file:line` evidence, a **skeptic** throws out anything that isn't reachable with realistic input, and an **assembler** writes one report.

The skeptic is the point. One agent reviewing everything brings one set of blind spots and a lot of "this looks risky". Here, no evidence means no finding, and severity follows reachability.

## Guard rails
- Your code only, or code you're explicitly allowed to review. No live pentests.
- Read only: nothing in the reviewed repo is changed or run.
- At most two reviewers in parallel, and a one-line go-ahead from you before the full run (it costs tokens).
- Secrets found are reported as file and line only, never the value.

## Requirements
- Claude Code with subagents (the Agent tool).

## Install
```bash
cp -r skills/security-audit-team ~/.claude/skills/
```

## Example: its first real run (2026-10-13)
Target: our own small Python tool that turns an Instagram "Download your information" export into a review board (zip in, CSV and HTML out).

```text
recon: surfaces = zip reading, URL building, CSV writers, HTML board, ranking script, tests
reviewers: 21 raw findings
merge + skeptic: 15 findings = 0 critical, 0 high, 1 medium, 4 low, 10 info/hardening
  MEDIUM  re-running the tool silently overwrites the CSVs you edited by hand (no backup, no --force)
  LOW     </script> and innerHTML without escaping in the board (reviewer said HIGH; skeptic: needs a
          hand-crafted export, usernames can't carry markup -> LOW)
  LOW     CSV formula injection (= + - @) in every CSV writer (reviewer said MEDIUM -> LOW, same reason)
  LOW     one reviewer finding retracted on recheck
surfaces with no finding: zip reading (no extraction, no path traversal), URL building (javascript:
  and data: can't reach href), no network/subprocess/eval/secrets in the scripts
not checked: the real export schema (only a mock), dependencies
fixes: listed in order, none applied by the audit
```

## Picture
Text-only skill; the run log above is its output.

## Credits
Inspired by `agent-security-audit-team` in [`Amey-Thakur/AI-SKILLS`](https://github.com/Amey-Thakur/AI-SKILLS) (MIT). Rewritten with our own rules.
