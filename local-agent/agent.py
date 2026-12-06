"""Local agents: one skill folder + one local model (Ollama on 127.0.0.1) + checks in code. No cloud, no keys, no packages.

    python -I agent.py run   <skill> <input.json> [--model NAME] [--tries 3] [--temp 0.8]
    python -I agent.py test  <skill> [--model NAME] [--repeat N]     every file in skills/<skill>/inputs
    python -I agent.py score                                         pass rate per skill and model

A skill folder holds SKILL.md (instructions), schema.json (shape of the answer), lessons.txt (what we learned, always read),
inputs/ (test cases). The model only writes JSON text: it has no tools, no files and no network. The code checks the answer,
and sends the list of problems back to the model until the answer passes or the tries run out.
"""
import argparse, json, os, sys, time, urllib.error, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import checks

OLLAMA = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")
RUNS = Path(os.environ.get("LOCAL_AGENT_RUNS", str(HERE / "runs")))
DEFAULT_MODEL = os.environ.get("LOCAL_AGENT_MODEL", "gemma3:12b")


def load_skill(name):
    d = HERE / "skills" / name
    text = (d / "SKILL.md").read_text(encoding="utf-8")
    meta = {}
    if text.startswith("---"):
        head, text = text[3:].split("\n---", 1)
        meta = {k.strip(): v.strip() for k, v in (l.split(":", 1) for l in head.strip().splitlines() if ":" in l)}
    lessons = d / "lessons.txt"
    if lessons.exists():
        text += "\n\n# Lessons from earlier runs (follow them)\n" + lessons.read_text(encoding="utf-8")
    return meta, text.strip(), json.loads((d / "schema.json").read_text(encoding="utf-8"))


def chat(model, messages, schema, temp, keep="5m"):
    body = {"model": model, "messages": messages, "stream": False, "format": schema, "think": False, "keep_alive": keep,
            "options": {"temperature": temp, "num_ctx": 8192, "num_predict": 3000}}
    for i in range(5):  # Ollama's CUDA runner sometimes dies while loading on older GPUs, then loads fine
        req = urllib.request.Request(OLLAMA + "/api/chat", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=900) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            msg = e.read()[:200].decode("utf-8", "replace")
            if "think" in msg and "think" in body:
                del body["think"]; continue
            if e.code != 500 or i == 4:
                raise RuntimeError(f"{e.code} {msg}")
            time.sleep(8 * (i + 1))


def run(skill, input_path, model=None, tries=3, temp=None, quiet=False):
    meta, system, schema = load_skill(skill)
    model = model or meta.get("model") or DEFAULT_MODEL
    temp = float(temp if temp is not None else meta.get("temperature", 0.7))
    data = json.loads(Path(input_path).read_text(encoding="utf-8-sig"))
    check = getattr(checks, "check_" + skill.replace("-", "_"))
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": json.dumps(data, ensure_ascii=False, indent=1)}]
    t0, history, out, tokens = time.time(), [], None, 0
    for n in range(1, tries + 1):
        r = chat(model, msgs, schema, temp)
        raw = r["message"]["content"]; tokens += r.get("eval_count", 0)
        try:
            out = json.loads(raw); problems = check(out, data)
        except json.JSONDecodeError as e:
            out, problems = None, [f"the answer is not valid JSON ({e})"]
        history.append(problems)
        if not problems:
            break
        msgs = msgs[:2] + [{"role": "assistant", "content": raw},
                           {"role": "user", "content": "Your answer has these problems:\n- " + "\n- ".join(problems) +
                            "\nFix only these and return the full corrected JSON."}]
    rec = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "skill": skill, "model": model, "input": Path(input_path).name,
           "ok": not history[-1], "first_try": not history[0], "tries": len(history), "seconds": round(time.time() - t0, 1),
           "tokens": tokens, "problems": history}
    RUNS.mkdir(parents=True, exist_ok=True)
    stem = f"{time.strftime('%Y%m%d-%H%M%S')}_{skill}_{Path(input_path).stem}"
    (RUNS / f"{stem}.json").write_text(json.dumps({"run": rec, "output": out}, ensure_ascii=False, indent=1), encoding="utf-8")
    rec["file"] = stem + ".json"
    with open(RUNS / "runs.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    if not quiet:
        print(f"{'PASS' if rec['ok'] else 'FAIL'} {skill} {model} {rec['input']} tries={rec['tries']} {rec['seconds']}s -> {RUNS / rec['file']}", flush=True)
        for i, p in enumerate(history, 1):
            for x in p: print(f"   try {i}: {x}", flush=True)
    return rec, out


def score():
    rows = {}
    for l in (RUNS / "runs.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(l); rows.setdefault((r["skill"], r["model"]), []).append(r)
    print(f"{'skill':14} {'model':34} runs  first-try  passed  avg s")
    for (s, m), rs in sorted(rows.items()):
        n = len(rs)
        print(f"{s:14} {m:34} {n:4}  {sum(r['first_try'] for r in rs) / n:8.0%}  {sum(r['ok'] for r in rs) / n:6.0%}  {sum(r['seconds'] for r in rs) / n:5.0f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    for c in ("run", "test"):
        p = sp.add_parser(c); p.add_argument("skill")
        if c == "run": p.add_argument("input")
        else: p.add_argument("--repeat", type=int, default=1)
        p.add_argument("--model"); p.add_argument("--tries", type=int, default=3); p.add_argument("--temp", type=float)
    sp.add_parser("score")
    a = ap.parse_args()
    if a.cmd == "score": score()
    elif a.cmd == "run": sys.exit(0 if run(a.skill, a.input, a.model, a.tries, a.temp)[0]["ok"] else 1)
    else:
        rs = [run(a.skill, p, a.model, a.tries, a.temp)[0] for _ in range(a.repeat) for p in sorted((HERE / "skills" / a.skill / "inputs").glob("*.json"))]
        print(f"{sum(r['ok'] for r in rs)}/{len(rs)} passed, {sum(r['first_try'] for r in rs)}/{len(rs)} on the first try")
