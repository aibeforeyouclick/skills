# reel-lens

Understand an Instagram reel from its link, without logging in and without downloading it. The agent opens the reel in Claude's built-in browser pane, closes the sign-up dialog, reads the **full** caption and visible comments, grabs one or two frames, and writes a short idea note with a 1-5 score and a verdict.

It judges the idea, not the creator or the like count, and it is honest about its blind spots: no audio, one or two frames, nothing guessed from blurry text.

## Requirements
- A Claude client with a browser pane (for example the Claude desktop app's built-in browser). A plain shell or WebFetch usually can't open Instagram, and the skill doesn't try to work around that.

## Install
```bash
cp -r skills/reel-lens ~/.claude/skills/
```

## Example (illustrative, shaped like a real run)
> **You:** What's the idea in instagram.com/reel/XXXX ?

```markdown
**Idea:** a ranking video of the day's top GitHub repos, one repo per 4-second shot.
**What I saw:** caption lists 5 repos; frame 1 shows github.com/trending; comments ask for the template.
**Claims vs verified:** "changes everything" = claim; the repo names are readable on screen.
**Score:** value 3, fit 4, evidence 3, income path 2
**Verdict:** keep for knowledge (format idea: daily ranking Short)
Not checked: audio (not heard), the rest of the video
```

## Picture
Text-only output; the frames it captures stay on your machine. Use it for personal research and respect the platform's terms and the creators' rights.

## See also
Got the video file itself? [hook-lab](https://github.com/aibeforeyouclick/hook-lab)'s `reel-watch` skill transcribes and measures it.
