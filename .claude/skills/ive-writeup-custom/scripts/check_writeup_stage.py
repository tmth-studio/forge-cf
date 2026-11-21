#!/usr/bin/env python3
"""Stage check for a venture write-up (VA-201, RD-103, Head of R&D, 18 November 2026).

    python3 check_writeup_stage.py <writeup.md>

A write-up claims only what its stage's record holds. Exit 0 if the file
has its stage line, the opening sentence, every part its stage needs, no
claim its stage forbids, and stays inside its word limit. Exit 1 otherwise,
one line per fault.

The full stage (after C10) is a pyramid (VA-201 amendment 3, Tom, 18 November
2026: "using pyramid principle vs essentially just working out way through
the requirements"; "the question is: can this venture achieve its investment
case"). It replaces the requirement order of amendment 1. The shape:

  # headline: the answer, 25 words or fewer, with a verdict word
  situation: routine-today ("Today, ..."), how-many (with a source),
             costs-them, left-out
  trouble:   why the cost stays inside today's routine
  question:  "Can [venture] achieve its investment case: [aim] (source: PCO brief, [date])?"
  answer:    Yes / No / Only if; "We've invented an alternative: ..."; the aim
             figure with reaches / falls short / clears; what decides it
  ## three key lines, each a sentence, in this order:
     1 customers switch:        new-routine analogy cost-removed want use pay
     2 it earns enough:         cost-floor pass how-big decides
     3 the position holds:      partners suppliers resource switching
  ## What we do not know yet:   unknown, next

Each paragraph carries a hidden tag, <!-- part: name -->, so the prose needs
no run-in labels. The prose is also read for AI tells (Matt Lerner's style
guide and the list in .scripts/check-voice.py) and for dashes.

The gate 3 memo, after architecting (VA-201 amendment 4, Tom, 18 November
2026: "we need something for after architecting, where all ventures are stuck
now. question is: is it worth gathering more data"). Stage name "gate3". It
answers one question for Tom as investor, "What should we do with [venture]
now?", with one of four answers: build, gather evidence (or "find out"),
redesign or stop. Stop is allowed; Tom decides. The shape:

  # headline: the recommendation, 25 words or fewer
  situation:    routine-today ("Today, ..."), design ("We've invented an
                alternative: ..." with the design's result in numbers)
  complication: the result rests on what we do not know yet
  question:     "What should we do with [venture] now ... (source: PCO brief, [date])?"
  answer:       opens with the recommendation, the same one as the headline,
                and repeats the aim's figure
  ## two to four key lines, each a reason in one sentence, never a step of
     analysis; under them: decides, others, test, changes
  ## What we do not know yet:   unknown, next (who decides)

The proof stays in the design record, so no theory is required. The voice,
dash and label rules of the full stage apply.
"""
import re
import sys

# gate3 (after architecting) comes before full (gate 4, into build). VA-201 amendment 4.
ORDER = ["concept", "pco", "r1", "f1", "gate3", "full"]

PARTS = {
    "concept": ["The trouble:", "The idea", "What we do not know yet:", "Next step:"],
    "pco": ["How many:", "What it costs them:", "Left out:"],
    "r1": ["The cost floor:", "Does it pass:"],
    "f1": ["One transaction:", "How big:", "What decides it:"],
    "full": ["Why it lasts"],
    "gate3": [],
}

# The full stage is a pyramid (VA-201 amendment 3, 18 November 2026). Hidden tags name each part.
SITUATION = ["routine-today", "how-many", "costs-them", "left-out"]
KEY_PARTS = [
    ["new-routine", "analogy", "cost-removed", "want", "use", "pay"],   # 1 customers switch
    ["cost-floor", "pass", "how-big", "decides"],                      # 2 it earns enough
    ["partners", "suppliers", "resource", "switching"],                # 3 the position holds
]
CLOSE_PARTS = ["unknown", "next"]
ALL_TAGS = SITUATION + ["trouble", "question", "answer"] + sum(KEY_PARTS, []) + CLOSE_PARTS
# Parts that must hold a number.
FULL_COUNTED = ["routine-today", "how-many", "costs-them", "question", "answer",
                "cost-removed", "pay", "how-big", "decides", "switching"]
CLOSE_HEADING = "What we do not know yet"
# The old run-in labels of amendment 1. A paragraph may not open with one (Lerner: start with the point).
OLD_LABELS = [
    "The routine today:", "How many:", "What it costs them:", "Left out:", "Our aim:",
    "The new routine:", "What it is like:", "The cost it removes:", "The cost floor:",
    "Does it pass:", "How big:", "What decides it:", "No adoption blocks:", "Want:", "Use:",
    "How they pay:", "Why it lasts:", "Partners:", "Suppliers:", "The key resource:",
    "Switching cost:", "Against the aim:", "Next step:",
]
# The gate 3 memo (VA-201 amendment 4, 18 November 2026).
G3_SITUATION = ["routine-today", "design"]
G3_KEY = ["decides", "others", "test", "changes"]
G3_CLOSE = ["unknown", "next"]
G3_TAGS = G3_SITUATION + ["complication", "question", "answer"] + G3_KEY + G3_CLOSE
G3_COUNTED = ["routine-today", "design", "question", "answer", "decides", "others", "test"]
# The four answers. "Find out" is the plain form of "gather evidence".
RECO = {"build": "build", "gather evidence": "gather evidence", "find out": "gather evidence",
        "redesign": "redesign", "stop": "stop"}
RECO_RE = re.compile(r"\b(gather evidence|find out|redesign|build|stop)\b", re.IGNORECASE)
# A key line that names a step of the work, not a reason (Minto: reasons, never analysis steps).
STEP_RE = re.compile(r"^(?:assess|analy[sz]e|review|consider|examine|evaluate|look at|check|model|calculate|map|identify|"
                     r"step \d|first,|next,|then,|finally,)|\banalysis\b", re.IGNORECASE)
COST_RE = re.compile(r"\d[\d,.]*\s*(?:hours?|days?|weeks?)\b|£\s?\d", re.IGNORECASE)
VERDICT_RE = re.compile(r"\b(reach(?:es)?|falls? short|clears?|only if)\b", re.IGNORECASE)
TAG_RE = re.compile(r"<!--\s*part:\s*([a-z-]+)\s*-->")
THEORY_RE = re.compile(r"\(theory:\s*[^)]*\d{4}\)")


def figures(text):
    """Numbers in a passage, commas dropped, years 1900-2099 left out."""
    out = set()
    for n in re.findall(r"\d[\d,]*(?:\.\d+)?", text):
        n = n.replace(",", "")
        if re.fullmatch(r"(19|20)\d\d", n):
            continue
        out.add(n)
    return out


REACH_RE = re.compile(r"\b(reach(?:es)?|clears?|meets?|falls? short|short of|misses|does not reach|below|above)\b", re.IGNORECASE)


def part_at(body, part):
    """Position of a part label at the start of a line (bold or plain), or -1."""
    m = re.search(r"(?m)^[\s>*-]*" + re.escape(part), body)
    return m.start() if m else -1

# Claims a stage may not make, as (label, pattern). Each holds until the stage named.
FORBIDDEN = [
    ("'we've invented' before r1", r"we(?:'|’)ve invented|we have invented", "r1"),
    # A loss in pounds is allowed before r1; a price is not. A price is a fee, or a sum someone is charged or pays the venture.
    ("a price or fee before r1", r"\bfees?\b|\b(?:price|priced|charges?|charged|pays?|paid)\s+(?:of\s+|is\s+|at\s+|us\s+)?(?:about\s+|around\s+)?£\s?[\d.,]+", "r1"),
    ("a margin before r1", r"\bmargin\b", "r1"),
    ("a cost floor before r1", r"cost floor", "r1"),
    ("revenue before r1", r"\brevenue\b|could earn|a year in fees", "r1"),
    # gate3 reads the record through R10, so it may name why the position lasts (VA-201 amendment 4).
    ("why it lasts before gate3", r"why it lasts|hard to copy|switching cost|\bmoat\b", "gate3"),
]

LIMIT = {"concept": 200, "pco": 300, "r1": 500, "f1": 500, "gate3": 500, "full": None}


def check(text):
    faults = []
    lines = text.splitlines()
    first = lines[0].strip() if lines else ""
    m = re.match(r"STAGE:\s*(concept|pco|r1|f1|gate3|full)\s*·\s*record:\s*\S.*·\s*\d{4}-\d{2}-\d{2}|STAGE:\s*(concept|pco|r1|f1|gate3|full)\s*·\s*record:\s*\S.*·\s*\d{1,2} \w+ \d{4}", first)
    if not m:
        return ["first line is not 'STAGE: [stage] · record: [file] · [date]'"]
    stage = m.group(1) or m.group(2)
    level = ORDER.index(stage)
    body = "\n".join(lines[1:])

    if not re.search(r"(?m)^\s*Today,\s", body):
        faults.append("no opening sentence starting 'Today,'")

    if stage in ("concept", "pco"):
        if "We think there may be a better way" not in body or "Nothing has been designed yet" not in body:
            faults.append(f"{stage}: second sentence is not 'We think there may be a better way: … Nothing has been designed yet.'")
    else:
        if not re.search(r"We(?:'|’)ve invented an alternative:", body):
            faults.append(f"{stage}: second sentence is not 'We've invented an alternative: …'")

    if stage == "full":
        faults += check_full(body)
    elif stage == "gate3":
        faults += check_gate3(body)
    else:
        for s in ORDER[: level + 1]:
            for part in PARTS[s]:
                if part not in body:
                    faults.append(f"{stage}: missing part «{part}»")

    if stage in ("concept", "pco"):
        idx = body.find("What we do not know yet:")
        if idx >= 0:
            after = body[idx + len("What we do not know yet:"):]
            nxt = after.find("Next step:")
            block = after[: nxt if nxt >= 0 else len(after)]
            if not re.search(r"\w", block):
                faults.append(f"{stage}: 'What we do not know yet' is empty")

    if stage == "pco":
        idx = body.find("How many:")
        # Only the "How many" paragraph counts: a source in the next part does not (probe found, RD-103).
        seg = re.split(r"\n\s*\n", body[idx:], maxsplit=1)[0] if idx >= 0 else ""
        if idx >= 0 and "source" not in seg.lower():
            faults.append(f"{stage}: 'How many' gives no source")

    for label, pat, until in FORBIDDEN:
        if level < ORDER.index(until):
            hit = re.search(pat, body, flags=re.IGNORECASE)
            if hit:
                faults.append(f"{stage}: {label} — «{hit.group(0)}»")

    # Hidden part tags are not words the reader sees (VA-201 amendment 4).
    words = len(re.findall(r"\b[\w£'’.-]+\b", TAG_RE.sub("", body)))
    if LIMIT[stage] and words > LIMIT[stage]:
        faults.append(f"{stage}: {words} words, limit {LIMIT[stage]}")

    return faults


def voice_tells():
    """The AI-tells list from .scripts/check-voice.py, without its markdown rule."""
    import importlib.util
    import pathlib
    here = pathlib.Path(__file__).resolve()
    for root in list(here.parents) + list(pathlib.Path.cwd().resolve().parents) + [pathlib.Path.cwd().resolve()]:
        f = root / ".scripts" / "check-voice.py"
        if f.exists():
            spec = importlib.util.spec_from_file_location("check_voice", f)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return {k: v for k, v in mod.TELLS.items() if "markdown" not in v}
    return None


def check_full(body):
    faults = []
    tags = [(m.group(1), m.start(), m.end()) for m in TAG_RE.finditer(body)]
    heads = [(m.start(), len(m.group(1)), m.group(2).strip()) for m in re.finditer(r"(?m)^(#{1,6}) (.+)$", body)]
    stops = sorted([s for _, s, _ in tags] + [h[0] for h in heads] + [len(body)])

    def para(end):
        nxt = min(s for s in stops if s >= end)
        return body[end:nxt].strip()

    pos, text = {}, {}
    for name, s, e in tags:
        if name not in ALL_TAGS:
            faults.append(f"full: unknown part tag «{name}»")
            continue
        if name in pos:
            faults.append(f"full: part «{name}» is tagged twice")
            continue
        pos[name], text[name] = s, para(e)
    for name in ALL_TAGS:
        if name not in pos:
            faults.append(f"full: missing part «{name}» — tag it <!-- part: {name} -->")
    get = lambda n: text.get(n, "")
    at = lambda n: pos.get(n, -1)

    # C1 headline
    h1 = [h for h in heads if h[1] == 1]
    first_tag = min(pos.values()) if pos else len(body)
    if len(h1) != 1 or h1[0][0] > first_tag:
        faults.append("full: no single '# ' headline before the first part — state the answer first")
        headline = ""
    else:
        headline = h1[0][2]
        n = len(headline.split())
        if n > 25:
            faults.append(f"full: headline has {n} words, limit 25")
        if not VERDICT_RE.search(headline):
            faults.append("full: headline gives no verdict — write 'reaches', 'falls short', 'clears' or 'only if'")

    # C2 situation before the question, with a source for the count
    q = at("question")
    for p in SITUATION + ["trouble"]:
        if at(p) >= 0 and q >= 0 and at(p) > q:
            faults.append(f"full: out of order — «{p}» comes after the question")
    if at("routine-today") >= 0 and not get("routine-today").startswith("Today,"):
        faults.append("full: «routine-today» does not start 'Today,'")
    if at("how-many") >= 0 and "source" not in get("how-many").lower():
        faults.append("full: «how-many» gives no source")
    # C3 trouble after the situation
    if at("trouble") >= 0 and any(at(p) > at("trouble") for p in SITUATION):
        faults.append("full: out of order — «trouble» comes before the situation ends")

    # C4 the question is the investment case
    qt = get("question")
    if at("question") >= 0:
        if "investment case" not in qt.lower():
            faults.append("full: the question does not ask whether the venture can achieve its investment case")
        if not re.search(r"\bPCO\b", qt):
            faults.append("full: the question does not give the PCO brief as the aim's source")
        if not qt.rstrip().endswith("?") and not qt.rstrip().endswith("?)"):
            faults.append("full: the question is not a question")

    # C5 the answer, before the key lines
    h2 = [h for h in heads if h[1] == 2]
    keys = [h for h in h2 if not h[2].startswith(CLOSE_HEADING)]
    close = [h for h in h2 if h[2].startswith(CLOSE_HEADING)]
    at_ = get("answer")
    if at("answer") >= 0:
        if q >= 0 and at("answer") < q:
            faults.append("full: out of order — the answer comes before the question")
        if keys and at("answer") > keys[0][0]:
            faults.append("full: the answer comes after the first key line — put it above them")
        if not re.match(r"(Yes|No|Only if)\b", at_):
            faults.append("full: the answer does not open 'Yes', 'No' or 'Only if'")
        if not re.search(r"We(?:'|’)ve invented an alternative:", at_):
            faults.append("full: the answer does not say 'We've invented an alternative: …'")
        if not (figures(qt) & figures(at_)):
            faults.append("full: the answer does not repeat the aim's figure from the question")
        if headline and not (figures(qt) & figures(headline)):
            faults.append("full: the headline does not repeat the aim's figure from the question")
        if not REACH_RE.search(at_):
            faults.append("full: the answer does not say whether the form reaches the aim")
        if not re.search(r"\bdecides?\b[^.]*\d", at_):
            faults.append("full: the answer does not say what decides it and at what figure it stops working")

    # C6 exactly three key lines, each a sentence that asserts something
    if len(keys) != 3:
        faults.append(f"full: {len(keys)} key lines ('## '), need exactly 3")
    labels = {l.rstrip(":").lower() for l in OLD_LABELS} | {"why it lasts", "the economics", "economics", "adoption"}
    for _, _, k in keys:
        words = len(k.split())
        if k.rstrip(":.").lower() in labels or k.endswith(":"):
            faults.append(f"full: key line «{k}» is a label — write the point as a sentence")
        elif words < 6 or words > 25:
            faults.append(f"full: key line «{k}» has {words} words — write one sentence of 6 to 25")
        if re.search(r"^There (?:is|are)\b|\b(?:three|several|some) (?:reasons|factors|things)\b", k, re.IGNORECASE):
            faults.append(f"full: key line «{k}» says nothing — state the point itself")

    # C7 each part under its key line
    bounds = [k[0] for k in keys[:3]] + [close[0][0] if close else len(body)]
    if len(keys) >= 3:
        for i, group in enumerate(KEY_PARTS):
            for p in group:
                if at(p) >= 0 and not (bounds[i] < at(p) < bounds[i + 1]):
                    faults.append(f"full: «{p}» is not under key line {i + 1}")

    # C8 counted parts hold a number; C9 the cost removed names the step
    for p in FULL_COUNTED:
        if at(p) >= 0 and not re.search(r"\d", get(p)):
            faults.append(f"full: «{p}» holds no number")
    if at("cost-removed") >= 0 and not re.search(r"\bno longer\b", get("cost-removed"), re.IGNORECASE):
        faults.append("full: «cost-removed» does not name the step that no longer happens — write '… no longer …'")

    # C10 each key line's group cites a theory
    if len(keys) >= 3:
        for i in range(3):
            if not THEORY_RE.search(body[bounds[i]:bounds[i + 1]]):
                faults.append(f"full: no theory cited under key line {i + 1} — write '(theory: Name, year)'")

    # C14 the close comes last
    if not close:
        faults.append(f"full: no '## {CLOSE_HEADING}' after the key lines")
    else:
        if keys and close[0][0] < keys[-1][0]:
            faults.append(f"full: '## {CLOSE_HEADING}' comes before a key line")
        for p in CLOSE_PARTS:
            if at(p) >= 0 and at(p) < close[0][0]:
                faults.append(f"full: «{p}» is not under '## {CLOSE_HEADING}'")
        if at("unknown") >= 0 and not re.search(r"\w", get("unknown")):
            faults.append("full: «unknown» is empty")

    # prose for the voice clauses: tags and headings' hashes out
    prose = TAG_RE.sub("", body)
    prose = re.sub(r"(?m)^#{1,6} ", "", prose)
    # C11 AI tells and Lerner's rules
    tells = voice_tells()
    if tells is None:
        faults.append("full: cannot find .scripts/check-voice.py for the AI-tells check")
    else:
        for pat, why in tells.items():
            hit = re.search(pat, prose, flags=re.IGNORECASE | re.MULTILINE)
            if hit:
                faults.append(f"full: AI tell — {why} — «{hit.group(0).strip()}»")
    # C12 no dashes as punctuation (Lerner)
    for hit in re.finditer(r".{0,30}[—–].{0,30}", prose):
        faults.append(f"full: dash in the prose — «{hit.group(0).strip()}» — use a full stop or a comma")
    # C13 no run-in labels at the start of a paragraph
    for para_ in re.split(r"\n\s*\n", prose):
        p0 = para_.strip()
        lab = next((l for l in OLD_LABELS if p0.startswith(l)), None)
        if lab or re.match(r"\*\*[^*]+:\*\*", p0):
            faults.append(f"full: paragraph opens with a label «{lab or p0[:30]}» — start with the point")
    return faults


def voice_faults(body, stage):
    """C11 to C13 of the full stage, for any stage that uses them."""
    faults = []
    prose = TAG_RE.sub("", body)
    prose = re.sub(r"(?m)^#{1,6} ", "", prose)
    tells = voice_tells()
    if tells is None:
        faults.append(f"{stage}: cannot find .scripts/check-voice.py for the AI-tells check")
    else:
        for pat, why in tells.items():
            hit = re.search(pat, prose, flags=re.IGNORECASE | re.MULTILINE)
            if hit:
                faults.append(f"{stage}: AI tell — {why} — «{hit.group(0).strip()}»")
    for hit in re.finditer(r".{0,30}[—–].{0,30}", prose):
        faults.append(f"{stage}: dash in the prose — «{hit.group(0).strip()}» — use a full stop or a comma")
    for para_ in re.split(r"\n\s*\n", prose):
        p0 = para_.strip()
        lab = next((l for l in OLD_LABELS if p0.startswith(l)), None)
        if lab or re.match(r"\*\*[^*]+:\*\*", p0):
            faults.append(f"{stage}: paragraph opens with a label «{lab or p0[:30]}» — start with the point")
    return faults


def reco(text):
    """The recommendation a passage gives first, as one of the four answers, or None."""
    m = RECO_RE.search(text)
    return RECO[m.group(1).lower()] if m else None


def check_gate3(body):
    """The gate 3 memo after architecting (VA-201 amendment 4, 18 November 2026)."""
    faults = []
    tags = [(m.group(1), m.start(), m.end()) for m in TAG_RE.finditer(body)]
    heads = [(m.start(), len(m.group(1)), m.group(2).strip()) for m in re.finditer(r"(?m)^(#{1,6}) (.+)$", body)]
    stops = sorted([s for _, s, _ in tags] + [h[0] for h in heads] + [len(body)])

    def para(end):
        nxt = min(s for s in stops if s >= end)
        return body[end:nxt].strip()

    pos, text = {}, {}
    for name, s, e in tags:
        if name not in G3_TAGS:
            faults.append(f"gate3: unknown part tag «{name}»")
            continue
        if name in pos:
            faults.append(f"gate3: part «{name}» is tagged twice")
            continue
        pos[name], text[name] = s, para(e)
    for name in G3_TAGS:
        if name not in pos:
            faults.append(f"gate3: missing part «{name}» — tag it <!-- part: {name} -->")
    get = lambda n: text.get(n, "")
    at = lambda n: pos.get(n, -1)

    # G1 headline: the recommendation, first
    h1 = [h for h in heads if h[1] == 1]
    first_tag = min(pos.values()) if pos else len(body)
    head_reco = None
    if len(h1) != 1 or h1[0][0] > first_tag:
        faults.append("gate3: no single '# ' headline before the first part — state the recommendation first")
    else:
        headline = h1[0][2]
        n = len(headline.split())
        if n > 25:
            faults.append(f"gate3: headline has {n} words, limit 25")
        head_reco = reco(headline)
        if not head_reco:
            faults.append("gate3: headline gives no recommendation — write build, gather evidence (or find out), redesign or stop")

    # G2 situation: today's routine, then the design and its result
    q = at("question")
    for p in G3_SITUATION + ["complication"]:
        if at(p) >= 0 and q >= 0 and at(p) > q:
            faults.append(f"gate3: out of order — «{p}» comes after the question")
    if at("routine-today") >= 0 and not get("routine-today").startswith("Today,"):
        faults.append("gate3: «routine-today» does not start 'Today,'")
    if at("design") >= 0 and not re.search(r"We(?:'|’)ve invented an alternative:", get("design")):
        faults.append("gate3: «design» does not say 'We've invented an alternative: …'")
    # G3 complication: after the situation, and it names what we do not know
    if at("complication") >= 0:
        if any(at(p) > at("complication") for p in G3_SITUATION):
            faults.append("gate3: out of order — «complication» comes before the situation ends")
        if not re.search(r"\b(?:do not know|don't know|unknown|not known)\b", get("complication"), re.IGNORECASE):
            faults.append("gate3: «complication» does not say what we do not know")

    # G4 the question
    qt = get("question")
    if at("question") >= 0:
        if not re.search(r"\bWhat should we do with\b.*\bnow\b", qt, re.IGNORECASE | re.DOTALL):
            faults.append("gate3: the question is not 'What should we do with [venture] now'")
        if not re.search(r"\bPCO\b", qt):
            faults.append("gate3: the question does not give the PCO brief as the aim's source")
        if not qt.rstrip().endswith("?") and not qt.rstrip().endswith("?)"):
            faults.append("gate3: the question is not a question")

    # G5 the answer: after the question, before the key lines, the headline's recommendation, the aim
    h2 = [h for h in heads if h[1] == 2]
    keys = [h for h in h2 if not h[2].startswith(CLOSE_HEADING)]
    close = [h for h in h2 if h[2].startswith(CLOSE_HEADING)]
    an = get("answer")
    if at("answer") >= 0:
        if q >= 0 and at("answer") < q:
            faults.append("gate3: out of order — the answer comes before the question")
        if keys and at("answer") > keys[0][0]:
            faults.append("gate3: the answer comes after the first key line — put it above them")
        m = re.match(r"(Build|Gather evidence|Find out|Redesign|Stop)\b", an)
        if not m:
            faults.append("gate3: the answer does not open with build, gather evidence, find out, redesign or stop")
        elif head_reco and RECO[m.group(1).lower()] != head_reco:
            faults.append(f"gate3: the answer opens «{m.group(1)}» but the headline recommends «{head_reco}»")
        if not (figures(qt) & figures(an)):
            faults.append("gate3: the answer does not repeat the aim's figure from the question")

    # G6 two to four key lines, each a reason in one sentence
    if not 2 <= len(keys) <= 4:
        faults.append(f"gate3: {len(keys)} key lines ('## '), need 2 to 4")
    labels = {l.rstrip(":").lower() for l in OLD_LABELS} | {"take-up", "the test", "other unknowns", "next steps", "recommendation"}
    for _, _, k in keys:
        words = len(k.split())
        if k.rstrip(":.").lower() in labels or k.endswith(":"):
            faults.append(f"gate3: key line «{k}» is a label — write the reason as a sentence")
        elif words < 6 or words > 25:
            faults.append(f"gate3: key line «{k}» has {words} words — write one sentence of 6 to 25")
        if re.search(r"^There (?:is|are)\b|\b(?:three|several|some) (?:reasons|factors|things)\b", k, re.IGNORECASE):
            faults.append(f"gate3: key line «{k}» says nothing — state the reason itself")
        if STEP_RE.search(k):
            faults.append(f"gate3: key line «{k}» is a step of analysis — state a reason for the recommendation")

    # G7 the key parts sit under the key lines, and each key line has a part
    if keys:
        lo, hi = keys[0][0], (close[0][0] if close else len(body))
        for p in G3_KEY:
            if at(p) >= 0 and not (lo < at(p) < hi):
                faults.append(f"gate3: «{p}» is not under a key line")
        bounds = [k[0] for k in keys] + [hi]
        for i in range(len(keys)):
            if not any(bounds[i] < at(p) < bounds[i + 1] for p in G3_KEY):
                faults.append(f"gate3: key line {i + 1} has no part under it")

    # G8 counted parts hold a number
    for p in G3_COUNTED:
        if at(p) >= 0 and not re.search(r"\d", get(p)):
            faults.append(f"gate3: «{p}» holds no number")
    # G9 the test gives its cost in time or money
    if at("test") >= 0 and not COST_RE.search(get("test")):
        faults.append("gate3: «test» does not give its cost in hours, days, weeks or pounds")
    # G10 what each result would change
    if at("changes") >= 0:
        ch = get("changes")
        if len(re.findall(r"\bif\b", ch, re.IGNORECASE)) < 2 or not RECO_RE.search(ch):
            faults.append("gate3: «changes» does not say what each result would make us do — write 'If …, we … . If …, we …'")

    # G14 the close comes last, and names who decides
    if not close:
        faults.append(f"gate3: no '## {CLOSE_HEADING}' after the key lines")
    else:
        if keys and close[0][0] < keys[-1][0]:
            faults.append(f"gate3: '## {CLOSE_HEADING}' comes before a key line")
        for p in G3_CLOSE:
            if at(p) >= 0 and at(p) < close[0][0]:
                faults.append(f"gate3: «{p}» is not under '## {CLOSE_HEADING}'")
        if at("unknown") >= 0 and not re.search(r"\w", get("unknown")):
            faults.append("gate3: «unknown» is empty")
        if at("next") >= 0 and not re.search(r"\bTom decides\b", get("next")):
            faults.append("gate3: «next» does not say 'Tom decides' — the memo recommends, Tom decides")

    # G11 to G13 voice, dashes, labels
    faults += voice_faults(body, "gate3")
    return faults


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    text = open(sys.argv[1], encoding="utf-8").read()
    faults = check(text)
    for f in faults:
        print("FAIL", f)
    if not faults:
        print("PASS stage check")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
