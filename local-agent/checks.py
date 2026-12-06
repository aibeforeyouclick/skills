"""Code checks for each skill. Each returns a list of problems, written so the model can fix them. Empty list = pass."""
import json, re

BANNED_PACK = re.compile(r"\b(game[- ]?chang\w*|revolutioni\w*|mind[- ]?blow\w*|insane|you won't believe|unleash|must[- ]have|"
                         r"comment .{1,20} (to|for) (get|the link)|made with|passive income|get rich)\b", re.I)
BAD_STILL = re.compile(r"\b(close-?up of (a |the |his |her )?(\w+ )?(face|hand)s?|portrait|smiling|fingers|text|letters?|sign(s|post)?|logo|writing|screen showing)\b", re.I)
BAD_MOTION = re.compile(r"\b(explo\w+|runs?|running|fight\w*|whip pan|spins? fast|rapid\w*)\b", re.I)
NUM_WORDS = dict(zip("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(), range(20)))
TENS = dict(zip("twenty thirty forty fifty sixty seventy eighty ninety".split(), range(20, 100, 10)))


def words(s): return re.findall(r"[A-Za-z0-9'’-]+", str(s))


def numbers(text):
    """All numbers in a text, digits or English words, as ints/floats."""
    out = {float(x.replace(",", "")) for x in re.findall(r"\d[\d,]*(?:\.\d+)?", text)}
    cur = None
    for w in re.findall(r"[a-z]+", text.lower()) + ["."]:
        if w in TENS: cur = (cur or 0) + TENS[w]
        elif w in NUM_WORDS: cur = (cur or 0) + NUM_WORDS[w]
        elif w == "hundred" and cur: cur *= 100
        elif w == "thousand" and cur: cur *= 1000
        elif w == "and" and cur and cur >= 100: pass
        else:
            if cur is not None: out.add(float(cur))
            cur = None
    return out


def check_film_story(o, inp):
    p, sc = [], o.get("scenes", [])
    n = inp.get("shots", 7)
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+){1,3}", o.get("slug", "")): p.append("slug must be 2 to 4 lowercase words joined by hyphens")
    if len(sc) != n: p.append(f"there must be exactly {n} scenes, you wrote {len(sc)}")
    ids = [s.get("id", "") for s in sc]
    if len(set(ids)) != len(ids) or any(not re.fullmatch(r"[a-z]{3,12}", i) for i in ids): p.append("every scene id must be a different single lowercase word of 3 to 12 letters")
    for i, s in enumerate(sc, 1):
        for k, lo, hi in (("still", 14, 45), ("motion", 8, 35), ("vo", 2, 20)):
            c = len(words(s.get(k, "")))
            if not lo <= c <= hi: p.append(f"scene {i}: '{k}' has {c} words, it must have {lo} to {hi}")
        m = BAD_STILL.search(s.get("still", ""))
        if m: p.append(f"scene {i}: 'still' asks for '{m.group(0)}', which the image model draws badly; show places, objects or a distant silhouette")
        m = BAD_MOTION.search(s.get("motion", ""))
        if m: p.append(f"scene {i}: 'motion' uses '{m.group(0)}', too much movement; use one slow movement")
    total = sum(len(words(s.get("vo", ""))) for s in sc)
    if not 45 <= total <= 85: p.append(f"all 'vo' lines together have {total} words, they must have 45 to 85")
    if sc and len(words(sc[0].get("vo", ""))) > 12: p.append("the first 'vo' line must have at most 12 words")
    stop = set("the a an of and to in is it on at for with from that this his her their our we i you was were are be has have had but not no one all by as".split())
    mine = {w.lower() for s in sc for w in words(s.get("vo", "")) if w.lower() not in stop and len(w) > 3}
    for old in inp.get("used_ideas", []):
        theirs = {w.lower() for w in words(old) if w.lower() not in stop and len(w) > 3}
        if len(theirs) >= 4 and len(mine & theirs) / len(theirs) > 0.5: p.append(f"the story is too close to a used idea: '{old}'. Invent a different one")
    return p


def check_publish_pack(o, inp):
    p = []
    t = o.get("youtube_title", "")
    if not 20 <= len(t) <= 100: p.append(f"youtube_title has {len(t)} characters, it must have 20 to 100")
    if t.isupper() or sum(w.isupper() and len(w) > 3 for w in words(t)) > 1: p.append("youtube_title must not shout in capital letters")
    d = o.get("youtube_description", "")
    if not 30 <= len(words(d)) <= 150: p.append(f"youtube_description has {len(words(d))} words, it must have 30 to 150")
    for k in ("youtube_description", "instagram_caption", "facebook_caption"):  # channel policy: no AI disclaimer line unless the input asks for one
        if inp.get("ai_line") and inp["ai_line"].lower() not in o.get(k, "").lower(): p.append(f"{k} must contain this exact sentence: {inp['ai_line']}")
        if not inp.get("ai_line") and re.search(r"AI-generated|made with AI|created with AI", o.get(k, ""), re.I): p.append(f"{k} must not have an AI disclaimer line (channel policy)")
    if inp.get("privacy"):
        key = [w.lower() for w in words(inp["privacy"]) if len(w) > 4]
        for k in ("youtube_description", "instagram_caption", "facebook_caption"):
            if sum(w in o.get(k, "").lower() for w in key) < max(1, len(key) // 2): p.append(f"{k} must repeat the privacy note: {inp['privacy']}")
    h = o.get("hashtags", [])
    if not 3 <= len(h) <= 5 or any(not re.fullmatch(r"#[A-Za-z0-9]+", x) for x in h): p.append("hashtags must be 3 to 5 items, each like #Word without spaces")
    if not o.get("pinned_question", "").strip().endswith("?"): p.append("pinned_question must be one question that ends with ?")
    if not 8 <= len(words(o.get("instagram_caption", ""))) <= 110: p.append("instagram_caption must have 8 to 110 words")
    text = " ".join(str(o.get(k, "")) for k in ("youtube_title", "youtube_description", "instagram_caption", "facebook_caption", "pinned_question"))
    src = numbers(json.dumps(inp, ensure_ascii=False))
    for x in sorted(numbers(text) - src - {0.0, 1.0, 2.0}): p.append(f"the number {x:g} is not in the script or its sources; remove it")
    m = BANNED_PACK.search(text)
    if m: p.append(f"remove the phrase '{m.group(0)}'")
    if re.search(r"\b(we|i) (tested|tried|paid|bought|used)\b", text, re.I) and not inp.get("we_tested"): p.append("do not say we tested, tried, paid for or used the product; the script only read its pages")
    if re.search(r"https?://", text): p.append("do not write links; a person adds the sources")
    return p
