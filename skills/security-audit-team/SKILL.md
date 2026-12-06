---
name: security-audit-team
description: Use when the user asks for a security review of code they own (or are explicitly authorized to test) and wants a coordinated team of subagents instead of one review pass - recon maps the attack surface, reviewers work per surface, a skeptic demands a working trigger, one assembler writes the report. Trigger on "security audit", "audit this repo", "find vulnerabilities in our code". Not for live penetration tests or other people's systems.
---

# security-audit-team: a security review run by a team of agents

## When yes, when no
- **Yes:** your own code, or code you have explicit permission to review (a repo you wrote or cloned for review).
- **No:** other people's systems. Live penetration tests. Anything that needs real credentials or secrets.
- This is a code review by agents. It misses business-logic flaws and scenarios that need real access.

## Cost and control
A team of agents uses far more tokens than one review. So:
- Use a mid-size model for reviewers. At most **two reviewers in parallel**; more surfaces go in a second wave.
- Before a full run, tell the user in one line how many surfaces recon found, and get a go-ahead.
- The code under review is read only. All output goes to the report folder, not into the reviewed repo.

## Roles
| Role | Does | Output |
|---|---|---|
| **Recon** (one agent) | Maps attack surfaces and trust boundaries: entry points, incoming files, deserialization, keys and auth, what is sent out | `surface-map.md` |
| **Reviewer** (one per surface, no overlap) | Reviews one surface and records findings with evidence | rows in `findings.jsonl` |
| **Skeptic** (separate agent) | For each finding, demands a reachable path, realistic input, and a check for compensating controls. Downgrades or drops | updated `findings.jsonl` |
| **Assembler** | Writes one report from the surviving findings | `audit-report.md` |

The agent that ran the skill coordinates: recon first, then reviewers, then the skeptic, then the report. The skeptic is the load-bearing role. A finding without verification is just pattern matching.

## Steps
1. **Map.** Recon lists every surface (file path, role, what comes in and what goes out). Written before anyone reviews.
2. **Assign.** One reviewer per surface. Each finding in `findings.jsonl`: surface, weakness type (CWE), `file:line`, evidence, the reviewer's severity.
3. **Concrete evidence.** "User input reaches X unfiltered at line N" is a finding. "This looks risky" is not. No evidence = no finding.
4. **Skeptic.** Per finding: is the path reachable with realistic input, does auth block it, is there a compensating control. Unreachable ones drop to a "hardening" note.
5. **Rate and dedupe.** Final severity is set by the skeptic, by reachability. One root cause reported on two surfaces becomes one finding.
6. **Report.** `audit-report.md`: summary, findings from critical to low with repro and fix, every surface reviewed (clean ones too, so the scope is clear), residual risk, and what was **not checked**.

## Evidence and secrets
- What wasn't checked is written as "not checked". Never write "secure"; write "no findings in what was reviewed".
- A real secret found (key, token, password): the report shows **only the file name and line number, never the value**, not even partly. Recommend revoking and rotating it.
- Security findings in other people's code are never published or sent. Anything that leaves the team needs the user's approval.

## Output
A folder `security-audit-<target>-<YYYY-MM-DD>/` outside the reviewed repo, with `surface-map.md`, `findings.jsonl`, `audit-report.md`.

## Never
- Scan other people's code, or run untested code to "reproduce" a finding. Reproduction is done by reading and reasoning, not by running, unless the user approves it in an isolated environment.
- Print secret values in output.
- Publish or send findings.

## Credits
Inspired by the `agent-security-audit-team` skill in [`Amey-Thakur/AI-SKILLS`](https://github.com/Amey-Thakur/AI-SKILLS) (MIT, read at commit `c8c8420`). Rewritten here in our own words, with our own cost, evidence and secrets rules.
