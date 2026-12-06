# channel-team

A four-role "channel crew" for Claude Code that turns a finished short video into a **publishing pack**: titles, descriptions, captions, hashtags, cover choice, platform AI settings and a before-Publish checklist for YouTube Shorts, Instagram Reels and Facebook Reels. A human uploads. The skill never logs in, never publishes and never touches an account.

## What it does
- **channel-producer** runs the week plan and the pack lifecycle (`draft` → `checked` → `ready-for-human`).
- **youtube-optimizer** writes the YouTube section.
- **ig-fb-curator** writes the Instagram and Facebook sections.
- **brand-guardian** checks the whole pack against your brand files, the script's sources, rights and honest-hook rules, and passes it or returns numbered fixes.

Every claim in a caption must already be sourced in the script. No "comment X for the link" funnels, no fake urgency, no AI disclaimer lines; each platform's own AI setting is answered honestly instead.

## Requirements
- Claude Code (any client that loads skills).
- A `SOUL.md` and `BRAND.md` for your channel (voice, banned phrases, format). The skill stops and asks if they are missing.
- A finished video plus a script file with a `sources` block.

## Install
Copy the folder into your skills directory:
```bash
cp -r skills/channel-team ~/.claude/skills/
```

## Example (illustrative, shaped like a real run)
> **You:** Make the publishing pack for `videos/free-voice-model/`.

The skill writes `pack/free-voice-model/pack.md`, shaped like this (abridged):
```markdown
# Pack: free-voice-model   status: checked
Video: videos/free-voice-model/out/free-voice-model.mp4   length: 38 s   ratio: 9:16

## YouTube (Shorts)
Title: Kokoro: a free voice model that runs on your CPU
Description: An open-source voice model with 82M parameters, Apache licence, no API key. ...
Altered or synthetic content: No   (stylised, no real person)
Made for kids: No

## brand-guardian notes
pass (2026-12-01)
```

## Picture
A screenshot of a real pack is still to come (we will add one from our own channel).

## Credits
Role ideas inspired by the MIT-licensed [`msitarzewski/agency-agents`](https://github.com/msitarzewski/agency-agents). Wording, rules and the pack format are our own.
