# AI Before You Click: skills

Claude Code skills and small tools we built for our own work: making short videos, vetting the AI tools we cover, and running local agents safely. Each one is a folder you can copy into `~/.claude/skills/`. Each has its own README with requirements and an example.

They share a few habits: read before you install, no publishing or account actions by the agent, evidence over claims, and "not checked" written down instead of guessed.

## Skills in this repo
| Skill | What it does | Needs |
|---|---|---|
| [repo-vetting](skills/repo-vetting) | Read-only check of a repo or installer before you install it: real owner, install-time scripts, where your key goes, who profits. Verdict plus "not checked" | web access |
| [security-audit-team](skills/security-audit-team) | Security review of your own code by a team of subagents: recon, one reviewer per surface, a skeptic that drops unreachable findings, one report | subagents |
| [safe-push](skills/safe-push) | Secret scan before every commit and push; stops and reports file and line, never the value | git, gitleaks optional |
| [idea-triage](skills/idea-triage) | A four-level funnel for saved links: triage, narrow deep checks, a one-page decision brief | subagents, web |
| [reel-lens](skills/reel-lens) | Understand an Instagram reel from its link, without logging in or downloading: full caption, comments, a frame, an idea note | a browser pane |
| [gemini-image-set](skills/gemini-image-set) | A reviewed set of images from the Gemini web app: 5-field prompts, a new chat per image, a 110 px avatar check, downloads only on approval | a browser tool, Pillow |
| [channel-team](skills/channel-team) | Four roles that turn a finished Short into a publishing pack for YouTube, Instagram and Facebook; a human uploads | brand files |
| [env-preflight](skills/env-preflight) | Read-only green / yellow / red check before a long render: disk, venv and CUDA, ffmpeg and NVENC, ports | PowerShell |

## Local agents
| Folder | What it is |
|---|---|
| [local-agent](local-agent) | A tiny harness for local models (Ollama): one narrow job per skill, JSON only, quality enforced by code checks with retries, every run scored. Standard library only |
| [local-agent/hardening](local-agent/hardening) | How we run an open-source agent on a home PC under its own Windows user: OS write denies, loopback-only gateway, the model over a reverse SSH tunnel, gate scripts and post-checks |

## Our other repos
| Repo | What it does |
|---|---|
| [hook-lab](https://github.com/aibeforeyouclick/hook-lab) | Find a YouTube channel's outlier Shorts, transcribe the first 5 seconds, see which hook types win. Includes the `hook-lab` and `reel-watch` skills |
| [shorts-layouts](https://github.com/aibeforeyouclick/shorts-layouts) | Four word-synced layout skills for faceless 9:16 Shorts |
| [hooks-kit](https://github.com/aibeforeyouclick/hooks-kit) | Small safety hooks for Claude Code: block reading or writing secrets, load your project map, remind you to hand off |
| [second-brain-kit](https://github.com/aibeforeyouclick/second-brain-kit) | Turn a folder of Markdown notes into a second brain an agent can maintain, search and trust |
| [social-publisher](https://github.com/aibeforeyouclick/social-publisher) | Self-hosted multi-platform publisher (dry-run); tokens stay with you |

## Install one skill
```bash
git clone https://github.com/aibeforeyouclick/skills
cp -r skills/skills/repo-vetting ~/.claude/skills/
```
On Windows: `Copy-Item -Recurse skills\skills\repo-vetting $HOME\.claude\skills\`

## Read before you use
Skills are instructions your agent follows. Read a `SKILL.md` before you install it, ours included. That's what [repo-vetting](skills/repo-vetting) is for.

## Licence
MIT, see [LICENSE](LICENSE). Credits for ideas we built on are in each skill's README.
