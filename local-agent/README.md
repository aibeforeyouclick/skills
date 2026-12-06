# local-agent: small local models that do one job well, checked by code

A tiny harness for running a **local** model (Ollama on `127.0.0.1`) on one narrow, repeatable job, with the quality bar enforced in code instead of hoped for in the prompt.

- A **skill** is a folder: `SKILL.md` (instructions), `schema.json` (the JSON shape of the answer), `lessons.txt` (corrections from earlier runs, always read) and `inputs/` (test cases).
- The model **only writes JSON**. It has no tools, no files and no network.
- `checks.py` checks every answer (word counts, banned phrases, numbers that aren't in the source, …). The list of problems goes back to the model until the answer passes, up to 3 tries.
- Every run is logged, and `score` shows the pass rate per skill and model.

**How it learns:** when a person corrects an output, the correction becomes a line in `lessons.txt` or a new check. The model itself never changes.

No cloud, no API keys, no pip packages: Python standard library plus Ollama.

## Requirements
- Python 3.10+
- [Ollama](https://ollama.com) running locally, with a model pulled (default `gemma3:12b`; set `LOCAL_AGENT_MODEL` to change it).

## Use
```bash
python -I agent.py run   publish-pack skills/publish-pack/inputs/kokoro-free-voice.json
python -I agent.py test  film-story --repeat 3
python -I agent.py score
python -I test_checks.py
```
Environment: `OLLAMA_URL` (default `http://127.0.0.1:11434`), `LOCAL_AGENT_MODEL`, `LOCAL_AGENT_RUNS` (default `./runs`).

## The two example skills
| Skill | Job | What the checks enforce |
|---|---|---|
| `publish-pack` | upload texts for a short video: YouTube title and description, Instagram and Facebook captions, hashtags, a pinned question | lengths; no hype phrases or "comment X" funnels; **no number that isn't in the script**; no "we tested" unless the input says so; no links; the privacy note repeated |
| `film-story` | a 7-shot vertical sci-fi micro-film: per shot an image prompt, a motion prompt and a narrator line | shot count; word counts per field; no faces, hands or writing in image prompts (small image models draw them badly); one slow movement per shot; not too close to ideas already used |

## Measured (GTX 1080 Ti, 11 GB, December 2026)
| Skill | Model | Runs | First try | Passed | Avg time | Read by a human |
|---|---|---|---|---|---|---|
| publish-pack | a 12B Gemma build | 4 | 50% | 100% | 29 s | good drafts; 3 of 4 needed one fact made more exact by hand |
| film-story | a 12B Gemma build | 6 | 67% | 100% | 39 s | passes the checks, but the stories repeat one idea and end weakly; not used |

Passing the checks means the format and the numbers are right. It does not mean the text is good. Models that fit in 8-11 GB write well-checked short texts; they don't replace a frontier model for planning, judgement or long tasks.

## Example run (illustrative)
```text
PASS publish-pack gemma3:12b kokoro-free-voice.json tries=3 31.4s -> runs/20261204-..._publish-pack_kokoro-free-voice.json
   try 1: the number 100 is not in the script or its sources; remove it
   try 2: remove the phrase 'game-changer'
```

## Running it as a sandboxed agent on Windows
We also run an agent framework on a second PC under its own Windows user, with OS-level write denies, a loopback-only gateway and the model reached through a reverse SSH tunnel. The pattern, with scripts, is in [hardening/](hardening/).
