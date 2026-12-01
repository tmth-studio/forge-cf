#!/usr/bin/env python3
"""Check the inputs of a venture reading before it leaves the run (VA-205; RD-110, 23 Nov 2026).

Usage:
    check_reading_inputs.py <reading-inputs.yaml> [--register <ruling-register.md>]
    check_reading_inputs.py --claim <run-record.md> [--register <ruling-register.md>]
Exit 0: admissible. Exit 1: refused. Exit 2: usage or file error.

Why. The 23 November 2026 failure review found 123 of 320 fail reasons wrong. The sums
were right; the figures put into them were wrong. This script reads the inputs sheet a
reading declares and refuses the input errors a program can see. It does not compute the
margin and it gives no verdict. Whether a named source really measures what the sheet
says it measures stays a judgement for the independent reader (standard RD-110, checks
RI-S2 and RI-M2).

Clauses (one refused probe each in R_and_D/rd-110/test_check_reading_inputs.py):
  RI-U1  a volume input (a count) states its period; a one-off count read as volume
         states the years it is spread over                          (error 1, the client venture retrofit)
  RI-U2  every price and every unit cost are in the same unit and size (error 2, case D)
  RI-U3  no source measured on one-off events sets a repeated cost    (error 3, Forge case B)
  RI-B1  every bad end that differs from central has a source; an input marked
         "measure first" is held at central                         (error 4, Forge v8)
  RI-B2  every bad end lies inside the range the record states       (error 7)
  RI-B3  no bad end is worse than today's route for the same input   (error 7)
  RI-B4  inputs in one tie group are read at one size                (errors 2 and 7)
  RI-B5  inputs the record says cannot both be at their bad end are not  (error 7, the reference venture B2)
  RI-B6  where a share bar is used, market inputs are held at central (error 7, the reference venture B2)
  RI-G1  the reading is taken on the group the design serves         (error 6, Readback 1.0)
  RI-S1  where a source measured a different group, event, unit or method from the one
         it is used for, the sheet says so and why                   (errors 3, 4, 10)
  RI-R1  every ruled input matches the current ruling register       (error 8, the 5% fee)
  RI-P1  price states its basis; a price not set as a share of value prints the value
         reading beside it                                          (error 9, the reference venture cover)
  RI-C1  every correction proposed is listed with its direction, and one not applied
         says why                                                   (error 5, product L)
  RI-M1  an input for the effect of the venture's own method carries that method's own
         claim when its sources measured a different method          (error 10, Forge)
  RI-D1  a deciding input (take-up, price, hours, pass share, lift) says which routine its
         source measured; today's routine is the starting point only, and the designed
         routine is today's figure + the design's mechanism (R1 to R10) + a banded shift
         argued from that challenge's theory of change           (check 11; errors 9, 10)

Cautious self-reading of a pass claim (VA-207; RD-114, 24 Nov 2026). These fire only when
reading.claim is "pass" (a design's AFM, or a screen that clears a candidate), or when a
cautious_reading block is present. One refused probe each in R_and_D/rd-114/test_rd114.py:
  RI-A0  a pass claim carries a cautious_reading block and a reading date
  RI-A1  customer return is read against the group's own low carry today: every listed
         alternative states group_uses (true/false); the comparison is the cheapest
         alternative the group itself uses, and the value used is no more than its cost.
         An alternative the group does not use prints as evidence only and sets no value
         (pricing standard lines 17, 33, 39; VA-189 retired as a cap; RD-115 follow-on).
         "do nothing" only when the search found none; a pass needs the return at 0.5
         or more                                                     (candidate 7)
  RI-A2  payment cost is counted once per charge: charges counted = charges a year from
         the billing schedule                                         (candidate 7, 4 not 12)
  RI-A3  a one-sided figure ("from", "at least", "up to") is a band end; it is the bad
         end only on its own side, else the other end is sourced or held measure first
                                                                       (candidate 7, from £80)
  RI-A4  VAT is stated: registered or not, price and cost basis, and customer return on
         what the customer pays                                      (candidate 7)
  RI-A5  each source exclusion is tested on every source kept for that input  (candidate 7, 2.87 years)
  RI-A6  every published fee, tariff or statutory figure names its instrument or page and
         was checked current no more than 14 days before the reading  (Justice Community, SI 2026/642)
  RI-A7  the bad end is read first and the claim matches it: a pass needs the bad-end
         margin at the bar or above                                   (all eight designs)
         The margin is read as item 30 sets it (RD-115 follow-on): margin_on "cost",
         (low WTP − high full unit cost) ÷ high full unit cost (standard line 107), and
         volume "at_scale", the design's stated at-scale volume, which does not move at
         the cautious ends (standard line 106). A lower take-up, such as 1%, prints as a
         sensitivity line only.
  RI-A8  a pass rests only on sourced inputs: every input whose flip value lies inside its
         stated range has a source and is not held measure first; else the claim is
         provisional                                     (Justice £25k cut; candidate 9 screen)

Pre-claim gate (VA-208; RD-116, 24 Nov 2026). Four KR 4.10 designs claimed a pass and the
independent score failed all four on faults the builder could see. These fire only when
reading.claim is "pass". One refused probe each in R_and_D/rd-116/test_rd116.py:
  RI-A9  the claim is filed: reading.filed names the run record and the cash model, both
         files inside the vault and not in a scratch folder        (candidates 28 and 36)
         Record mode: check_reading_inputs.py --claim <record.md> finds any pass or robust
         claim in a run record and refuses it unless the record names an inputs_sheet that
         is filed, claims pass, names this record, and is admissible (candidates 28, 36,
         customs, tender: no sheet, block in prose only)
  RI-A10 the model's timing is the sheet's timing: model.build_months, ramp_months and
         fixed_cost_from_month are stated and match the named constants in the filed model
         file; fixed cost that starts after month 1 cites a source and prints the bad-end
         margin with fixed cost from month 1 beside it         (candidate 28; candidate 36, 36 v 24)
  RI-A11 the margin numerator is a low willingness to pay set by research or a sourced
         comparison (item 30 line 105), not a price the design chose or worked back from
         value; and it is no higher than the low end of any sourced comparison for the same
         scope                                            (candidate 28 at 65; tender at value / 1.52)
         From RD-119 (25 Nov 2026; standard item 30 content v0.9): a chosen or value-derived
         price counts when reading.numerator carries a price_basis block (kind: chosen) that
         meets P1 to P5 — value sourced or benchmarked with loss kind and grade; customer
         return at the band's high end at or over 50 (300 where large sums are at risk
         upfront); margin of safety at the band's low end at or over 50 against full unit cost
         high; comparable spending named and sourced; a risk-register entry. A sourced market
         price is then evidence for value, not a cap: it prints a note. A sourced numerator is
         read as before.
  RI-A12 the value base fits the volume: the customer-return value is weighted by the same
         unit the volume counts, and covers the same scope as the volume priced
                                                 (customs, by trader not declaration; candidate 28, motor on home)
  RI-A13 (VA-209, RD-118) a labour time the margin flips on carries a sourced labour band:
         today's measured figure (ref, measured: true) and the design mechanism's saving
         (ref or toc); the bad end assumes no more saving than the band allows
                                                 (candidates 28 and 33, handler minutes and licensed hours)

Sheet format: see R_and_D/rd-110/rd-110-reading-input-checks-2026-11-23.md, section 4,
R_and_D/rd-114/rd-114-cautious-self-reading-2026-11-24.md, section 4, and
R_and_D/rd-116/rd-116-pre-claim-gate-2026-11-24.md, section 4.

This file sits outside the sealed shared checkers on purpose (RD-071 pattern). It does not
change fit_margin.py or check_record_sums.py. Proposed for sealing at the next seal batch.
"""
import os
import re
import sys

try:
    import yaml
except ImportError:
    print("ERROR: pyyaml is not installed.")
    sys.exit(2)

REGISTER_REL = os.path.join("04-Projects", "TMTH_Venture_Studio", "R_and_D", "rd-110",
                            "ruling-register.md")
SCOPE_FIELDS = ("group", "event", "unit", "method")
DECIDING_ROLES = ("take_up", "price", "hours", "pass_share", "lift")
VOLUME_ROLES = ("volume",)  # a count of buyers, sites or jobs; shares and sizes carry role market


def vault_root(start):
    p = os.path.abspath(start)
    while True:
        if os.path.isdir(os.path.join(p, ".claude")) and os.path.isdir(os.path.join(p, "04-Projects")):
            return p
        parent = os.path.dirname(p)
        if parent == p:
            return None
        p = parent


def load_register(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    blocks = re.findall(r"```yaml\n(.*?)```", text, re.S)
    if not blocks:
        raise ValueError("no structured yaml block in the register")
    data = yaml.safe_load(blocks[-1]) or {}
    return data.get("current") or {}, data.get("superseded") or {}


def num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def worse(a, b, worse_is):
    """True if a is worse than b."""
    return a < b if worse_is == "lower" else a > b


def check(sheet, register):
    current, superseded = register
    refusals = []
    notes = []

    def refuse(code, msg):
        refusals.append(f"{code} REFUSED: {msg}")

    reading = sheet.get("reading") or {}
    inputs = sheet.get("inputs") or {}
    if not isinstance(inputs, dict) or not inputs:
        refuse("RI-00", "the sheet lists no inputs")
        return refusals, notes

    # RI-U1
    for name, inp in inputs.items():
        if inp.get("role") in VOLUME_ROLES:
            period = inp.get("period")
            if period not in ("per_year", "one_off"):
                refuse("RI-U1", f"{name}: a volume must state its period as per_year or one_off")
            elif period == "one_off" and not num(inp.get("spread_years")):
                refuse("RI-U1", f"{name}: a one-off count is read as a yearly flow with no spread_years")

    # RI-U2
    prices = {n: i for n, i in inputs.items() if i.get("role") == "price"}
    costs = {n: i for n, i in inputs.items() if i.get("role") == "unit_cost"}
    for pn, p in prices.items():
        for cn, c in costs.items():
            pu, cu = (p.get("unit"), p.get("size")), (c.get("unit"), c.get("size"))
            if pu != cu:
                refuse("RI-U2", f"price {pn} is per {pu} but unit cost {cn} is per {cu}")

    # RI-U3 and RI-S1
    for name, inp in inputs.items():
        src = inp.get("source") or {}
        use = inp.get("used_for") or {}
        if src.get("kind") == "one_off" and use.get("kind") == "repeated":
            refuse("RI-U3", f"{name}: a source measured on one-off events sets a repeated cost")
        diffs = [f for f in SCOPE_FIELDS if src.get(f) and use.get(f) and src.get(f) != use.get(f)]
        proxy = inp.get("proxy") or {}
        if diffs and not (isinstance(proxy, dict) and proxy.get("reason")):
            refuse("RI-S1", f"{name}: source measured {', '.join(f'{f}={src.get(f)!r}' for f in diffs)} "
                            f"but is used for {', '.join(f'{f}={use.get(f)!r}' for f in diffs)}; "
                            "not declared as a proxy with a reason")

    # RI-B1, RI-B2, RI-B3
    for name, inp in inputs.items():
        c, b = inp.get("central"), inp.get("bad")
        if not (num(c) and num(b)):
            continue
        src = inp.get("source") or {}
        if inp.get("measure_first"):
            if b != c:
                refuse("RI-B1", f"{name}: marked measure first but read at a bad end ({b}) other than central ({c})")
        elif b != c and not (src.get("ref") or inp.get("bad_source")):
            refuse("RI-B1", f"{name}: bad end {b} has no source; mark it measure first and hold it at central")
        rng = inp.get("range")
        if isinstance(rng, (list, tuple)) and len(rng) == 2 and all(num(v) for v in rng):
            lo, hi = min(rng), max(rng)
            if not lo <= b <= hi:
                refuse("RI-B2", f"{name}: bad end {b} lies outside the record's own range {lo} to {hi}")
        dn, wi = inp.get("do_nothing"), inp.get("worse_is")
        if num(dn) and wi in ("lower", "higher") and worse(b, dn, wi):
            refuse("RI-B3", f"{name}: bad end {b} is worse than today's route ({dn})")

    # RI-B4
    ties = {}
    for name, inp in inputs.items():
        if inp.get("tie"):
            ties.setdefault(inp["tie"], []).append((name, inp.get("size")))
    for tie, members in ties.items():
        sizes = {s for _, s in members}
        if len(sizes) > 1:
            refuse("RI-B4", f"tie group {tie!r} is read at more than one size: {members}")

    # RI-B5
    def at_bad(i):
        return num(i.get("central")) and num(i.get("bad")) and i["bad"] != i["central"]
    seen = set()
    for name, inp in inputs.items():
        for other in inp.get("excludes") or []:
            pair = tuple(sorted((name, other)))
            if pair in seen or other not in inputs:
                continue
            seen.add(pair)
            if at_bad(inp) and at_bad(inputs[other]):
                refuse("RI-B5", f"{name} and {other} are both at their bad end, which the record says cannot happen together")

    # RI-B6
    if num(reading.get("share_bar")):
        for name, inp in inputs.items():
            if inp.get("role") == "market" and at_bad(inp):
                refuse("RI-B6", f"{name}: market input read at its bad end under a {reading['share_bar']:.0%} share bar; "
                                "the bar replaces the market's own bad ends")

    # RI-G1
    sg, rg = reading.get("served_group"), reading.get("reading_group")
    if not sg or not rg:
        refuse("RI-G1", "the sheet must name served_group and reading_group")
    elif sg != rg:
        refuse("RI-G1", f"reading taken on {rg!r}; the design serves {sg!r}")

    # RI-R1
    for key, val in (sheet.get("rulings_used") or {}).items():
        if key in superseded:
            refuse("RI-R1", f"ruling {key!r} was superseded on {superseded[key].get('date')} "
                            f"by {superseded[key].get('replaced_by')!r}")
        elif key not in current:
            refuse("RI-R1", f"ruling {key!r} is not in the register")
        elif current[key].get("value") != val:
            refuse("RI-R1", f"ruling {key!r} read as {val!r}; the register holds {current[key].get('value')!r}")

    # RI-P1
    price = sheet.get("price")
    if prices or price:
        price = price or {}
        basis = price.get("basis")
        if basis == "measure_first":
            if not prices or not all(p.get("measure_first") for p in prices.values()):
                refuse("RI-P1", "price basis measure_first needs every price input marked measure_first")
        elif basis not in ("value_share", "published", "flat"):
            refuse("RI-P1", "price basis must be value_share, published, flat or measure_first")
        elif basis != "value_share":
            v, s = price.get("value_per_unit"), price.get("share_of_value")
            if not (num(v) and num(s)):
                refuse("RI-P1", f"a {basis} price must print the value reading beside it: "
                                "state value_per_unit and share_of_value")
            else:
                notes.append(f"RI-P1 value reading: {s:.1%} of {v:,.2f} = {v * s:,.2f} a unit, "
                             f"beside the {basis} price {price.get('flat', 'stated')}")

    # RI-C1
    for i, corr in enumerate(sheet.get("corrections") or []):
        label = corr.get("change") or f"correction {i + 1}"
        if corr.get("direction") not in ("up", "down") or not isinstance(corr.get("applied"), bool):
            refuse("RI-C1", f"{label}: state direction (up or down) and applied (true or false)")
        elif not corr["applied"] and not corr.get("reason"):
            refuse("RI-C1", f"{label}: a {corr['direction']} correction was proposed and not applied, with no reason")

    # RI-M1
    for claim in sheet.get("method_claims") or []:
        name, method = claim.get("input"), claim.get("method")
        src = (inputs.get(name) or {}).get("source") or {}
        own = claim.get("own_claim") or {}
        if src.get("method") != method and not (own.get("ref") and own.get("statement")):
            refuse("RI-M1", f"{name}: valued from studies of {src.get('method')!r}, not {method!r}, "
                            "and the method's own claim is not carried")

    # RI-D1 (check 11, Studio Director 23 Nov 2026 on Tom's second hypothesis):
    # a deciding input sourced from today's routine is a starting point only.
    for name, inp in inputs.items():
        if inp.get("role") not in DECIDING_ROLES:
            continue
        src = inp.get("source") or {}
        if not src.get("ref"):
            continue  # unsourced: RI-B1 governs (measure first, held at central)
        routine = src.get("routine")
        if routine not in ("today", "designed"):
            refuse("RI-D1", f"{name}: state which routine the source measured (today or designed)")
        elif routine == "designed" and not src.get("toc"):
            refuse("RI-D1", f"{name}: a designed-routine figure must cite the theory of change it rests on")
        elif routine == "today":
            d = inp.get("designed") or {}
            band = d.get("band")
            band_ok = band == "measure_first" or (isinstance(band, (list, tuple)) and len(band) == 2
                                                  and all(num(v) for v in band))
            ch = str(d.get("challenge") or "")
            if not (re.fullmatch(r"R(10|[1-9])", ch) and d.get("mechanism") and d.get("toc") and band_ok):
                refuse("RI-D1", f"{name}: measured on today's routine; model the designed routine as today's "
                                "figure + the design's mechanism (challenge R1 to R10, mechanism, toc) "
                                "+ a banded shift (band [lo, hi] or measure_first)")

    check_cautious(sheet, inputs, reading, refuse, notes)
    return refusals, notes


CHARGES_A_YEAR = {"weekly": 52, "monthly": 12, "quarterly": 4, "half_yearly": 2, "yearly": 1, "one_off": 1}
LOW_SIDE = ("from", "at_least", "minimum")
HIGH_SIDE = ("up_to", "at_most", "maximum")
VAT_BASES = ("incl", "excl", "exempt", "outside")
STALE_DAYS = 14  # [A] Head of R&D, RD-114: a fee can change on any date; two weeks is the drafting


def _date(x):
    import datetime
    if isinstance(x, datetime.date):
        return x
    try:
        return datetime.date.fromisoformat(str(x))
    except ValueError:
        return None


def check_cautious(sheet, inputs, reading, refuse, notes):
    """VA-207 (RD-114): the builder's own cautious reading of a pass claim."""
    block = sheet.get("cautious_reading")
    claim = reading.get("claim")
    if claim != "pass" and block is None:
        return
    is_pass = claim == "pass"

    # RI-A0
    if not isinstance(block, dict):
        refuse("RI-A0", "a pass claim carries no cautious_reading block; the builder reads its own "
                        "cautious ends before the claim leaves the run")
        return
    rdate = _date(reading.get("date"))
    if rdate is None:
        refuse("RI-A0", "the reading states no date (YYYY-MM-DD)")

    # RI-A1 customer return against the group's own low carry today (RD-115 follow-on):
    # the cheapest alternative the group itself uses; others print as evidence only.
    cr = block.get("customer_return") or {}
    alts = cr.get("alternatives")
    priced = [a for a in alts if num(a.get("cost_to_customer"))] if isinstance(alts, list) else []
    if alts == "none_found":
        if not cr.get("search_ref"):
            refuse("RI-A1", "no alternative found, but the search is not cited (search_ref)")
        elif cr.get("compared_with") not in ("do_nothing", None):
            refuse("RI-A1", "no alternative found, so compare with do_nothing")
    elif not priced:
        refuse("RI-A1", "list every real alternative with its cost to the customer and a source, "
                        "or state none_found with the search cited")
    else:
        if any(not a.get("ref") for a in priced):
            refuse("RI-A1", "every alternative carries a source (ref)")
        unstated = [a.get("name") for a in priced if not isinstance(a.get("group_uses"), bool)]
        used = [a for a in priced if a.get("group_uses") is True]
        if unstated:
            refuse("RI-A1", f"state group_uses (true/false) for {', '.join(map(str, unstated))}: "
                            "value is the group's own low carry today, so only a route the group "
                            "itself uses can set it")
        elif not used:
            refuse("RI-A1", "no listed alternative is one the group uses; list the group's own route "
                            "today (what it carries now) with group_uses: true")
        else:
            cheapest = min(used, key=lambda a: a["cost_to_customer"])
            if cr.get("compared_with") != cheapest.get("name"):
                refuse("RI-A1", f"customer return compared with {cr.get('compared_with')!r}; the cheapest "
                                f"route the group itself uses is {cheapest.get('name')!r} at "
                                f"{cheapest['cost_to_customer']:,.2f}")
            v = cr.get("value")
            if num(v) and v > cheapest["cost_to_customer"]:
                refuse("RI-A1", f"value used {v:,.2f} is above the group's own low carry "
                                f"({cheapest.get('name')!r}, {cheapest['cost_to_customer']:,.2f})")
    v, p = cr.get("value"), cr.get("price")
    if num(v) and num(p) and p > 0:
        ret = (v - p) / p
        stated = cr.get("return")
        if num(stated) and abs(stated - ret) > 0.005:
            refuse("RI-A1", f"stated customer return {stated:.1%} does not match (value − price) ÷ price = {ret:.1%}")
        if is_pass and ret < 0.5:
            refuse("RI-A1", f"customer return at the cautious ends is {ret:.1%}, under the 50% mark; "
                            "the claim cannot be pass")
    elif alts is not None:
        refuse("RI-A1", "state value and price (both per customer a year, cautious ends) for the return")

    # RI-A2 payment cost per charge
    pay = block.get("payment")
    if pay is not None or any((i or {}).get("role") == "payment_cost" for i in inputs.values()):
        pay = pay or {}
        billing = pay.get("billing")
        if billing not in CHARGES_A_YEAR:
            refuse("RI-A2", f"state billing as one of {', '.join(CHARGES_A_YEAR)}")
        elif pay.get("charges_counted") != CHARGES_A_YEAR[billing] * (pay.get("lines_billed") or 1):
            refuse("RI-A2", f"{billing} billing of {pay.get('lines_billed') or 1} line(s) is "
                            f"{CHARGES_A_YEAR[billing] * (pay.get('lines_billed') or 1)} charges a year; "
                            f"the cost counts {pay.get('charges_counted')}")

    # RI-A3 one-sided figures are band ends
    for o in block.get("one_sided") or []:
        name, word, inp = o.get("input"), o.get("wording"), inputs.get(o.get("input")) or {}
        wi = inp.get("worse_is")
        if word not in LOW_SIDE + HIGH_SIDE or wi not in ("lower", "higher"):
            refuse("RI-A3", f"{name}: state wording ({', '.join(LOW_SIDE + HIGH_SIDE)}) and the input's worse_is")
            continue
        own_side = "lower" if word in LOW_SIDE else "higher"
        if num(inp.get("bad")) and inp.get("bad") == o.get("figure") and wi != own_side \
                and not inp.get("measure_first"):
            refuse("RI-A3", f"{name}: {word.replace('_', ' ')} {o.get('figure')} is the {own_side} end of a band; "
                            f"this input is worse when {wi}, so its bad end needs the other end sourced, "
                            "or hold it measure first")

    # RI-A4 VAT stated
    vat = block.get("vat") or {}
    if not isinstance(vat.get("registered"), bool) or vat.get("price_basis") not in VAT_BASES \
            or vat.get("cost_basis") not in VAT_BASES or not isinstance(vat.get("customer_reclaims"), bool):
        refuse("RI-A4", "state registered (true/false), price_basis and cost_basis "
                        f"({', '.join(VAT_BASES)}) and customer_reclaims (true/false)")
    elif vat["registered"] and not vat["customer_reclaims"] and vat.get("return_on") != "incl":
        refuse("RI-A4", "the customer cannot reclaim VAT, so customer return is read on the price "
                        "including VAT (return_on: incl)")

    # RI-A5 exclusions applied equally
    for e in block.get("exclusions") or []:
        kept, tested = e.get("kept") or [], e.get("tested") or {}
        if not e.get("reason") or not e.get("excluded"):
            refuse("RI-A5", f"exclusion on {e.get('input')!r}: state the reason and the source excluded")
            continue
        for k in kept:
            ans = tested.get(k)
            if ans not in ("applies", "clear"):
                refuse("RI-A5", f"{e.get('input')}: the reason for excluding {e['excluded']} "
                                f"is not tested on the kept source {k!r}")
            elif ans == "applies":
                refuse("RI-A5", f"{e.get('input')}: the reason for excluding {e['excluded']} applies "
                                f"to the kept source {k!r} too; exclude both or keep both")

    # RI-A6 published and statutory figures current
    for s in block.get("published") or []:
        chk = _date(s.get("checked_on"))
        if not s.get("instrument"):
            refuse("RI-A6", f"{s.get('figure')!r}: name the instrument or page that sets it")
        elif rdate is None:
            continue  # RI-A0 has refused the missing date
        elif chk is None or (rdate - chk).days > STALE_DAYS or chk > rdate:
            refuse("RI-A6", f"{s.get('figure')!r}: checked current on {s.get('checked_on')}, not within "
                            f"{STALE_DAYS} days before the reading ({reading.get('date')})")

    # RI-A7 bad end first, and the claim matches it
    order = reading.get("order") or []
    if not order or order[0] != "bad":
        refuse("RI-A7", "read the bad end first: reading.order starts with bad")
    bm, bar = reading.get("bad_margin"), reading.get("bar")
    if not (num(bm) and num(bar)):
        refuse("RI-A7", "state bad_margin and bar")
    elif is_pass and bm < bar:
        refuse("RI-A7", f"bad-end margin {bm:.1%} is under the bar {bar:.0%}; the claim cannot be pass")
    if reading.get("margin_on") != "cost":
        refuse("RI-A7", f"margin_on is {reading.get('margin_on')!r}; item 30 reads the margin on cost, "
                        "(low WTP − high full unit cost) ÷ high full unit cost (standard line 107)")
    if reading.get("volume") != "at_scale":
        refuse("RI-A7", f"volume is {reading.get('volume')!r}; item 30 reads the margin at the design's "
                        "stated at-scale volume, which does not move at the cautious ends (standard "
                        "line 106). Print a lower take-up as a sensitivity line only")

    # RI-A8 a pass rests only on sourced inputs
    for name, flip in (reading.get("flips") or {}).items():
        inp = inputs.get(name) or {}
        rng = inp.get("range")
        inside = (isinstance(rng, (list, tuple)) and len(rng) == 2 and all(num(x) for x in rng)
                  and num(flip) and min(rng) <= flip <= max(rng))
        if not rng:
            refuse("RI-A8", f"{name}: a flip value is stated but the input has no range to read it against")
        elif inside and is_pass and (inp.get("measure_first") or not (inp.get("source") or {}).get("ref")):
            refuse("RI-A8", f"{name}: its flip value {flip} lies inside its range {rng} and it has no source; "
                            "the claim is provisional, not pass")

    if is_pass:
        check_pre_claim(sheet, block, reading, refuse, notes)


# ---------- VA-208 (RD-116): the pre-claim gate ----------
ROOT = None  # set from the checker's own place in the vault; tests may set it
NUMERATOR_SOURCED = ("wtp_research", "sourced_comparison")
NUMERATOR_ALL = NUMERATOR_SOURCED + ("price_set", "value_derived")
TIMING_KEYS = ("build_months", "ramp_months", "fixed_cost_from_month")
SCRATCH_MARKS = ("/scratchpad/", "/tmp/", "/private/tmp/", "/var/folders/")


def _root():
    global ROOT
    if ROOT is None:
        ROOT = vault_root(os.path.dirname(os.path.abspath(__file__)))
    return ROOT


def _filed(path):
    """Resolve a filed path; return (absolute path, problem or None)."""
    if not path or not isinstance(path, str):
        return None, "no path given"
    root = _root()
    p = path if os.path.isabs(path) else os.path.join(root or "", path)
    p = os.path.abspath(p)
    if any(m in p for m in SCRATCH_MARKS):
        return p, "sits in a scratch folder, not the run folder"
    if root and not p.startswith(os.path.abspath(root) + os.sep):
        return p, "sits outside the vault"
    if not os.path.isfile(p):
        return p, "does not exist"
    return p, None


LOSS_KINDS = ("money", "fear", "stress")
RISK_FIELDS = ("id", "assumption", "fails_if_false", "signal", "volume")


def check_chosen_price(nm, pb, refuse):
    """RI-A11, chosen price (RD-119; standard item 30 v0.9, P1 to P5; a reading at its bar passes, v1.0).

    reading.numerator.price_basis:
      kind: chosen
      band: {low, high}                      # list price high; expected after discounts low
      value_low: {figure, ref | benchmark}   # P1
      loss_kind: money | fear | stress       # P1
      grade: <monetizability grade>          # P1 (prints, excludes nothing)
      large_upfront: true | false            # P2 bar: 300% if true, else 50%
      unit_cost_high: <full unit cost, high end>   # P3
      comparable_spending: {figure, ref}     # P4
      risk_register: {id, assumption, fails_if_false, signal, volume}   # P5
    """
    if pb.get("kind") != "chosen":
        refuse("RI-A11", "price_basis.kind must read 'chosen' for a chosen price")
    band = pb.get("band") or {}
    lo, hi = band.get("low"), band.get("high")
    if not (num(lo) and num(hi)) or lo > hi:
        refuse("RI-A11", "price_basis.band states low and high (low at or under high); with one figure, "
                         "give it as both ends")
        return
    if nm["figure"] > lo:
        refuse("RI-A11", f"the margin numerator {nm['figure']:,.2f} is above the chosen band's low end "
                         f"{lo:,.2f}; the margin of safety reads the low end (P3)")
    # P1 value
    v = pb.get("value_low") or {}
    if not num(v.get("figure")) or not (v.get("ref") or v.get("benchmark")):
        refuse("RI-A11", "P1: value_low states a figure and a named source (ref) or benchmark of comparables")
    if pb.get("loss_kind") not in LOSS_KINDS or not pb.get("grade"):
        refuse("RI-A11", f"P1: state loss_kind ({', '.join(LOSS_KINDS)}) and its monetizability grade")
    # P2 customer return at the high end of price against the low end of value
    large = pb.get("large_upfront")
    if not isinstance(large, bool):
        refuse("RI-A11", "P2: state large_upfront (true/false), which sets the customer-return bar")
    elif num(v.get("figure")):
        bar = 3.0 if large else 0.5
        ret = (v["figure"] - hi) / hi
        if ret < bar - 1e-9:
            refuse("RI-A11", f"P2: customer return at the band's high end {ret:.1%} is under its bar "
                             f"{bar:.0%} (a reading at the bar passes)")
    # P3 margin of safety at the low end of price against the high end of full unit cost
    uc = pb.get("unit_cost_high")
    if not num(uc) or uc <= 0:
        refuse("RI-A11", "P3: state unit_cost_high, full unit cost at its high end")
    else:
        mos = (lo - uc) / uc
        if mos < 0.5 - 1e-9:
            refuse("RI-A11", f"P3: margin of safety at the band's low end {mos:.1%} is under 50% "
                             "(a reading at the bar passes)")
    # P4 comparable spending
    cs = pb.get("comparable_spending") or {}
    if not num(cs.get("figure")) or not cs.get("ref"):
        refuse("RI-A11", "P4: comparable_spending names what these customers spend today on problems of "
                         "like urgency, with a figure and a source (ref)")
    # P5 risk register entry
    rr = pb.get("risk_register") or {}
    missing = [f for f in RISK_FIELDS if not rr.get(f)]
    if missing:
        refuse("RI-A11", f"P5: the price's risk-register entry lacks {', '.join(missing)}")


def check_pre_claim(sheet, block, reading, refuse, notes):
    # RI-A9 the claim is filed: record and model inside the vault, not in scratch
    filed = reading.get("filed") or {}
    for what in ("record", "model"):
        _, problem = _filed(filed.get(what))
        if problem:
            refuse("RI-A9", f"reading.filed.{what} {filed.get(what)!r} {problem}; a pass claim files its "
                            "run record and its cash model in the run folder")

    # RI-A10 the model's timing is the sheet's timing
    model = sheet.get("model") or {}
    if not all(isinstance(model.get(k), int) and not isinstance(model.get(k), bool) for k in TIMING_KEYS):
        refuse("RI-A10", "state model.build_months, model.ramp_months and model.fixed_cost_from_month "
                         "as whole months")
    else:
        mpath, problem = _filed(filed.get("model"))
        if not problem:
            with open(mpath, encoding="utf-8") as fh:
                text = fh.read()
            names = model.get("names") or {}
            for k in TIMING_KEYS:
                const = names.get(k) or k.upper()
                m = re.search(rf"^\s*{re.escape(const)}\s*=\s*(\d+)\b", text, re.M)
                if not m:
                    refuse("RI-A10", f"the model file sets no constant {const}; name it so the sheet's "
                                     f"{k} can be checked against the model that was run")
                elif int(m.group(1)) != model[k]:
                    refuse("RI-A10", f"the sheet states {k} = {model[k]} but the model runs {const} = "
                                     f"{m.group(1)}; the reading must come from the stated timing")
        if model["fixed_cost_from_month"] > 1:
            if not model.get("fixed_cost_start_ref"):
                refuse("RI-A10", f"fixed cost starts in month {model['fixed_cost_from_month']}, after month 1, "
                                 "with no source (fixed_cost_start_ref)")
            if not num(reading.get("bad_margin_fixed_from_month_1")):
                refuse("RI-A10", "fixed cost starts after month 1: print bad_margin_fixed_from_month_1 beside "
                                 "the claim")
            elif reading["bad_margin_fixed_from_month_1"] < (reading.get("bar") or 0):
                notes.append(f"RI-A10 note: with fixed cost from month 1 the bad-end margin is "
                             f"{reading['bad_margin_fixed_from_month_1']:.1%}, under the bar; the "
                             "independent reader judges the cited start")

    # RI-A11 the numerator is a sourced low willingness to pay, or (from RD-119, standard
    # content v0.9, 25 Nov 2026) a chosen price whose price_basis block meets P1 to P5
    nm = reading.get("numerator") or {}
    basis = nm.get("basis")
    chosen = basis in ("price_set", "value_derived") and isinstance(nm.get("price_basis"), dict)
    if basis not in NUMERATOR_ALL or not num(nm.get("figure")):
        refuse("RI-A11", f"state reading.numerator with figure and basis ({', '.join(NUMERATOR_ALL)})")
    else:
        if chosen:
            check_chosen_price(nm, nm["price_basis"], refuse)
        elif basis not in NUMERATOR_SOURCED:
            refuse("RI-A11", f"the margin numerator is {basis.replace('_', ' ')} ({nm['figure']:,.2f}) with no "
                             "price_basis: chosen block; a chosen price counts only when that block meets P1 to "
                             "P5 (run verification standard item 30, 'The price a design charges', v0.9); "
                             "the claim is provisional, not pass")
        elif not nm.get("ref"):
            refuse("RI-A11", "a sourced numerator cites its source (ref)")
        evidence = block.get("wtp_evidence")
        if not isinstance(evidence, list):
            refuse("RI-A11", "list wtp_evidence: every sourced price or willingness to pay found for this "
                             "scope, or [] after a search")
        else:
            same = []
            for e in evidence:
                if not (num(e.get("low")) and e.get("ref") and isinstance(e.get("same_scope"), bool)):
                    refuse("RI-A11", f"wtp_evidence {e.get('name')!r}: state low, ref and same_scope (true/false)")
                elif e["same_scope"]:
                    same.append(e)
                elif not e.get("reason"):
                    refuse("RI-A11", f"wtp_evidence {e.get('name')!r} is set aside as a different scope "
                                     "with no reason")
            if same and chosen:
                low = min(same, key=lambda e: e["low"])
                if nm["figure"] > low["low"]:
                    notes.append(f"RI-A11 note: the chosen price {nm['figure']:,.2f} is above the low end of a "
                                 f"sourced price for the same scope ({low.get('name')!r}, {low['low']:,.2f}). "
                                 "A sourced market price is evidence for value, not a cap on a chosen price "
                                 "(v0.9); P2 reads the return against value")
            elif same:
                low = min(same, key=lambda e: e["low"])
                if nm["figure"] > low["low"]:
                    refuse("RI-A11", f"numerator {nm['figure']:,.2f} is above the low end of a sourced "
                                     f"comparison for the same scope ({low.get('name')!r}, {low['low']:,.2f})")

    # RI-A12 the value base fits the volume
    cr = block.get("customer_return") or {}
    vu, wu = reading.get("volume_unit"), cr.get("value_weighted_by")
    if not vu or not wu:
        refuse("RI-A12", "state reading.volume_unit and customer_return.value_weighted_by")
    elif vu != wu:
        refuse("RI-A12", f"the volume counts {vu!r} but the value is weighted by {wu!r}; restate the value "
                         f"weighted by {vu!r}, or restate the group")
    ps, vs = reading.get("priced_scope"), cr.get("value_scope")
    if not isinstance(ps, list) or not isinstance(vs, list) or not ps or not vs:
        refuse("RI-A12", "state reading.priced_scope and customer_return.value_scope as lists of segments")
    elif set(ps) != set(vs):
        refuse("RI-A12", f"the value base covers {sorted(vs)} but the volume priced covers {sorted(ps)}; "
                         "source a value for each segment priced, or drop the segment from the volume")

    # RI-A13 (VA-209, RD-118) a labour time the margin flips on carries a sourced labour band
    inputs = sheet.get("inputs") or {}
    for name in (reading.get("flips") or {}):
        spec = inputs.get(name) or {}
        if not is_labour_time(name, spec):
            continue
        lb = spec.get("labour_band") or {}
        today, mech = lb.get("today") or {}, lb.get("mechanism") or {}
        if not (num(today.get("figure")) and today.get("ref") and today.get("measured") is True):
            refuse("RI-A13", f"the margin flips on labour time {name!r}: state labour_band.today with the "
                             "measured figure for today's routine, its ref and measured: true")
            continue
        saving = mech.get("saving")
        if not (num(saving) and 0 <= saving < 1 and (mech.get("ref") or mech.get("toc"))):
            refuse("RI-A13", f"labour time {name!r}: state labour_band.mechanism.saving (0 to <1) and the "
                             "design mechanism or source that argues it (ref or toc)")
            continue
        floor = today["figure"] * (1 - saving)
        if not num(spec.get("bad")) or spec["bad"] < floor - 1e-9:
            refuse("RI-A13", f"labour time {name!r}: bad end {spec.get('bad')!r} assumes more saving than "
                             f"the band allows; the cautious end is at least today's {today['figure']:g} less "
                             f"the mechanism's {saving:.0%} = {floor:g}")


LABOUR_WORDS = re.compile(r"(minute|hour|\bmins?\b|\bhrs?\b|labour|handl|staff_time|time_per|_time\b)", re.I)


def is_labour_time(name, spec):
    """A labour time: role labour_time, a unit in minutes or hours, or a name that says so."""
    if spec.get("role") == "labour_time":
        return True
    if str(spec.get("unit") or "").lower() in ("minute", "minutes", "hour", "hours", "min", "hr", "hrs"):
        return True
    return bool(LABOUR_WORDS.search(name))


CLAIM_NEG = re.compile(r"\b(not|no|never|nor|yet|cannot|can't|without|if|unless|would|whether|goal|must|"
                       r"needs?|to)\b[^.|;]{0,25}\b(robust|pass(es|ed)?)\b", re.I)
CLAIM_ROBUST = re.compile(r"\brobust\b(?!\s+(needed|required|only if|if))", re.I)
CLAIM_PASS = re.compile(r"\bpass(es|ed)?\b(?!\s+(sheet|mark|chance|rate|only|if))(?!\s*\d)", re.I)
CLAIM_CONTEXT = re.compile(r"\b(AFM|item 30|KR 4\.10|money (part|test))\b", re.I)
CLAIM_EXPLICIT = re.compile(r"\bclaim\s*:\s*pass\b", re.I)
SHEET_LINE = re.compile(r"inputs_sheet\s*:\s*`?([^`\s]+)`?", re.I)


def claim_lines(text):
    """Lines of a run record that claim a pass or a robust state (code fences skipped)."""
    out, fence = [], False
    for n, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        stripped = CLAIM_NEG.sub("", line)
        if CLAIM_EXPLICIT.search(line) or CLAIM_ROBUST.search(stripped) or \
                (CLAIM_PASS.search(stripped) and CLAIM_CONTEXT.search(line)):
            out.append((n, line.strip()))
    return out


def check_claim(record_path, register):
    """Record mode: a run record that claims a pass names a filed, admissible inputs sheet."""
    refusals, notes = [], []
    with open(record_path, encoding="utf-8") as fh:
        text = fh.read()
    claims = claim_lines(text)
    if not claims:
        notes.append("no pass or robust claim found in the record")
        return refusals, notes
    first = f"line {claims[0][0]}: {claims[0][1][:90]}"
    m = SHEET_LINE.search(text)
    if not m:
        refusals.append(f"RI-A9 REFUSED: the record claims a pass ({first}) but names no inputs_sheet; "
                        "file the sheet with its cautious_reading block and run this check before the "
                        "word pass is written")
        return refusals, notes
    cand = m.group(1)
    here = os.path.join(os.path.dirname(os.path.abspath(record_path)), cand)
    spath = here if os.path.isfile(here) else cand
    spath, problem = _filed(spath)
    if problem:
        refusals.append(f"RI-A9 REFUSED: the inputs_sheet {cand!r} {problem}")
        return refusals, notes
    with open(spath, encoding="utf-8") as fh:
        sheet = yaml.safe_load(fh) or {}
    sclaim = (sheet.get("reading") or {}).get("claim")
    if sclaim != "pass":
        # The sheet's claim is the claim. Prose words in the record are not a claim, so a
        # failing or provisional sheet is not refused for them; they print for the reader.
        notes.append(f"RI-A9 note: the sheet claims {sclaim!r}; the record's prose pass words "
                     f"({len(claims)} line(s), first {first}) are not a claim and must not be "
                     "reported as one")
    rec, problem = _filed(((sheet.get("reading") or {}).get("filed") or {}).get("record"))
    if not problem and os.path.abspath(rec) != os.path.abspath(record_path):
        refusals.append("RI-A9 REFUSED: the sheet's reading.filed.record names another record")
    r2, n2 = check(sheet, register)
    return refusals + r2, notes + n2


def main(argv):
    args = [a for a in argv[1:]]
    reg = None
    claim_mode = "--claim" in args
    if claim_mode:
        args.remove("--claim")
    if "--register" in args:
        i = args.index("--register")
        reg = args[i + 1] if i + 1 < len(args) else None
        del args[i:i + 2]
    if len(args) != 1 or ("--register" in argv and reg is None):
        print(__doc__)
        return 2
    path = args[0]
    if reg is None:
        root = vault_root(os.path.dirname(os.path.abspath(__file__)))
        reg = os.path.join(root, REGISTER_REL) if root else None
    try:
        register = load_register(reg)
        if claim_mode:
            refusals, notes = check_claim(path, register)
        else:
            with open(path, encoding="utf-8") as fh:
                sheet = yaml.safe_load(fh) or {}
            refusals, notes = check(sheet, register)
    except (OSError, ValueError, TypeError, yaml.YAMLError) as exc:
        print(f"ERROR: {exc}")
        return 2
    tag = "PRE-CLAIM GATE (VA-208)" if claim_mode else "READING INPUTS (VA-205, VA-207, VA-208)"
    for n in notes:
        print(n)
    if refusals:
        for r in refusals:
            print(r)
        print(f"{tag}: REFUSED, {len(refusals)} line(s). Fix the inputs before the reading leaves the run.")
        return 1
    print(f"{tag}: admissible. The judgement checks RI-S2 and RI-M2 stay with the independent reader.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
