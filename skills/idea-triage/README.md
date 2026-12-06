# idea-triage

A funnel for the links you save "for later": reels, repos, tools, courses. Instead of watching everything, you paste links and the agent runs them through four levels and brings back only what survived, with evidence and a verdict.

| Level | Who | What |
|---|---|---|
| L0 intake | main agent | one row per link in `ideas/INDEX.md` |
| L1 triage | main agent | the idea without the hype: drop / dig deeper / watch by hand |
| L2 deep check | one narrow subagent per question | safety (via [repo-vetting](../repo-vetting)), real cost, market, fit, risks; one file each |
| L3 brief | main agent | one page: evidence, cost, risks, recommendation, your decision |
| L4 experiment | only with your OK | fixed budget, success metric, stop condition |

Evidence rules are strict: "comment to get it", income screenshots and "limited spots" don't count; seller numbers are marked as seller claims; anything unseen is "not checked".

## Requirements
- Claude Code with subagents and web access.
- Works best together with [repo-vetting](../repo-vetting) and [reel-lens](../reel-lens).

## Install
```bash
cp -r skills/idea-triage skills/repo-vetting ~/.claude/skills/
```

## Example (illustrative, shaped like a real run)
> **You:** Is this worth it? (a reel promising a free open-source clone of a paid AI video tool)

```text
L0  ideas/INDEX.md  #41  reel, @creator, "free clone of a paid AI video studio", status L1
L1  idea: a web UI over third-party video models. Dig deeper (could replace a paid plan).
L2  repo-vetting: personal fork, 3 outside submodules -> isolate only
    cost: "free" = pay-per-use through a third-party API; per-video price similar to the paid plan [official page]
    fit: runs in a browser, no GPU needed
L3  verdict: drop. Not cheaper than the plan it claims to replace; adds a key at a third party.
```

## Picture
Text-only skill; the funnel log above is its output.
