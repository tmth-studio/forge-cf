#!/usr/bin/env python3
"""Check a PCO screen and its recommendation before C1 opens.

Landed 11 November 2026 by the Head of R&D: RD-084, RD-085 (VA-194).

WHY THIS EXISTS. The the reference venture run 2 PCO (design record v3.4) gave no group size, screened on
the venture's own £1.62 fee, read central losses and mixed car-hire costs with an all-class
volume. Nine of ten challenges then had to be redone (audit of 11 November 2026). The run 3
PCO first recommended one case (L1) alone, against Step 5's rule that the recommendation
defaults to the broadest credible combination of the surviving cases. Both faults were in
prose, so nothing caught them. This script checks the grid as lines.

WHAT A PCO BRIEF WRITES. One line per case, one parameter line, one recommendation line:

  PCO PARAMS · required £<R> · penetration <p>% [· fee £<f>]
  PCO CASE <id> · rows <A, B> · group <n> · group source: <text> · row losses £<a>, £<b> · loss £<x> · loss source: <text> · cost basis: <class> · volume basis: <class> · price £<p> · ratio <r> · verdict viable | marginal | struck
  PCO RECOMMENDED · <id>, <id> [· left out: <id> — <delivery difference>; <id> — <delivery difference>]

<n> may be written 3.29m, 670k or 3,290,000. "fee" is the venture's own price, if one exists
yet; it is printed so the check can show the screen does not use it.

WHAT IT CHECKS. Exit 0 clean, 1 one or more lines refused, 2 the file cannot be read.
  P1  each case prints a group size above zero, with a source
  P2  the loss has a source and is the lowest of the row losses (the low end, not the centre)
  P3  price = required ÷ (group × penetration), to the precision printed
  P4  ratio = loss ÷ price, to the precision printed
  P5  no case's price or loss is the venture's own fee (the screen is not circular)
  P6  each case reads cost and volume on one basis
  P7  the verdict follows the ratio: struck below 1, marginal from 1 to under 2, viable at 2 or more
  P8  the recommended set is every case not struck, unless each case left out names the delivery
      difference that makes it a separate PCO
  P9  the brief prints PCO PARAMS, at least one PCO CASE and PCO RECOMMENDED

WHAT IT DOES NOT DO. It does not judge whether a source measures what it is cited for, whether
rows belong together, or whether a delivery difference is real. Those are the verifier's.

Usage:
    python3 check_pco_grid.py <pco-brief.md | .html>
"""
import html
import re
import sys

VERSION = "1.0.0 (11 November 2026)"


def norm(t):
    return t.replace("−", "-").replace("\xa0", " ")


def field(parts, key):
    for part in parts:
        if part.lower().startswith(key):
            return part[len(key):].strip(" :")
    return None


def amount(s):
    s = s.replace("£", "").replace(",", "").strip().lower()
    mult = 1
    if s.endswith("m"):
        mult, s = 1_000_000, s[:-1]
    elif s.endswith("k"):
        mult, s = 1_000, s[:-1]
    d = len(s.split(".")[1]) if "." in s else 0
    return float(s) * mult, 0.5 * 10 ** (-d) * mult


def within(value_lo, value_hi, printed):
    v, h = amount(printed)
    return value_lo - h - 1e-9 <= v <= value_hi + h + 1e-9


def check(lines):
    p, params, cases, rec = [], None, [], None
    for n, line in enumerate(lines, 1):
        s = line.strip().lstrip("-* ").strip("`")
        parts = [x.strip() for x in s.split("·")]
        if s.startswith("PCO PARAMS"):
            params = (n, parts)
        elif s.startswith("PCO CASE"):
            cases.append((n, parts[0][len("PCO CASE"):].strip(), parts))
        elif s.startswith("PCO RECOMMENDED"):
            rec = (n, parts)
    if params is None or not cases or rec is None:
        missing = [x for x, ok in (("PCO PARAMS", params), ("PCO CASE", cases), ("PCO RECOMMENDED", rec)) if not ok]
        p.append((0, "P9", f"the brief does not print {', '.join(missing)}"))
        if params is None or not cases:
            return p
    pn, pp = params
    req = field(pp, "required")
    pen = field(pp, "penetration")
    fee = field(pp, "fee")
    if not req or not pen:
        p.append((pn, "P9", "PCO PARAMS does not print required and penetration"))
        return p
    R = amount(req)[0]
    pen_v = float(pen.replace("%", "")) / 100
    fee_v = amount(fee)[0] if fee else None
    standing = []
    for n, cid, parts in cases:
        g, gs = field(parts, "group "), field(parts, "group source")
        loss, ls = field(parts, "loss £") or field(parts, "loss "), field(parts, "loss source")
        rows = field(parts, "row losses")
        price, ratio, verdict = field(parts, "price"), field(parts, "ratio"), (field(parts, "verdict") or "").lower()
        cb, vb = field(parts, "cost basis"), field(parts, "volume basis")
        if not g or amount(g)[0] <= 0 or not gs:
            p.append((n, "P1", f"case {cid}: no group size, or no source for it"))
            continue
        if not loss or not ls or not rows:
            p.append((n, "P2", f"case {cid}: the loss, its source or the row losses are not printed"))
            continue
        loss_v = amount(loss)[0]
        row_vals = [amount(x)[0] for x in re.findall(r"£\s*[\d,.]+[mk]?", rows)]
        if not row_vals or abs(loss_v - min(row_vals)) > 1e-9:
            p.append((n, "P2", f"case {cid}: loss £{loss_v:g} is not the lowest row loss £{min(row_vals) if row_vals else '?'}"))
        g_v, g_h = amount(g)
        lo, hi = R / (pen_v * (g_v + g_h)), R / (pen_v * max(g_v - g_h, 1e-9))
        if not price or not within(lo, hi, price):
            p.append((n, "P3", f"case {cid}: price {price} is not required ÷ (group × penetration) = £{lo:.2f} to £{hi:.2f}"))
            continue
        pr_v, pr_h = amount(price)
        if fee_v is not None and (abs(pr_v - fee_v) < 1e-9 or abs(loss_v - fee_v) < 1e-9):
            p.append((n, "P5", f"case {cid}: the screen uses the venture's own fee £{fee_v:g}"))
        r_lo, r_hi = loss_v / (pr_v + pr_h), loss_v / max(pr_v - pr_h, 1e-9)
        if not ratio or not within(r_lo, r_hi, ratio):
            p.append((n, "P4", f"case {cid}: ratio {ratio} is not loss ÷ price = {r_lo:.2f} to {r_hi:.2f}"))
            continue
        if not cb or not vb or cb.lower() != vb.lower():
            p.append((n, "P6", f"case {cid}: cost basis '{cb}' and volume basis '{vb}' are not one basis"))
        r_v = amount(ratio)[0]
        want = "struck" if r_v < 1 else "marginal" if r_v < 2 else "viable"
        if not verdict.startswith(want):
            p.append((n, "P7", f"case {cid}: ratio {ratio} gives '{want}', printed '{verdict}'"))
        if want != "struck":
            standing.append(cid)
    if rec is not None:
        rn, rp = rec
        chosen = {x.strip() for x in rp[0][len("PCO RECOMMENDED"):].split(",") if x.strip()}
        if len(rp) > 1 and not chosen:
            chosen = {x.strip() for x in rp[1].split(",") if x.strip() and not x.lower().startswith("left out")}
        left = field(rp, "left out") or ""
        reasons = {m.group(1).strip(): m.group(2).strip()
                   for m in re.finditer(r"([\w.-]+)\s*[—-]\s*([^;]+)", left)}
        for cid in standing:
            if cid not in chosen and len(reasons.get(cid, "")) < 12:
                p.append((rn, "P8", f"case {cid} survives the screen and is left out of the recommendation "
                                    f"with no delivery difference named"))
    return p


def main(argv):
    if len(argv) != 2:
        print(__doc__.split("Usage:")[1].strip())
        return 2
    try:
        with open(argv[1], encoding="utf-8") as fh:
            raw = fh.read()
    except OSError as exc:
        print(f"CANNOT READ: {exc}")
        return 2
    if argv[1].lower().endswith((".html", ".htm")):
        raw = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?i)<br\s*/?>|</(p|div|li|tr|pre)>", "\n", raw)))
    problems = check([norm(x) for x in raw.splitlines()])
    print(f"check_pco_grid {VERSION} · {argv[1]}")
    for n, rule, msg in problems:
        print(f"REFUSED {rule} line {n}: {msg}")
    print("CLEAN" if not problems else f"{len(problems)} line(s) refused")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
