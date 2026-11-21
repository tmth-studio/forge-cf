#!/usr/bin/env python3
"""Check that a market model states a sourced market size for each customer group (VA-196, formerly VA-192; RD-081).

Usage: check_market_size.py <venture-tam-model.yaml>
Exit 0: clean (or warned, for a model dated before the rule). Exit 1: refused. Exit 2: usage or file error.

R2 does not close until every customer group the venture addresses carries a market size,
as a count and in pounds, each with a source. The simulation reads the count from here.

A customer group is a segment in `proposed_segments` that holds at least one sub-class whose
addressability is not "not". Each such segment carries:

    market_size:
      count:  {value, low, high, unit, tier, source}   # demand units a year
      pounds: {value, low, high, unit, tier, source}   # money a year on the group's key cost

Clauses (one refused probe each, in test_market_size.py):
  M1  every addressed customer group carries a market_size block
  M2  the count names its source
  M3  the count is a measurement: tier T1, T2 or T3, and its source does not say it is assumed,
      inferred or owed
  M4  the count is three numbers with low <= value <= high
  M5  the pounds figure is present
  M6  the pounds figure names its source and a tier other than unmeasured, with numbers in order
      (it may be tier T4 where it is derived from the measured count and the key cost)

Models dated before RULE_FROM are warned, not refused, so a record closed before the rule is
not reopened by it. This script reads fields only. Whether a named source measures the count
it is cited for is a judgement for the Head of Verification.

This file sits outside the sealed shared checkers on purpose (RD-071 pattern). It does not
change validate_tam_model.py.
"""
import re
import sys

try:
    import yaml
except ImportError:
    print("ERROR: pyyaml is not installed.")
    sys.exit(2)

RULE_FROM = "2026-11-13"
MEASURED_TIERS = {"T1", "T2", "T3"}
ANY_TIER = {"T1", "T2", "T3", "T4", "ESTIMATE"}
NOT_A_SOURCE = re.compile(r"^\s*(⚠|assumed|inferred|owed)\b|\bassumed\b", re.I)
OWED_MARK = re.compile(r"\bOWED\b")   # capitals only: "money owed" in a source is not the mark


def _numbers(q):
    vals = [q.get(k) for k in ("value", "low", "high")]
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in vals):
        return None
    return vals


def groups(model):
    """The addressed customer groups: proposed segments holding a sub-class not marked 'not'."""
    verdict = {sc.get("id"): sc.get("addressability") for sc in model.get("sub_classes", []) or []}
    out = []
    for seg in (model.get("proposed_segments") or {}).get("segments", []) or []:
        ids = seg.get("sub_classes", []) or []
        if any(verdict.get(i) not in (None, "not") for i in ids):
            out.append(seg)
    return out


def check(model):
    """Return a list of (clause, message). Empty means clean."""
    found = []
    segs = groups(model)
    if not segs:
        found.append(("M1", "no addressed customer group in proposed_segments — R2 has no group to size"))
    for seg in segs:
        sid = seg.get("id", "?")
        ms = seg.get("market_size")
        if not isinstance(ms, dict):
            found.append(("M1", f"{sid}: no market_size block. State the group's market size as a count and in pounds"))
            continue
        count = ms.get("count")
        if not isinstance(count, dict):
            found.append(("M1", f"{sid}: market_size has no count"))
        else:
            src = str(count.get("source") or "").strip()
            if not src:
                found.append(("M2", f"{sid}: the count names no source"))
            if count.get("tier") not in MEASURED_TIERS:
                found.append(("M3", f"{sid}: the count is tier {count.get('tier')!r}. A market size is a measurement: T1, T2 or T3"))
            elif src and (NOT_A_SOURCE.search(src) or OWED_MARK.search(src)):
                found.append(("M3", f"{sid}: the count's source says it is assumed, inferred or owed. That is not a measurement"))
            nums = _numbers(count)
            if nums is None:
                found.append(("M4", f"{sid}: the count needs value, low and high as numbers"))
            elif not (nums[1] <= nums[0] <= nums[2]) or nums[1] <= 0:
                found.append(("M4", f"{sid}: the count reads low {nums[1]}, value {nums[0]}, high {nums[2]}. Need 0 < low <= value <= high"))
        pounds = ms.get("pounds")
        if not isinstance(pounds, dict):
            found.append(("M5", f"{sid}: market_size has no pounds figure"))
        else:
            if not str(pounds.get("source") or "").strip() or pounds.get("tier") not in ANY_TIER:
                found.append(("M6", f"{sid}: the pounds figure needs a source and a tier (T1 to T4); tier {pounds.get('tier')!r}"))
            else:
                nums = _numbers(pounds)
                if nums is None or not (nums[1] <= nums[0] <= nums[2]):
                    found.append(("M6", f"{sid}: the pounds figure needs value, low and high as numbers in order"))
    return found


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    try:
        with open(sys.argv[1], encoding="utf-8") as fh:
            model = yaml.safe_load(fh)
    except OSError as exc:
        print(f"ERROR: {exc}")
        sys.exit(2)
    found = check(model)
    hard = str(model.get("date", "")) >= RULE_FROM
    print(f"market size check (VA-196) · {sys.argv[1]} · dated {model.get('date')}")
    if not found:
        print("clean: every addressed customer group states a sourced market size, count and pounds")
        sys.exit(0)
    label = "REFUSED" if hard else "WARNING (model dated before " + RULE_FROM + ")"
    for clause, msg in found:
        print(f"  {label} [{clause}] {msg}")
    sys.exit(1 if hard else 0)


if __name__ == "__main__":
    main()
