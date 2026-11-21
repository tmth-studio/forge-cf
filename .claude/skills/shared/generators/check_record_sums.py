#!/usr/bin/env python3
"""Recalculate every printed result in a design record from the lines it is built on.

Landed 11 November 2026 by the Head of R&D: RD-082, RD-083, RD-086 (VA-193).

WHY THIS EXISTS. Calmly run 2, design record v3.4 (27 October 2026), was audited
on 11 November 2026. Three faults of one kind were found:
  - C7 said the £20 bank dispute fee was in the site's cost. The site's cost line
    was never changed. With the fee added the margin is 21.9 per cent, not 25.5.
  - The results printed at C8 to C10 and the close (-94.5%, -53.9%, -71.5%) do not
    follow from the cost figures printed beside them (-94.4%, -52.8%, -70.8%).
  - On a second venture (form ledger row 135) the C2 record named the customer's key cost
    (the KMC) but never gave it a figure, so the ceiling was not built from it.
In each case a figure was written by hand and never recalculated. `fit_margin.py`
computes the margin from a model file, but nothing tied the figures printed in the
record to any calculation. This script is that tie.

WHAT A RECORD WRITES. Four line forms, each on its own line (Markdown or HTML):

  COST LINE <name> · <item> £<a> + <item> £<b> + ... = £<total>
  SUM <label> · <expression> = <result>
  IN COST LINE <item> → <name>
  KMC TRACE <group> · KMC £<a> · residual £<b> · removed £<c> · own route: reachable £<y> | not reachable · let in: yes | no · basis: carried today · ceiling £<x>

An expression uses numbers, + - × ÷ * / ( ), and {name} for a cost line's total.
A result ends in % (the expression times 100) or is a plain or £ amount.

WHAT IT CHECKS. Exit 0 clean, 1 one or more lines refused, 2 the file cannot be read.
  C1  a cost line's items add to its total
  C2  one name, one total, inside one section
  S1  a SUM reproduces its printed result, to the precision printed
  S2  a {name} in a SUM resolves to a cost line in this section or an earlier one
  N1  an IN COST LINE claim names an item that the named cost line holds
  N2  a sentence that says a £ cost is in a row, a cost line or a floor carries an
      IN COST LINE claim in the same section
  V1  every percentage printed in a GATE VERDICT block, or on a line labelled
      all-worst, financial limb, customer return, fit line, stress line or margin,
      is the printed result of a SUM in the same section. A percentage next to the
      words bar, target, floor, threshold, required, share, rate, over, under or
      input is a figure the result is read against, and is not checked.
      "minus 94.5 per cent" is read as -94.5%.
  K1  KMC TRACE: removed = KMC - residual
  K2  KMC TRACE: ceiling is at most removed, and at most the own route less the
      residual where the route is reachable
  K3  KMC TRACE: the KMC is a cost line named "KMC <group>", with at least two
      items, whose total is the KMC printed

A section starts at a heading that names a challenge (C1 to C10, R1 to R10, PCO,
close). A later heading naming the challenge already open stays in that section,
and a challenge named only inside a file name does not start one (1.0.1). Names resolve in the section first, then in the nearest earlier section.

WHAT IT DOES NOT DO. It checks that the record's arithmetic is the record's
arithmetic. It cannot check that a figure is true of the world, or that every
cost the design incurs has been written down. A record with no figures passes
C, S, N and K and fails V only where a verdict line prints a percentage.

  G1  with --gate (every challenge record): the record prints a GATE VERDICT block and
      at least one SUM line, so a record with its figures only in prose cannot pass

Usage:
    python3 check_record_sums.py [--gate] <record.md | record.html>
"""
import html
import re
import sys

VERSION = "1.0.1 (18 November 2026)"

MINUS = "−"
SECTION_RE = re.compile(r"^\s*(?:#{1,3}\s+|<h[1-3][^>]*>)(.*)$", re.I)
FILE_RE = re.compile(r"`[^`]*`|\S+\.(?:ya?ml|md|html?|py|json|csv|xlsx)\b", re.I)
SECTION_KEY_RE = re.compile(r"\b(C\d{1,2}|R\d{1,2}|PCO|close)\b", re.I)
COST_RE = re.compile(r"^\s*COST LINE\s+(.+?)\s*·\s*(.+?)\s*=\s*£?\s*(-?[\d,]*\.?\d+)\s*$")
SUM_RE = re.compile(r"^\s*SUM\s+(.+?)\s*·\s*(.+)=\s*(£?\s*-?[\d,]*\.?\d+\s*%?)\s*$")
IN_RE = re.compile(r"^\s*IN COST LINE\s+(.+?)\s*(?:→|->)\s*(.+?)\s*$")
KMC_RE = re.compile(
    r"^\s*KMC TRACE\s+(.+?)\s*·\s*KMC\s*£\s*([\d,.]+)\s*·\s*residual\s*£\s*([\d,.]+)\s*·\s*removed\s*£\s*([\d,.]+)"
    r"\s*·\s*own route:\s*(reachable\s*£\s*([\d,.]+)|not reachable)\s*·.*?ceiling\s*£\s*([\d,.]+)\s*$")
ITEM_RE = re.compile(r"(.+?)\s*£\s*(-?[\d,]*\.?\d+)\s*$")
VERDICT_LABELS = ("all-worst", "financial limb", "customer return", "fit line", "stress line", "margin")
CLAIM_RE = re.compile(
    r"£\s*[\d,.]+[^.]*\b(?:is|are|now|was|sits|included|added|carried)\b[^.]{0,40}?"
    r"\b(?:in|into|inside|to)\s+the\s+[\w\s'’-]{0,30}?\b(?:row|cost line|cost floor|floor)\b", re.I)


def norm(text):
    text = text.replace(MINUS, "-").replace("–", "-").replace("\xa0", " ")
    text = re.sub(r"\bminus\s+(?=£?\d)", "-", text)       # "minus 94.5" is read as "-94.5"
    return re.sub(r"(\d)\s*per\s*cent", r"\1%", text)      # "94.5 per cent" is read as "94.5%"


def to_lines(raw, is_html):
    if is_html:
        raw = re.sub(r"(?i)<br\s*/?>|</(p|div|li|tr|h[1-6]|pre|td)>", "\n", raw)
        raw = re.sub(r"(?i)<(h[1-3])[^>]*>", lambda m: "\n## ", raw)
        raw = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    return [norm(line) for line in raw.splitlines()]


def num(s):
    return float(s.replace(",", "").replace("£", "").strip())


def decimals(s):
    s = s.replace(",", "").replace("£", "").replace("%", "").strip()
    return len(s.split(".")[1]) if "." in s else 0


def close_enough(value, printed):
    d = decimals(printed)
    return abs(value - num(printed.replace("%", ""))) <= 0.5 * 10 ** (-d) + 1e-9


class Record:
    def __init__(self, lines):
        self.sections = []          # list of [key, cost_lines{name: (items, total, lineno)}, sums, claims, kmcs, verdicts, prose]
        self.problems = []
        self._parse(lines)

    def _new(self, key):
        self.sections.append({"key": key, "cost": {}, "sums": [], "in": [], "kmc": [], "verdict": [], "prose": []})

    def _parse(self, lines):
        self._new("start")
        in_gate = False
        for n, line in enumerate(lines, 1):
            if line.strip().upper().startswith("GATE VERDICT"):
                in_gate = True
            elif not line.strip() or SECTION_RE.match(line):
                in_gate = False
            h = SECTION_RE.match(line)
            head = FILE_RE.sub(" ", h.group(1)) if h else ""
            if h and SECTION_KEY_RE.search(head):
                key = SECTION_KEY_RE.findall(head)[-1].upper()
                # RD-102 (18 Nov 2026): a later heading with the key already open stays in
                # that section, and a key inside a file name (fit-at-C1.yaml) is not a key.
                if key != self.sections[-1]["key"]:
                    self._new(key)
                continue
            sec = self.sections[-1]
            m = COST_RE.match(line)
            if m:
                name, body, total = m.group(1).strip(), m.group(2), num(m.group(3))
                items = []
                for part in re.split(r"\s\+\s", body):
                    im = ITEM_RE.match(part.strip())
                    if not im:
                        self.problems.append((n, "C1", f"cost line '{name}': item '{part.strip()}' has no £ amount"))
                        continue
                    items.append((im.group(1).strip().lower(), num(im.group(2))))
                if name in sec["cost"] and abs(sec["cost"][name][1] - total) > 1e-9:
                    self.problems.append((n, "C2", f"cost line '{name}' printed twice in section {sec['key']} with totals "
                                                   f"£{sec['cost'][name][1]} and £{total}"))
                sec["cost"][name] = (items, total, n)
                continue
            m = SUM_RE.match(line)
            if m:
                sec["sums"].append((n, m.group(1).strip(), m.group(2).strip(), m.group(3).strip()))
                continue
            m = IN_RE.match(line)
            if m:
                sec["in"].append((n, m.group(1).strip().lower(), m.group(2).strip()))
                continue
            if line.strip().startswith("KMC TRACE"):
                m = KMC_RE.match(line)
                if not m:
                    self.problems.append((n, "K1", "KMC TRACE line does not follow the printed form"))
                else:
                    sec["kmc"].append((n, m))
                continue
            low = line.strip().lower()
            if in_gate or any(low.startswith(lbl) or low.startswith("- " + lbl) for lbl in VERDICT_LABELS):
                sec["verdict"].append((n, line))
            sec["prose"].append((n, line))

    def resolve(self, idx, name):
        for i in range(idx, -1, -1):
            if name in self.sections[i]["cost"]:
                return self.sections[i]["cost"][name]
        return None

    def check(self):
        p = self.problems
        for idx, sec in enumerate(self.sections):
            for name, (items, total, n) in sec["cost"].items():
                s = sum(a for _, a in items)
                if items and abs(s - total) > 0.5 * 10 ** (-4) + 1e-9 and not close_enough(s, f"{total}"):
                    p.append((n, "C1", f"cost line '{name}': items add to £{s:.4f}, printed total £{total}"))
            results = set()
            for n, label, expr, printed in sec["sums"]:
                def sub(m):
                    got = self.resolve(idx, m.group(1).strip())
                    if got is None:
                        p.append((n, "S2", f"SUM '{label}': {{{m.group(1)}}} names no cost line in this or an earlier section"))
                        return "0"
                    return repr(got[1])
                e = re.sub(r"\{([^}]+)\}", sub, expr)
                e = e.replace("×", "*").replace("÷", "/").replace("£", "").replace(",", "")
                if re.search(r"[^\d.\s+\-*/()eE]", e):
                    p.append((n, "S1", f"SUM '{label}': expression has words or symbols the checker cannot read: '{expr}'"))
                    continue
                try:
                    value = eval(e, {"__builtins__": {}}, {})  # digits and operators only, checked above
                except Exception as exc:  # noqa: BLE001
                    p.append((n, "S1", f"SUM '{label}': expression does not evaluate ({exc})"))
                    continue
                if printed.endswith("%"):
                    value *= 100
                if not close_enough(value, printed):
                    p.append((n, "S1", f"SUM '{label}': recalculates to {value:.4f}, printed {printed}"))
                results.add(printed.replace(" ", ""))
            for n, item, name in sec["in"]:
                got = self.resolve(idx, name)
                if got is None:
                    p.append((n, "N1", f"IN COST LINE '{item}' → '{name}': no cost line of that name"))
                elif not any(item == i or item in i or i in item for i, _ in got[0]):
                    p.append((n, "N1", f"IN COST LINE '{item}' → '{name}': the cost line holds "
                                       f"{[i for i, _ in got[0]]}, not '{item}'"))
            for n, line in sec["prose"]:
                cm = CLAIM_RE.search(line)
                if cm and not sec["in"]:
                    p.append((n, "N2", f"text says a cost is in a row or cost line, with no IN COST LINE claim in "
                                       f"section {sec['key']}: '{' '.join(cm.group(0).split())[:140]}'"))
            for n, line in sec["verdict"]:
                for pm in re.finditer(r"-?\d[\d,]*\.?\d*\s*%", line):
                    pct = pm.group(0)
                    near = (line[max(0, pm.start() - 14):pm.start()] + " " + line[pm.end():pm.end() + 8]).lower()
                    if re.search(r"\b(bars?|target|floor|threshold|required|share|rate|over|under|input)\b", near):
                        continue  # a bar the result is read against, not a result
                    if pct.replace(" ", "") not in results:
                        p.append((n, "V1", f"verdict line prints {pct.strip()} with no SUM in section {sec['key']} "
                                           f"that gives it: '{line.strip()[:120]}'"))
            for n, m in sec["kmc"]:
                group = m.group(1).strip()
                kmc, resid, removed = num(m.group(2)), num(m.group(3)), num(m.group(4))
                route = num(m.group(6)) if m.group(6) else None
                ceiling = num(m.group(7))
                if not close_enough(kmc - resid, m.group(4)):
                    p.append((n, "K1", f"KMC TRACE {group}: removed £{removed} is not KMC £{kmc} less residual £{resid}"))
                caps = [removed] + ([route - resid] if route is not None else [])
                if ceiling > min(caps) + 0.5 * 10 ** (-decimals(m.group(7))) + 1e-9:
                    p.append((n, "K2", f"KMC TRACE {group}: ceiling £{ceiling} is above £{min(caps):.2f}"))
                got = self.resolve(idx, f"KMC {group}")
                if got is None:
                    p.append((n, "K3", f"KMC TRACE {group}: no cost line 'KMC {group}' gives the KMC a figure"))
                elif len(got[0]) < 2:
                    p.append((n, "K3", f"KMC TRACE {group}: cost line 'KMC {group}' has {len(got[0])} item; "
                                       f"the KMC is the full cost of the routine, so it is itemised"))
                elif not close_enough(got[1], m.group(2)):
                    p.append((n, "K3", f"KMC TRACE {group}: KMC £{kmc} is not the cost line total £{got[1]}"))
        return p

    def check_gate(self):
        """G1, with --gate: a challenge record prints a gate verdict block and at least one SUM."""
        gates = sum(1 for s in self.sections for _ in s["verdict"])
        sums = sum(len(s["sums"]) for s in self.sections)
        if not gates or not sums:
            return [(0, "G1", f"a challenge record must print a GATE VERDICT block ({gates} verdict lines read) and "
                              f"at least one SUM line ({sums} read); with neither there is nothing to recalculate")]
        return []


def main(argv):
    gate = "--gate" in argv
    argv = [a for a in argv if a != "--gate"]
    if len(argv) != 2:
        print(__doc__.split("Usage:")[1].strip())
        return 2
    path = argv[1]
    try:
        with open(path, encoding="utf-8") as fh:
            raw = fh.read()
    except OSError as exc:
        print(f"CANNOT READ: {exc}")
        return 2
    rec = Record(to_lines(raw, path.lower().endswith((".html", ".htm"))))
    problems = sorted(rec.check() + (rec.check_gate() if gate else []))
    counts = {k: sum(len(s[k]) for s in rec.sections) for k in ("cost", "sums", "in", "kmc", "verdict")}
    print(f"check_record_sums {VERSION} · {path}")
    print(f"read: {counts['cost']} cost lines · {counts['sums']} sums · {counts['in']} cost claims · "
          f"{counts['kmc']} KMC traces · {counts['verdict']} verdict lines · {len(rec.sections)} sections")
    for n, rule, msg in problems:
        print(f"REFUSED {rule} line {n}: {msg}")
    print("CLEAN" if not problems else f"{len(problems)} line(s) refused")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
