#!/usr/bin/env python3
"""Check the FORM SPACE block in an R1 record (VA-185, RD-071).

Usage: check_form_space.py <r1-record.md>
Exit 0: clean. Exit 1: refused, with each clause printed. Exit 2: usage or file error.

The definition lives in .claude/skills/shared/form-space.md. This script reads fields only.
It cannot tell whether a map is true, a form fits the theory, or a form is material.
"""
import re
import sys

ALLOCATIONS = ["right_owner", "risk_bearer", "upside_recipient", "cost_payer", "control_holder"]
COLUMNS = ["form", "kind", "of", "status"] + ALLOCATIONS + ["reference_or_reason"]
HEADER_FIELDS = ["theory", "earlier_records", "actors", "loop_backs", "expanded_at_loop", "next_move", "rejects", "rejects_family"]
KINDS = {"form", "mutation", "pivot"}
STATUSES = {"tested", "screened out", "open"}
NEXT_MOVES = {"form", "pivot", "mutation", "customer", "use case", "none"}
VERDICT_HEAD = re.compile(r"^[\s#*_>`]*gate verdict\s*(?:[—–:\-*_`]|on\b|$)", re.M | re.I)
HEADER_RE = re.compile(r"^FORM SPACE\s*[—–-]\s*R\d+\b")
VAGUE = {"", "tbd", "tbc", "unknown", "n/a", "na", "none", "various", "other", "others", "someone", "?", "-", "..."}


def blank(value):
    v = value.strip().lower()
    return v in VAGUE or (v.startswith("[") and v.endswith("]"))


def parse_block(text):
    """Return (header dict, rows list, bad-row count), or None when there is no block."""
    lines = text.splitlines()
    # RD-102 (18 Nov 2026): only the header "FORM SPACE — R<n>" opens the block. A later
    # line such as the script's own result "FORM SPACE clean" used to be read as the block.
    starts = [i for i, line in enumerate(lines) if HEADER_RE.match(line.strip())]
    if not starts:
        return None
    header, rows, bad = {}, [], 0
    for line in lines[starts[-1] + 1:]:
        s = line.strip()
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if set("".join(cells)) <= set("-: "):
                continue
            if cells and cells[0].lower() == "form":
                continue
            if len(cells) != len(COLUMNS):
                bad += 1
                continue
            rows.append(dict(zip(COLUMNS, cells)))
        elif ":" in s and s.split(":", 1)[0].strip() in HEADER_FIELDS and not rows:
            key, value = s.split(":", 1)
            header[key.strip()] = value.strip()
        elif s.startswith("```") or (not s and (rows or bad)):
            break
    return header, rows, bad


def map_of(row):
    return tuple(
        tuple(sorted(p.strip().lower() for p in row[a].split("+"))) for a in ALLOCATIONS
    )


def as_int(value):
    return int(value) if re.fullmatch(r"\d+", value or "") else None


def check(text):
    """Return a list of (clause, message). An empty list is clean."""
    block = parse_block(text)
    if block is None:
        return [("C1", "no FORM SPACE block")]
    header, rows, bad = block
    out = []

    for field in HEADER_FIELDS:
        if field not in header:
            out.append(("C2", f"header field missing: {field}"))
    if "actors" in header and blank(header["actors"]):
        out.append(("C2", "header field empty: actors"))
    if "theory" in header:
        named, sep, allows = header["theory"].partition("; allows:")
        if blank(named):
            out.append(("C2", "header field empty: theory"))
        if not sep or blank(allows):
            out.append(("C2", "theory does not say what it allows"))
    if "earlier_records" in header:
        earlier = header["earlier_records"]
        if earlier.strip().lower() != "none" and blank(earlier):
            out.append(("C2", "earlier_records is empty: name the records read, or write none"))
    loops = as_int(header.get("loop_backs"))
    expanded = as_int(header.get("expanded_at_loop"))
    if "loop_backs" in header and loops is None:
        out.append(("C2", "loop_backs is not a whole number"))
    if "expanded_at_loop" in header and expanded is None:
        out.append(("C2", "expanded_at_loop is not a whole number"))
    if loops is not None and expanded is not None and expanded > loops:
        out.append(("C2", "expanded_at_loop is above loop_backs"))
    next_move = header.get("next_move", "").lower()
    if "next_move" in header and next_move not in NEXT_MOVES:
        out.append(("C2", f"next_move not recognised: {next_move}"))
    family = header.get("rejects_family", "").lower()
    if "rejects_family" in header and family not in {"yes", "no"}:
        out.append(("C2", "rejects_family must be yes or no"))

    if bad:
        out.append(("C3", f"{bad} row(s) with the wrong number of columns"))
    if not rows:
        out.append(("C3", "the table has no rows"))
        return out

    actors = {a.strip().lower() for a in header.get("actors", "").split(",") if a.strip()}
    for row in rows:
        for a in ALLOCATIONS:
            parts = [p.strip() for p in row[a].split("+")]
            if any(blank(p) for p in parts):
                out.append(("C4", f"{row['form']}: {a} is empty or vague"))
            elif len({p.lower() for p in parts}) != len(parts):
                out.append(("C4", f"{row['form']}: {a} names one actor twice"))
            elif actors and any(p.lower() not in actors for p in parts):
                out.append(("C5", f"{row['form']}: {a} names an actor not declared"))
        if row["kind"].lower() not in KINDS:
            out.append(("C6", f"{row['form']}: kind not recognised"))
        if row["status"].lower() not in STATUSES:
            out.append(("C6", f"{row['form']}: status not recognised"))
        if row["status"].lower() == "tested" and blank(row["reference_or_reason"]):
            out.append(("C10", f"{row['form']}: tested with no reference"))
        if row["status"].lower() == "screened out" and blank(row["reference_or_reason"]):
            out.append(("C10", f"{row['form']}: screened out with no reason"))

    by_id = {r["form"]: r for r in rows}
    forms = [r for r in rows if r["kind"].lower() == "form"]
    seen = {}
    for row in forms:
        m = map_of(row)
        if m in seen:
            out.append(("C7", f"{row['form']}: same map as {seen[m]}, so it changes no allocation"))
        else:
            seen[m] = row["form"]
    for row in rows:
        kind = row["kind"].lower()
        if kind in {"mutation", "pivot"}:
            parent = by_id.get(row["of"]) if row["of"] != row["form"] else None
            if parent is None:
                out.append(("C8", f"{row['form']}: {kind} with no parent row"))
            elif kind == "mutation" and map_of(parent) != map_of(row):
                out.append(("C8", f"{row['form']}: map differs from its parent, so it is a form"))
    if len({map_of(r) for r in forms}) < 2:
        out.append(("C9", "fewer than two different maps among the forms"))

    tested = [r for r in rows if r["status"].lower() == "tested"]
    rejects_raw = header.get("rejects", "")
    rejects = [] if rejects_raw.lower() in {"", "none"} else [x.strip() for x in rejects_raw.split(",")]
    for form_id in rejects:
        row = by_id.get(form_id)
        if row is None or row["status"].lower() != "tested":
            out.append(("C11", f"rejects names {form_id}, which was not tested"))
    if family == "yes":
        if any(r["status"].lower() == "open" for r in rows):
            out.append(("C12", "rejects_family: yes with a row still open"))
        if not rejects:
            out.append(("C12", "rejects_family: yes with nothing rejected"))
        elif any(r["form"] not in rejects for r in tested):
            out.append(("C12", "rejects_family: yes with a tested row not rejected"))

    tested_maps = {map_of(r) for r in tested}
    one_map = len(tested_maps) == 1
    other_open = one_map and any(
        r["status"].lower() == "open" and map_of(r) not in tested_maps for r in rows
    )
    expanded_ok = expanded is not None and expanded >= 3
    if loops is not None and loops >= 3 and one_map and not expanded_ok:
        out.append(("C13", "three loop-backs on one map and the list of forms was not regenerated"))
    if loops is not None and loops >= 3 and one_map and next_move == "mutation" and other_open:
        out.append(("C14", "next move is a mutation on one map while a form with another map is open"))
    # Attempts count per map. A tested pivot counts on its map; it supplies no second map in C9.
    attempts = {}
    for row in tested:
        attempts.setdefault(map_of(row), []).append(row["form"])
    for m, ids in attempts.items():
        if len(ids) >= 4:
            open_elsewhere = any(r["status"].lower() == "open" and map_of(r) != m for r in rows)
            if not expanded_ok or open_elsewhere:
                out.append(("C15", f"attempt {len(ids)} on one map ({', '.join(ids)}), not preceded by expansion and closure of the others"))

    heads = list(VERDICT_HEAD.finditer(text))
    for i, head in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        section = text[head.start():end]
        fs_line = re.search(r"^\s*form_space:(.*)$", section, re.M | re.I)
        if fs_line is None:
            out.append(("C16", f"gate verdict {i + 1} has no form_space line"))
        elif "family: yes" in fs_line.group(1).lower() and family != "yes":
            out.append(("C17", f"gate verdict {i + 1} claims the family is rejected and the block does not"))
        if i == len(heads) - 1:
            lb = re.search(r"^\s*loop_backs:\s*(\d+)", section, re.M | re.I)
            if lb and loops is not None and int(lb.group(1)) != loops:
                out.append(("C17", "verdict loop_backs differs from the block"))
    return out


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as f:
            text = f.read()
    except OSError as err:
        print(f"cannot read {argv[1]}: {err}")
        return 2
    refusals = check(text)
    if not refusals:
        print("FORM SPACE clean")
        return 0
    for clause, message in refusals:
        print(f"REFUSED {clause}: {message}")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
