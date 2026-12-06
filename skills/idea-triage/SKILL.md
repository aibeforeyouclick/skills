---
name: idea-triage
description: Use when the user pastes links, reels, videos, repos or tools and wants to know if the idea is worth pursuing, or says "is this worth it", "triage these", "go over my saved links". Runs the L0-L3 funnel (intake, first-pass triage, deep checks by narrow agents, decision brief) and keeps an ideas index current.
---

# idea-triage: from a raw idea to an evidence-based decision

The goal: the user doesn't have to watch everything. Only what passed a check reaches them, with facts and a verdict.

## Setup
Pick an ideas folder (default `ideas/`) with `INDEX.md` (one row per idea) and, if you run experiments, `SCOREBOARD.md`. Write down your hardware, time and skills once in `ideas/FIT.md`; step L2.4 reads it.

## Stages
- **L0 intake:** links from the chat, or from wherever the user collects them (a mail label, a notes file). Every item gets one row in `ideas/INDEX.md`: source, creator, the idea in one sentence, status.
- **L1 first-pass triage (main agent):** what is the idea itself, without the hype? Can you make something with it? Where does the money come from? Verdict: **drop / dig deeper / watch by hand**. Go to the repo or official site only if the idea passed.
- **L2 deep check:** each subagent does one narrow job and writes one file in `ideas/<slug>/`:
  1. Safety and code (`repo-vetting`, read only).
  2. Cost and profitability: the real price from the official site, time to first income, who pays and why.
  3. Competition and market: how many creators do this, where the gap is.
  4. Fit: hardware, time, skills, brand (from `FIT.md`).
  5. Risks: terms of service, copyright, AI and monetisation policies, whether payouts work in your country.
- **L3 decision brief:** one page: the idea, evidence, cost, risks, recommendation, what the user needs to decide.
- **L4 experiment (only with the user's approval):** a budget set in advance, a success metric, a stop condition, the result in `ideas/SCOREBOARD.md`. At most two experiments running at once.

## Evidence rules
- "Comment to get it", income screenshots and "limited spots" are not evidence. An income claim counts only with a source you can verify (official platform terms, an invoice, public data).
- Numbers from the seller's site are marked "seller claim".
- What wasn't seen or checked is written as "not checked", never guessed.

## Never
- Install software from reels or private messages. Comment, follow or DM on the user's behalf.
- Download videos from platforms. Open accounts, pay or enter keys: only the user does that.
- Open random links from comments.
- Spend anything without the user's explicit approval.
