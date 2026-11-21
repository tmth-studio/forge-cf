#!/usr/bin/env python3
"""Probe set for check_form_space.py (VA-185, RD-071; probes per RD-046).

One refused case per clause, each made by changing one field of an admissible record.
Clauses C1 to C17 count 17; sub-cases bring the refused probes to the number printed at the end.
Untested by this file: whether a map is true, whether a form fits the theory or is material,
and verdict prose wider than its fields. Those are judgement items for the Head of Verification.
Run: python3 test_form_space.py
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_form_space import check  # noqa: E402

# Base A: the source case after expansion. Three attempts on one map, loop-back 3, list regenerated.
BASE_A = """FORM SPACE — R1   VA-185
  theory: exposure on one claim is not averaged across many; allows: any form that moves, shares or keeps that exposure, including pooling
  earlier_records: form ledger rows 1 and 4
  actors: buyer, holder, members
  loop_backs: 3
  expanded_at_loop: 3
  next_move: form
  rejects: F1, M1, M2
  rejects_family: no
| form | kind | of | status | right_owner | risk_bearer | upside_recipient | cost_payer | control_holder | reference_or_reason |
|---|---|---|---|---|---|---|---|---|---|
| F1 | form | - | tested | buyer | buyer | buyer | buyer | buyer | r2-a.md fail |
| M1 | mutation | F1 | tested | buyer | buyer | buyer | buyer | buyer | r2-b.md fail |
| M2 | mutation | F1 | tested | buyer | buyer | buyer | buyer | buyer | r2-c.md fail |
| M3 | mutation | F1 | open | buyer | buyer | buyer | buyer | buyer | - |
| F4 | form | - | open | holder | holder | holder | members | holder | - |
| F5 | form | - | open | holder | members | members | members | members | - |
| F6 | form | - | open | holder | holder | holder | members | members | - |

GATE VERDICT
  loop_backs: 3
  form_space: rejects F1, M1, M2 · family: no · expanded at loop 3 · next form · check exit 0
"""

# Base B: every row closed and the family honestly rejected.
BASE_B = """FORM SPACE — R1   VA-185
  theory: exposure on one claim is not averaged across many; allows: any form that moves, shares or keeps that exposure, including pooling
  earlier_records: form ledger rows 1 and 4
  actors: buyer, holder, members
  loop_backs: 2
  expanded_at_loop: 0
  next_move: pivot
  rejects: F1, M1, F4
  rejects_family: yes
| form | kind | of | status | right_owner | risk_bearer | upside_recipient | cost_payer | control_holder | reference_or_reason |
|---|---|---|---|---|---|---|---|---|---|
| F1 | form | - | tested | buyer | buyer | buyer | buyer | buyer | r2-a.md fail |
| M1 | mutation | F1 | tested | buyer | buyer | buyer | buyer | buyer | r2-b.md fail |
| F4 | form | - | tested | holder | members | members | members | members | r1-d.md fail |
| F5 | form | - | screened out | holder | holder | holder | members | holder | no payer for a second route |
"""

# Base C: a pivot row beside the forms. The pivot keeps a map and counts as an attempt.
BASE_C = """FORM SPACE — R1   VA-185
  theory: exposure on one claim is not averaged across many; allows: any form that moves, shares or keeps that exposure, including pooling
  earlier_records: form ledger rows 1 and 4
  actors: buyer, holder, members
  loop_backs: 1
  expanded_at_loop: 0
  next_move: form
  rejects: F1
  rejects_family: no
| form | kind | of | status | right_owner | risk_bearer | upside_recipient | cost_payer | control_holder | reference_or_reason |
|---|---|---|---|---|---|---|---|---|---|
| F1 | form | - | tested | buyer | buyer | buyer | buyer | buyer | r2-a.md fail |
| F4 | form | - | open | holder | members | members | members | members | - |
| P1 | pivot | F1 | open | holder | holder | holder | members | holder | - |
"""

# Replay of the source case as recorded: three attempts on one map, nothing else written down.
SOURCE_REPLAY = """FORM SPACE — R1   VA-185
  theory: exposure on one claim is not averaged across many; allows: any form that moves, shares or keeps that exposure, including pooling
  earlier_records: form ledger rows 1 and 4
  actors: buyer, holder
  loop_backs: 3
  expanded_at_loop: 0
  next_move: mutation
  rejects: F1, M1, M2
  rejects_family: no
| form | kind | of | status | right_owner | risk_bearer | upside_recipient | cost_payer | control_holder | reference_or_reason |
|---|---|---|---|---|---|---|---|---|---|
| F1 | form | - | tested | buyer | buyer | buyer | buyer | buyer | r2-a.md fail |
| M1 | mutation | F1 | tested | buyer | buyer | buyer | buyer | buyer | r2-b.md fail |
| M2 | mutation | F1 | tested | buyer | buyer | buyer | buyer | buyer | r2-c.md fail |
"""

# Base D: a second map tested, others closed, list regenerated. A fourth attempt on map A may continue.
BASE_D = """FORM SPACE — R1   VA-185
  theory: exposure on one claim is not averaged across many; allows: any form that moves, shares or keeps that exposure, including pooling
  earlier_records: none
  actors: buyer, holder, members
  loop_backs: 4
  expanded_at_loop: 3
  next_move: form
  rejects: F1, M1, M2, M3, F4
  rejects_family: no
| form | kind | of | status | right_owner | risk_bearer | upside_recipient | cost_payer | control_holder | reference_or_reason |
|---|---|---|---|---|---|---|---|---|---|
| F1 | form | - | tested | buyer | buyer | buyer | buyer | buyer | r2-a.md fail |
| M1 | mutation | F1 | tested | buyer | buyer | buyer | buyer | buyer | r2-b.md fail |
| M2 | mutation | F1 | tested | buyer | buyer | buyer | buyer | buyer | r2-c.md fail |
| M3 | mutation | F1 | tested | buyer | buyer | buyer | buyer | buyer | r2-d.md fail |
| F4 | form | - | tested | holder | holder | holder | members | holder | r1-d.md fail |
| F5 | form | - | screened out | holder | members | members | members | members | no payer for a second route |
"""

# Base E: three attempts on map A, a second map tested, another still open. Clean until the next attempt on A.
BASE_E = """FORM SPACE — R1   VA-185
  theory: exposure on one claim is not averaged across many; allows: any form that moves, shares or keeps that exposure, including pooling
  earlier_records: none
  actors: buyer, holder, members
  loop_backs: 3
  expanded_at_loop: 3
  next_move: form
  rejects: F1, M1, M2, F4
  rejects_family: no
| form | kind | of | status | right_owner | risk_bearer | upside_recipient | cost_payer | control_holder | reference_or_reason |
|---|---|---|---|---|---|---|---|---|---|
| F1 | form | - | tested | buyer | buyer | buyer | buyer | buyer | r2-a.md fail |
| M1 | mutation | F1 | tested | buyer | buyer | buyer | buyer | buyer | r2-b.md fail |
| M2 | mutation | F1 | tested | buyer | buyer | buyer | buyer | buyer | r2-c.md fail |
| M3 | mutation | F1 | open | buyer | buyer | buyer | buyer | buyer | - |
| P1 | pivot | F1 | open | buyer | buyer | buyer | buyer | buyer | - |
| F4 | form | - | tested | holder | holder | holder | members | holder | r1-d.md fail |
| F5 | form | - | open | holder | members | members | members | members | - |
"""

VERDICT_A = "GATE VERDICT\n  loop_backs: 3\n  form_space: rejects F1, M1, M2 · family: no · expanded at loop 3 · next form · check exit 0\n"

M1_A = "| M1 | mutation | F1 | tested | buyer | buyer | buyer | buyer | buyer | r2-b.md fail |"
M3_A = "| M3 | mutation | F1 | open | buyer | buyer | buyer | buyer | buyer | - |"
F4_B = "| F4 | form | - | tested | holder | members | members | members | members | r1-d.md fail |"
F5_B = "| F5 | form | - | screened out | holder | holder | holder | members | holder | no payer for a second route |"
F1_A = "| F1 | form | - | tested | buyer | buyer | buyer | buyer | buyer | r2-a.md fail |"
F6_A = "| F6 | form | - | open | holder | holder | holder | members | members | - |"

# (clause expected, base, old text, new text, note)
PROBES = [
    ("C1", BASE_A, "FORM SPACE — R1   VA-185", "NOTHING HERE", "no block"),
    ("C2", BASE_A, "  next_move: form\n", "", "field missing"),
    ("C2", BASE_A, "  next_move: form\n", "  next_move: tweak\n", "bad value"),
    ("C2", BASE_A, "  expanded_at_loop: 3\n", "  expanded_at_loop: 4\n", "expanded above loop_backs"),
    ("C2", BASE_A, "  theory: exposure on one claim is not averaged across many; allows", "  theory: [named]; allows", "theory placeholder"),
    ("C3", BASE_A, M1_A, "| M1 | mutation | F1 | tested | buyer | buyer | buyer | buyer | r2-b.md fail |", "wrong column count"),
    ("C4", BASE_A, M1_A, M1_A.replace("tested | buyer", "tested | tbd", 1), "vague cell, also breaks the parent match"),
    ("C4", BASE_C, "| P1 | pivot | F1 | open | holder |", "| P1 | pivot | F1 | open |  |", "empty cell"),
    ("C5", BASE_C, "| P1 | pivot | F1 | open | holder |", "| P1 | pivot | F1 | open | insurer |", "actor not declared"),
    ("C6", BASE_C, "| P1 | pivot |", "| P1 | variant |", "bad kind"),
    ("C6", BASE_C, "| F4 | form | - | open |", "| F4 | form | - | pending |", "bad status"),
    ("C7", BASE_A, F6_A, F6_A.replace("members | members | -", "members | holder | -"), "form with the same map as another"),
    ("C8", BASE_A, M3_A, M3_A.replace("| F1 |", "| F9 |"), "mutation with no parent"),
    ("C8", BASE_A, M3_A, M3_A.replace("open | buyer", "open | holder"), "mutation whose map moved"),
    ("C9", BASE_C, "| F4 | form |", "| F4 | pivot |", "only one form map; a pivot does not count"),
    ("C10", BASE_A, F1_A, F1_A.replace("r2-a.md fail", "-"), "tested with no reference"),
    ("C10", BASE_B, F5_B, F5_B.replace("no payer for a second route", ""), "screened out with no reason"),
    ("C11", BASE_A, "  rejects: F1, M1, M2\n", "  rejects: F1, M1, M2, F4\n", "rejects an open form"),
    ("C12", BASE_A, "  rejects_family: no\n", "  rejects_family: yes\n", "family rejected with rows open"),
    ("C12", BASE_B, "  rejects: F1, M1, F4\n", "  rejects: none\n", "family rejected with nothing rejected"),
    ("C12", BASE_B, "  rejects: F1, M1, F4\n", "  rejects: F1, M1\n", "family rejected with a tested row not rejected"),
    ("C13", BASE_A, "  expanded_at_loop: 3\n", "  expanded_at_loop: 0\n", "three loops, one map, no expansion"),
    ("C14", BASE_A, "  next_move: form\n", "  next_move: mutation\n", "mutation while another map is open"),
    ("C15", BASE_A, M3_A, M3_A.replace("| open |", "| tested |").replace("buyer | - |", "buyer | r2-d.md fail |"), "fourth attempt on one map"),
    ("C16", BASE_A, "  form_space: rejects F1, M1, M2 · family: no · expanded at loop 3 · next form · check exit 0\n", "", "verdict with no form_space line"),
    ("C17", BASE_A, "family: no · expanded", "family: yes · expanded", "verdict wider than the block"),
    ("C17", BASE_A, "GATE VERDICT\n  loop_backs: 3", "GATE VERDICT\n  loop_backs: 1", "verdict understates the loop counter"),
    # Head of Verification's five cases (run-verification-standard.md, rulings on RD-071, ruling 1).
    ("C15", BASE_E, "| M3 | mutation | F1 | open | buyer | buyer | buyer | buyer | buyer | - |", "| M3 | mutation | F1 | tested | buyer | buyer | buyer | buyer | buyer | r2-d.md fail |", "fourth attempt on map A with a second map tested"),
    ("C4", BASE_C, "| P1 | pivot | F1 | open | holder |", "| P1 | pivot | F1 | open | holder+holder |", "one actor written twice in a cell"),
    ("C8", BASE_C, "| P1 | pivot | F1 |", "| P1 | pivot | F9 |", "pivot with no parent row"),
    ("C16", BASE_A, VERDICT_A, "gate verdict — on the architecture\n  loop_backs: 3\n", "lower-case verdict with no form_space line"),
    ("C16", BASE_A, VERDICT_A, VERDICT_A + "\nGATE VERDICT\n  loop_backs: 3\n", "second verdict with no form_space line"),
    # Rulings 4 and 5, and the cases found while fixing the five.
    ("C15", BASE_E, "| P1 | pivot | F1 | open | buyer | buyer | buyer | buyer | buyer | - |", "| P1 | pivot | F1 | tested | buyer | buyer | buyer | buyer | buyer | r2-e.md fail |", "a pivot on one map counts as an attempt on it"),
    ("C15", BASE_D, "  expanded_at_loop: 3\n", "  expanded_at_loop: 0\n", "fourth attempt, others closed, no expansion"),
    ("C17", BASE_A, "GATE VERDICT\n  loop_backs: 3\n", "GATE VERDICT\n  loop_backs: 1 — pivot, stated\n", "verdict loop counter followed by words"),
    # Theory line and earlier records.
    ("C2", BASE_A, "; allows: any form that moves, shares or keeps that exposure, including pooling", "", "theory does not say what it allows"),
    ("C2", BASE_A, "; allows: any form that moves, shares or keeps that exposure, including pooling", "; allows: [named]", "allows left as a placeholder"),
    ("C2", BASE_A, "  earlier_records: form ledger rows 1 and 4\n", "", "earlier records not stated"),
]


def clauses(text):
    return {clause for clause, _ in check(text)}


def main():
    failures = 0

    for name, base in (("BASE_A", BASE_A), ("BASE_B", BASE_B), ("BASE_C", BASE_C), ("BASE_D", BASE_D), ("BASE_E", BASE_E)):
        if check(base):
            print(f"FAIL {name} should be admissible: {check(base)}")
            failures += 1
        else:
            print(f"ok   {name} admissible")

    # After expansion with every other map closed, a mutation may continue.
    closed = BASE_B.replace("  next_move: pivot\n", "  next_move: mutation\n")
    if check(closed):
        print(f"FAIL mutation after closure should be admissible: {check(closed)}")
        failures += 1
    else:
        print("ok   mutation allowed once the other maps are closed")

    # "Gate verdict" in a sentence is not a verdict heading.
    prose = BASE_B + "\nThe gate verdict rejects F1 only.\nGate verdict rejects nothing wider here.\n"
    if check(prose):
        print(f"FAIL prose read as a verdict: {check(prose)}")
        failures += 1
    else:
        print("ok   a sentence naming the gate verdict is not a heading")

    # Cell order and case do not make a different map.
    same = BASE_A.replace(F6_A, "| F6 | form | - | open | HOLDER | holder | holder | members | holder | - |")
    if "C7" not in clauses(same):
        print("FAIL case difference read as a different map")
        failures += 1
    else:
        print("ok   case does not make a different map")
    shared_a = BASE_C.replace("| F4 | form | - | open | holder | members | members | members | members | - |",
                              "| F4 | form | - | open | holder+members | members | members | members | members | - |\n"
                              "| F7 | form | - | open | members + holder | members | members | members | members | - |")
    if "C7" not in clauses(shared_a):
        print("FAIL order of shared actors read as a different map")
        failures += 1
    else:
        print("ok   order of shared actors does not make a different map")

    # RD-102 (18 Nov 2026): a later line that starts "FORM SPACE" is not the block's header.
    # Three runs met this: the script's own result line, quoted in the record, hid the block.
    trailer = BASE_B + "\nRecord checks\n  check_form_space.py\nFORM SPACE clean   (exit 0)\n"
    if check(trailer):
        print(f"FAIL a later 'FORM SPACE clean' line read as the block: {check(trailer)}")
        failures += 1
    else:
        print("ok   a later 'FORM SPACE clean' line is not the block header")
    if "C1" not in clauses(BASE_B.replace("FORM SPACE — R1   VA-185", "FORM SPACE notes")):
        print("FAIL a line that is not the header opened the block")
        failures += 1
    else:
        print("ok   only 'FORM SPACE — R<n>' opens the block")

    replay = clauses(SOURCE_REPLAY)
    if {"C9", "C13"} <= replay:
        print(f"ok   source case refused as recorded: {sorted(replay)}")
    else:
        print(f"FAIL source case not refused as expected: {sorted(replay)}")
        failures += 1

    covered = set()
    for expected, base, old, new, note in PROBES:
        if old not in base:
            print(f"FAIL probe text not found ({expected}, {note})")
            failures += 1
            continue
        got = clauses(base.replace(old, new, 1))
        covered.add(expected)
        if expected in got:
            print(f"ok   {expected} {note} -> {sorted(got)}")
        else:
            print(f"FAIL {expected} {note} -> {sorted(got)}")
            failures += 1

    all_clauses = {f"C{i}" for i in range(1, 18)}
    missing = all_clauses - covered
    print(f"probes: {len(PROBES)} refused, 7 admissible, 1 replay, 2 map-equality; clauses {len(all_clauses)}; clauses with no probe: {sorted(missing) or 'none'}")
    if missing:
        failures += 1
    print("failures:", failures)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
