#!/usr/bin/env python3
"""Check that an R2 record prices the foregone cost for each customer group (VA-197, RD-091),
and splits the key cost into an unconditional and a conditional part (VA-198, RD-093).

Usage: check_foregone.py <R2 or C2 record>
Exit 0: clean. Exit 1: refused. Exit 2: usage or file error.

WHY THIS EXISTS. On 11 November 2026 the principal had to unblock R2 himself. The key
cost left out the venture the customer did not get: "they also lose out on getting an
enduringly profitable venture too right?" R2 already says foregone cost is one of the
four cost classes and is sized as blocked return x capture probability. Nothing made a
run print it, so a run could choose a key cost without ever looking at it.

The record prints, for each customer group, before the KMC ADMISSIBILITY block:

    FOREGONE <group> · blocked return £<x> · capture probability <p> · sized £<x × p>
    FOREGONE <group> · none, because <reason>

Money and probability may be a band: "£2m to £5m", "0.2 to 0.4" (or with a dash).

Clauses (one refused probe each, in R_and_D/rd-091-rw93-check.py):
  F1  every customer group has a FOREGONE line. Groups are read from KMC TRACE lines,
      or else from "customer of record:" lines
  F2  each FOREGONE line is sized, or reads "none, because" with a reason. A bracket left
      in a field is a blank field
  F3  the capture probability lies between 0 and 1, and sized = blocked return x
      probability, within 1 per cent or £1
  F4  where the record reads "admissible: no" or a gate limb reads FAIL, a LOOP-BACK line
      names the outcome, the customer and the cost type it examined again, each filled:
          LOOP-BACK · outcome: <..> · customer: <..> · cost type: <..>
  F5  each STRUCK line in the outcome ladder names the cost that leaves the map with it:
          STRUCK <rung> · why: <..> · cost leaving the map: <cost, or none>
  F6  the first FOREGONE line, and the first PRICED line, come before the KMC
      ADMISSIBILITY block

VA-198 (RD-093, Tom, 11 November 2026): the key cost is priced in two parts. A cash spend
the venture removes is charged unconditionally; a foregone return is charged only when
the customer captures it, and R6 designs how that part is paid. Each group prints:

    PRICED <group> · unconditional £<x> from expended £<y> · conditional £<z> from foregone, charged on capture
    PRICED <group> · unconditional none, because <reason> · conditional none

  y is the cash the group spends today on the routine and stops spending on the venture's route.

  F7  every customer group has a PRICED line; the unconditional part is "£x from
      expended £y" or "none, because <reason>"; the conditional part is a sum "charged
      on capture" or "none"
  F8  the conditional part is no larger than that group's sized FOREGONE line, end for
      end; where FOREGONE reads none, the conditional part reads none
  F9  the unconditional part is no larger than the cash spend y, end for end; y plus the
      sized foregone return (low end) is no larger than the amount removed on the
      group's KMC TRACE line (high end); a group with no readable KMC TRACE amount
      removed is refused
  F10 the high end of the two parts together is no larger than the LOW end of the
      group's KMC TRACE ceiling (VA-191; RD-117, Head of R&D, 24 November 2026), unless
      the record names one input that drives both bands, with that input's source, on one
      line for the group:
          ONE INPUT <group> · drives both bands: <input> · source: <source>
      With that line the bands are read end for end (low to low, high to high). The line
      counts only if it is the one such line for the group, both fields are filled and the
      source is not "none", "no source", "unsourced", "not sourced", "unknown", "tbc" or
      "n/a". As for every field here, a square bracket reads as blank. A group with no
      readable ceiling is refused. The reason: the cautious reading takes each band at its
      worse end; end for end assumes the two move together, and the record must make that
      claim. Probes: R_and_D/rd-117/rd-117-rw117-check.py (R-W117)

VA-206 (RD-113, 24 November 2026): the foregone rule was skipped a second time. One site
key cost counted only cash spent on disputes and left out the trades buyers never make
because they see no protection; one venture's FOREGONE line left out the market that
never forms. Every FOREGONE line now ends with a field naming who or what never trades,
or never exists, while the block stands, and how much of the blocked return it is:

    FOREGONE <group> · blocked return £<x> · capture probability <p> · sized £<x × p> · never trades: <who or what>, £<n> of the blocked return
    FOREGONE <group> · none, because <reason> · never trades: none, because <reason>

Gateway partners and partner shares are read from lines that start "GATEWAY PARTNER <name> ·",
"PARTNER SHARE <name> ·" or "partner of record: <name>". This applies to a desk note that sets
a key cost or a partner share as much as to a challenge record.

  F11 every FOREGONE line has a "never trades:" field that is filled: it names who or what,
      or reads "none, because <reason>"
  F12 where the field names who or what, it states a sum, £n, no larger than the blocked
      return (high end); where FOREGONE reads none, the field reads none too
  F13 every gateway partner, and every party given a partner share, has its own FOREGONE line

Also not tested by this script: whether a cash spend was looked for before the foregone
return, and whether y is truly cash the customer pays today. Not tested by this script: whether every routine the run struck has a STRUCK line,
whether a "none, because" reason is true, and whether a larger cost of another kind is
absent. Those are readings for the Head of Verification.

This file sits outside the sealed shared checkers on purpose (RD-071 pattern).
"""
import re
import sys

KMC_RE = re.compile(r"^\s*KMC TRACE\s+(.+?)\s*·\s*KMC\b", re.M)
COR_RE = re.compile(r"^\s*customer of record:\s*(.+?)\s*$", re.M)
FG_RE = re.compile(r"^\s*FOREGONE\s+(.+?)\s*·\s*(.+?)\s*$", re.M)
SIZED_RE = re.compile(
    r"blocked return\s*(.+?)\s*·\s*capture probability\s*(.+?)\s*·\s*sized\s*(.+?)\s*$", re.I)
NONE_RE = re.compile(r"^none,\s*because\s*(.*)$", re.I)
LOOP_RE = re.compile(r"^\s*LOOP-BACK\b(.*)$", re.M)
STRUCK_RE = re.compile(r"^\s*STRUCK\s+(.+?)$", re.M)
FAIL_RE = re.compile(r"^\s*(?:admissible:\s*no\b|(?:logical|operational|financial) limb:\s*FAIL\b)", re.M | re.I)
ADM_RE = re.compile(r"^\s*KMC ADMISSIBILITY\b", re.M)
PRICED_RE = re.compile(r"^\s*PRICED\s+(.+?)\s*·\s*unconditional\s*(.+?)\s*·\s*conditional\s*(.+?)\s*$", re.M)
REMOVED_RE = re.compile(r"^\s*KMC TRACE\s+(.+?)\s*·.*?·\s*removed\s*([^·]+?)\s*·", re.M)
CEIL_RE = re.compile(r"^\s*KMC TRACE\s+(.+?)\s*·.*·\s*ceiling\s*([^·]+?)\s*$", re.M)
UNCOND_RE = re.compile(r"^(£.+?)\s+from expended\s+(£.+?)\.?$", re.I)
COND_RE = re.compile(r"^(£.+?)\s+from foregone,\s*charged on capture\.?$", re.I)
NT_SPLIT = re.compile(r"\s*·\s*never trades:\s*", re.I)
_AMT = r"£[\d.,]*\d\s*(?:k|m|bn|million|billion)?"
NT_SUM_RE = re.compile(r"(" + _AMT + r"(?:\s*(?:to|–|—|-)\s*" + _AMT + r")?)\s+of the blocked return\.?\s*$", re.I)
PARTNER_RE = re.compile(
    r"^\s*(?:GATEWAY PARTNER\s+(.+?)\s*·|PARTNER SHARE\s+(.+?)\s*·|partner of record:\s*(.+?)\s*$)", re.M)
ONE_RE = re.compile(r"^[ \t]*ONE INPUT[ \t]+([^·\n]+?)[ \t]*·(.*)$", re.M)
ONE_BODY_RE = re.compile(r"^\s*drives both bands:([^·]*)·\s*source:(.*)$", re.I)
NO_SOURCE_RE = re.compile(r"^(?:none\b.*|no source\b.*|unsourced\b.*|not sourced\b.*|unknown|tbc|n/?a)\.?$", re.I)
NUM = r"(-?[\d,]*\.?\d+)\s*(k|m|bn|million|billion)?"
SCALE = {None: 1, "k": 1e3, "m": 1e6, "million": 1e6, "bn": 1e9, "billion": 1e9}


def blank(s):
    s = (s or "").strip()
    return not s or "[" in s or "]" in s


def norm(s):
    return re.sub(r"\s+", " ", s.strip().lower())


def band(text, money):
    """Return (low, high) from '£2m', '£2m to £5m', '0.2–0.4'. None if unreadable."""
    t = text.strip().rstrip(".")
    if money and "£" not in t:
        return None
    t = t.replace("£", "")
    parts = re.split(r"\s*(?:\bto\b|–|—|-(?=\s*\d))\s*", t, maxsplit=1)
    vals = []
    for p in parts:
        m = re.fullmatch(r"\s*" + NUM + r"\s*(?:a year|per year|each|per customer)?\s*", p, re.I)
        if not m:
            return None
        vals.append(float(m.group(1).replace(",", "")) * SCALE[(m.group(2) or "").lower() or None])
    lo, hi = vals[0], vals[-1]
    return (min(lo, hi), max(lo, hi))


def near(a, b):
    return abs(a - b) <= max(1.0, 0.01 * abs(b))


def one_input(found):
    """(True, '') if the group's ONE INPUT lines let F10 read end for end, else (False, why)."""
    if not found:
        return False, "no ONE INPUT line for this group"
    if len(found) > 1:
        return False, f"{len(found)} ONE INPUT lines for this group, the record must name one input"
    m = ONE_BODY_RE.match(found[0])
    if not m:
        return False, "ONE INPUT line is not 'drives both bands: <input> · source: <source>'"
    named, source = m.group(1).strip(), m.group(2).strip()
    if blank(named) or NONE_RE.match(named) or named.lower().rstrip(".") == "none":
        return False, "ONE INPUT line names no input"
    if blank(source) or NO_SOURCE_RE.match(source):
        return False, "ONE INPUT line gives no source for the input"
    return True, ""


def check(text):
    fails = []
    groups = [g.strip() for g in KMC_RE.findall(text)] or [g.strip() for g in COR_RE.findall(text)]
    groups = [g for g in groups if not blank(g)]
    lines = {}
    never = {}
    for m in FG_RE.finditer(text):
        parts = NT_SPLIT.split(m.group(2), maxsplit=1)
        key = norm(m.group(1))
        if key not in lines:
            lines[key] = (m.group(1), parts[0], m.start())
            never[key] = parts[1] if len(parts) > 1 else None
    if not groups:
        fails.append("F1: no customer group found (no KMC TRACE or customer of record line)")
    for g in groups:
        if norm(g) not in lines:
            fails.append(f"F1: no FOREGONE line for the customer group '{g}'")
    partners = []
    for m in PARTNER_RE.finditer(text):
        p = next(x for x in m.groups() if x is not None).strip()
        if not blank(p) and norm(p) not in [norm(q) for q in partners]:
            partners.append(p)
    for p in partners:
        if norm(p) not in lines:
            fails.append(f"F13: no FOREGONE line for the partner '{p}'")

    for key, (g, body, _) in lines.items():
        nt = never.get(key)
        n = NONE_RE.match(body)
        if nt is None or blank(nt) or (NONE_RE.match(nt) and blank(NONE_RE.match(nt).group(1))):
            fails.append(f"F11: FOREGONE {g} has no filled 'never trades:' field (who or what never trades "
                         f"or never exists while the block stands, or 'none, because <reason>')")
        elif not NONE_RE.match(nt):
            if n:
                fails.append(f"F12: FOREGONE {g} reads none, but its 'never trades:' field names something")
            else:
                sm = NT_SUM_RE.search(nt)
                ntb = band(sm.group(1), True) if sm else None
                sx = SIZED_RE.search(body)
                xb = band(sx.group(1), True) if sx else None
                if ntb is None:
                    fails.append(f"F12: FOREGONE {g} 'never trades:' field states no sum '£n of the blocked return'")
                elif xb is not None and ntb[1] > xb[1] + 1:
                    fails.append(f"F12: FOREGONE {g} never-trades sum £{ntb[1]:,.0f} exceeds the blocked return £{xb[1]:,.0f}")
        if n:
            if blank(n.group(1)):
                fails.append(f"F2: FOREGONE {g} reads none with no reason")
            continue
        s = SIZED_RE.search(body)
        if not s or any(blank(x) for x in s.groups()):
            fails.append(f"F2: FOREGONE {g} is neither sized nor 'none, because <reason>'")
            continue
        x, p, z = band(s.group(1), True), band(s.group(2), False), band(s.group(3), True)
        if x is None or p is None or z is None:
            fails.append(f"F2: FOREGONE {g} has a figure the check cannot read")
            continue
        if p[0] < 0 or p[1] > 1:
            fails.append(f"F3: FOREGONE {g} capture probability outside 0 to 1")
        elif not (near(z[0], x[0] * p[0]) and near(z[1], x[1] * p[1])):
            fails.append(f"F3: FOREGONE {g} sized £{z[0]:,.0f}–£{z[1]:,.0f}, but blocked return × "
                         f"probability = £{x[0] * p[0]:,.0f}–£{x[1] * p[1]:,.0f}")

    if FAIL_RE.search(text):
        ok = False
        for m in LOOP_RE.finditer(text):
            f = {k.strip().lower(): v for k, v in re.findall(r"(outcome|customer|cost type):\s*([^·]*)", m.group(1), re.I)}
            if all(not blank(f.get(k, "")) for k in ("outcome", "customer", "cost type")):
                ok = True
        if not ok:
            fails.append("F4: admissible: no or a FAIL limb, but no LOOP-BACK line naming outcome, customer and cost type")

    for m in STRUCK_RE.finditer(text):
        c = re.search(r"cost leaving the map:\s*(.*)$", m.group(1), re.I)
        if not c or blank(c.group(1)):
            fails.append(f"F5: STRUCK {m.group(1)[:60]} does not name the cost leaving the map")

    priced = {}
    for m in PRICED_RE.finditer(text):
        priced.setdefault(norm(m.group(1)), (m.group(1), m.group(2), m.group(3), m.start()))
    removed = {norm(g): band(r, True) for g, r in REMOVED_RE.findall(text)}
    ceiling = {norm(g): band(c, True) for g, c in CEIL_RE.findall(text)}
    ones = {}
    for m in ONE_RE.finditer(text):
        ones.setdefault(norm(m.group(1)), []).append(m.group(2))
    for g in groups:
        key = norm(g)
        if key not in priced:
            fails.append(f"F7: no PRICED line for the customer group '{g}'")
            continue
        _, unc, con, _ = priced[key]
        u = y = None
        nu = NONE_RE.match(unc)
        if nu:
            if blank(nu.group(1)):
                fails.append(f"F7: PRICED {g} unconditional reads none with no reason")
        else:
            mu = UNCOND_RE.match(unc)
            if mu:
                u, y = band(mu.group(1), True), band(mu.group(2), True)
            if u is None or y is None:
                fails.append(f"F7: PRICED {g} unconditional is neither '£x from expended £y' nor 'none, because <reason>'")
                continue
        c = None
        if not re.fullmatch(r"none\.?", con.strip(), re.I):
            mc = COND_RE.match(con)
            c = band(mc.group(1), True) if mc else None
            if c is None:
                fails.append(f"F7: PRICED {g} conditional is neither '£z from foregone, charged on capture' nor 'none'")
                continue
        fz = None
        fg = lines.get(key)
        if fg is not None:
            fg_none = NONE_RE.match(fg[1])
            fs = None if fg_none else SIZED_RE.search(fg[1])
            fz = band(fs.group(3), True) if fs else None
            if c is not None and fg_none:
                fails.append(f"F8: PRICED {g} charges a conditional part, but its FOREGONE line reads none")
            elif c is not None and fz is not None and (c[0] > fz[0] + 1 or c[1] > fz[1] + 1):
                fails.append(f"F8: PRICED {g} conditional £{c[0]:,.0f}–£{c[1]:,.0f} exceeds the sized foregone "
                             f"£{fz[0]:,.0f}–£{fz[1]:,.0f}")
        r = removed.get(key)
        if u is not None:
            if u[0] > y[0] + 1 or u[1] > y[1] + 1:
                fails.append(f"F9: PRICED {g} unconditional £{u[0]:,.0f}–£{u[1]:,.0f} exceeds the cash spend "
                             f"£{y[0]:,.0f}–£{y[1]:,.0f}")
            if r is None:
                fails.append(f"F9: PRICED {g} has no readable KMC TRACE amount removed to cap the cash spend")
            elif y[1] + (fz[0] if fz else 0) > r[1] + 1:
                fails.append(f"F9: PRICED {g} cash spend £{y[1]:,.0f} plus sized foregone £{(fz[0] if fz else 0):,.0f} "
                             f"exceeds the amount removed £{r[1]:,.0f}")
        if u is not None or c is not None:
            cl = ceiling.get(key)
            lo = (u[0] if u else 0) + (c[0] if c else 0)
            hi = (u[1] if u else 0) + (c[1] if c else 0)
            if cl is None:
                fails.append(f"F10: PRICED {g} has no readable KMC TRACE ceiling to cap the two parts")
            elif hi > cl[0] + 1:
                together, why = one_input(ones.get(key, []))
                if not together:
                    fails.append(f"F10: PRICED {g} two parts, high end £{hi:,.0f}, exceed the low end of the ceiling "
                                 f"£{cl[0]:,.0f}–£{cl[1]:,.0f} ({why})")
                elif lo > cl[0] + 1 or hi > cl[1] + 1:
                    fails.append(f"F10: PRICED {g} two parts £{lo:,.0f}–£{hi:,.0f} exceed the ceiling "
                                 f"£{cl[0]:,.0f}–£{cl[1]:,.0f} end for end")

    adm = ADM_RE.search(text)
    if adm and lines:
        first = min(v[2] for v in lines.values())
        if first > adm.start():
            fails.append("F6: the first FOREGONE line comes after the KMC ADMISSIBILITY block")
    if adm and priced:
        if min(v[3] for v in priced.values()) > adm.start():
            fails.append("F6: the first PRICED line comes after the KMC ADMISSIBILITY block")
    return groups, lines, fails


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    try:
        with open(argv[0], encoding="utf-8") as fh:
            text = fh.read()
    except OSError as e:
        print("cannot read", argv[0], e)
        return 2
    groups, lines, fails = check(text)
    for f in fails:
        print("REFUSED", f)
    if fails:
        return 1
    print(f"foregone: clean · {len(groups)} customer group(s) · {len(lines)} FOREGONE line(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
