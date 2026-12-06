---
name: reel-lens
description: Use when the user sends an Instagram reel link and wants to understand its idea. Opens it in the built-in browser pane without logging in, reads the full caption and comments, captures a frame or two, and writes a short idea note. Read-only; no downloading, no commenting, no login.
---

# reel-lens: understand a reel from its link

Read-only. Never log in, sign up, comment, like, follow or download. Judge the **idea**, not the creator or the like count.

## Requirements
- A Claude client with a **browser pane** tool (e.g. Claude desktop app with the built-in browser). Without one, this skill can only work from text the user pastes.
- A shell or WebFetch usually cannot open Instagram. Do not try to work around that.

## Steps
1. Navigate the browser pane to `https://www.instagram.com/reel/<id>/` (drop tracking parameters). If the pane asks for site access, request it for one page load.
2. Take a screenshot first. A "Sign up / Log in" dialog covers the page. Close it with its X button (top right of the dialog). Re-screenshot if a click is rejected. The exact position can change.
3. Read the page text **after** the dialog is closed. Before that the caption is truncated ("..."). Capture: caption, visible comments, like/comment counts, post date, creator handle.
4. Take one or two screenshots of the playing video (the first attempt often times out; retry). Describe style, on-screen text and any tool names you can actually read.
5. Write the note (format below). If the idea is still unclear, say so and ask the user one specific question instead of guessing.

## Note format
- **Idea in one sentence** (what is being shown or built, independent of who posted it)
- **What I saw** (caption facts, frame description, comment signals)
- **Claims vs verified** (mark creator claims as "claim"; mark unseen things "not checked")
- **Score 1-5 each:** value, fit for your goals, evidence for the idea (independent of the creator), income path
- **Verdict:** drop / keep for knowledge / dig deeper

## Known limits
- No audio. Anything spoken and not written on screen is missed. Say "audio not heard".
- Zoom crops, it does not enlarge: small text in frames is unreadable. Never guess tool names.
- Only one or two frames, not the whole video.
- "Comment X to get the link" posts: do not comment. Analyze the idea; if it is not understood, list it as an open question.
- The page may write to the user's clipboard when clicked. Tell the user.

## Responsible use
Personal research use only. Respect the platform's terms of service and the creators' rights. Do not republish captured frames or comments.
