# gemini-image-set

Make a **reviewed set** of images in the Gemini web app through a browser tool: logo or avatar options, mock-up backgrounds, a recurring character, or a portrait that stays faithful to reference photos. The agent plans the set, writes prompts in five fixed fields (so a variation changes one field only), opens a new chat per image, checks the aspect ratio before sending, logs every chat link, and downloads only the files you approve.

You sign in, you pay, you approve. The agent never signs in, never works around a quota and never publishes.

## What's inside
- `SKILL.md`: the set folder layout, the 5-field prompt, the click-by-click steps (including the template-gallery trap and the aspect-ratio misclick), identity-reference tips, a quality checklist and a run-log template.
- `circle_check.py`: a small-size check. It puts each option next to how it looks as a 110 px circle avatar, true size and 2x.

## Requirements
- A browser tool that drives your signed-in browser (for example Claude in Chrome). Uploading reference images needs a tool with file upload.
- Python 3 with Pillow for `circle_check.py`.

## Install
```bash
cp -r skills/gemini-image-set ~/.claude/skills/
pip install pillow
```

## Example
```bash
python -I circle_check.py sheet.png opt1.png opt2.png opt3.png --size 110
```

![circle_check output: three logo options, full size on top, as 110 px circle avatars below](docs/circle-check-example.png)

Three test marks (drawn in code for this README). Look at the middle one: the line of small text in its top-left corner is gone at avatar size, and the circle crops it anyway. That's what the check is for.

## Privacy
Photos of real people go only to the account you choose, and the set folder stays outside git.
