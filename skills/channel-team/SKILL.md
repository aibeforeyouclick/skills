---
name: channel-team
description: Use when a finished short video (or a batch) needs to go out on Facebook, Instagram and YouTube - planning the week, writing per-platform titles, captions and hashtags, checking brand and claims, and producing a "publishing pack" a human uploads by hand. Holds four roles loaded on demand - channel-producer, youtube-optimizer, ig-fb-curator, brand-guardian. Never publishes, never logs in, never touches accounts. Trigger on "publishing pack", "prepare the upload", "plan this week's posts", "write the caption/title", "brand check".
---

# channel-team: a small channel crew in one skill

Four roles that turn a finished video into a ready-to-upload **publishing pack**, and keep a weekly plan. A human does the uploading and clicks Publish. The skill writes files only.

## Pick a role (load only that file)
| You need | Role | File |
|---|---|---|
| A weekly plan, the queue, who does what, or a pack assembled end to end | channel-producer | [roles/channel-producer.md](roles/channel-producer.md) |
| YouTube title, description, chapters, tags, thumbnail ideas | youtube-optimizer | [roles/youtube-optimizer.md](roles/youtube-optimizer.md) |
| Instagram and Facebook caption, hashtags, cover, first comment | ig-fb-curator | [roles/ig-fb-curator.md](roles/ig-fb-curator.md) |
| A last check against brand, claims, labels and privacy before the human uploads | brand-guardian | [roles/brand-guardian.md](roles/brand-guardian.md) |

Default flow for one video: channel-producer opens the pack, youtube-optimizer and ig-fb-curator fill their parts, brand-guardian checks the whole pack, channel-producer marks it `ready-for-human`. Read a role file when you switch to that role, not before.

## Setup (once per project)
- **Brand files:** the project's `SOUL.md` (voice, values) and `BRAND.md` (name, format, labels). If a project has none, stop and ask for them; do not invent a brand.
- **Video source:** the folder where finished videos and their scripts live, with a script file that carries a `sources` block (for example `videos/<slug>/script.json`, output `videos/<slug>/out/<slug>.mp4`).
- **Packs folder:** where packs are written, outside any public repo. Default: `<video folder>/pack/`.

## Shared rules (every role)
1. **No publishing, no accounts.** Never log in, never connect OAuth, never open or change an account, never upload, never schedule inside a platform, never comment or DM. The human uploads and clicks Publish (or Schedule).
2. **Every claim has a source.** Titles, captions and descriptions may only state what the video's script already sources. A new claim needs a source in the pack, or it is cut. Unverified things are written as such or left out.
3. **AI setting by the platform's rule, no disclaimer lines.** No "AI-generated" line on screen, in titles, descriptions or captions. The pack states each platform's own AI setting, answered honestly: YouTube "altered or synthetic content" = Yes only for realistic content (a real-looking person, place or event, or a cloned real voice), otherwise No; Meta "AI info" by the same test. Never present synthetic content as real footage. (This is our channel's policy; adapt it to yours, but keep it honest.)
4. **Privacy line.** If the video is about a tool or service, the pack keeps the script's privacy or security note (what data it touches) in the description or first comment.
5. **Brand first.** Wording, tone, banned phrases and format come from `SOUL.md` and `BRAND.md`. If they conflict with a platform "best practice", the brand wins.
6. **No engagement bait or false urgency.** No "comment X to get the link" funnels, no fake scarcity, no clickbait the video does not deliver.
7. **People and rights.** No real person's face, voice or name is added that is not already cleared in the script. Music and images in thumbnails or covers must be your own or licensed for commercial use; say which.
8. **Write, don't send.** Output is files in the packs folder plus a short report. Nothing leaves the machine.

## The publishing pack
One folder per video: `<packs>/<slug>/`, with `pack.md` and any image files. `pack.md` has these sections in this order:

```markdown
# Pack: <slug>   status: draft | checked | ready-for-human
Video: <path to the final .mp4>   length: <s>   ratio: 9:16   checked-by: <role(s)>
Sources: <path to the script's sources block>

## YouTube (Shorts)
Title (≤100 chars):
Description (first 2 lines matter; privacy line; sources or "sources in the pinned comment"):
Tags / hashtags (3–5):
Thumbnail / cover frame: <file or timestamp>   (rights: own | licensed: <licence>)
Pinned first comment:
Altered or synthetic content: Yes | No   (Yes only if realistic, rule 3)
Made for kids: No (state it explicitly)
Suggested time (viewer time zone):

## Instagram (Reel)
Caption (hook in the first line; privacy line):
Hashtags (3–8, in caption or first comment):
Cover: <file or timestamp>
First comment:
AI info: On | Off   (same test, rule 3)
Share to Facebook: yes/no

## Facebook (Page Reel)
Caption (may differ from Instagram):
AI info: On | Off   (same test, rule 3)

## Checklist before Publish (the human ticks)
- [ ] Video plays to the end; captions readable on a phone
- [ ] Title/caption claims match the script sources
- [ ] Platform AI setting answered (Yes only if realistic)
- [ ] Privacy line present
- [ ] Cover/thumbnail rights noted
- [ ] Scheduled time set (or publish now)

## brand-guardian notes
<findings with fix, or "pass">
```

Platform limits change. Re-check counts and fields on the platform's own help page before relying on them, and note the date checked in the pack.

## Running a role as a Claude Code subagent
Each role file can become a subagent unchanged: copy it to `.claude/agents/<role>.md` (project) or your user agents folder, add frontmatter with `name`, a one-line `description` saying when to delegate, and the tools it needs (Read, Write, Edit, Glob, Grep; WebSearch and WebFetch for youtube-optimizer research). Keep the shared rules above in the subagent body, because a subagent does not see this file. Do not give any role a publishing or account tool.

## Credits
Role ideas inspired by the MIT-licensed [`msitarzewski/agency-agents`](https://github.com/msitarzewski/agency-agents) collection (studio producer, video optimization, Instagram curator, brand guardian). The wording, rules and pack format here are our own.
