# Form space: what counts as a different form (VA-185, RD-071)

This file is the one definition. Skills and rules point here and do not restate it. It replaces the earlier new-candidate wording of VA-184 and the "mutation" wording of VA-151 and VA-177 from 7 Nov 2026. Past records stand as written.

## The question the rule asks

When a form fails, what has been rejected: that form, or every form the theory allows? Which forms has the theory allowed that no one has written down?

## The allocation map

Every form states five allocations. Each one names who, from a list of actors the run declares.

| Field | Question |
|---|---|
| `right_owner` | Who owns the right or asset the business turns on? |
| `risk_bearer` | Who loses money if the outcome goes badly? |
| `upside_recipient` | Who receives the recovery or the gain if it goes well? |
| `cost_payer` | Who pays the running cost of operating it? |
| `control_holder` | Who decides what happens to it? |

## Three kinds of change

| Kind | Test | What it counts as |
|---|---|---|
| **Mutation** | The change is only to price, threshold, timing or percentage, and the map is unchanged | A tactic on rung 1 of the search ladder. Not a candidate. |
| **Form** | Same theorem, and at least one allocation changes | A candidate on rung 3 |
| **Pivot** | The theorem changes: what is sold, or which cost line is removed. The map may match or differ. | A candidate on rung 2 |

The map decides, not the label. A percentage change that moves who bears the risk is a form. A "mutual" or a "pool" that leaves every allocation where it was is not a different form because of its name.

A new candidate under VA-184 differs from every ledger entry in its theorem, in its allocation map, or in its customer or use case. A change in a number alone is a mutation and not a candidate.

An older sense survives in R1 to R10: "BFF mutation", "adopted mutation" and "mutation gate" mean a real change to the business form against the conventional one. Those words keep that sense. "Mutation" alone in the search ladder and in this rule has the sense above.

## The R1 block

R1 prints this block in every turn, between the theory of change and the strategy.

```
FORM SPACE — R1   VA-185
  theory: [named theory the forms share]; allows: [the kinds of form the theory allows, and anything it rules out]
  earlier_records: [files and ledger rows read for earlier forms of this venture or market, or none]
  actors: [comma-separated list; each map cell uses only these, joined by + where several share]
  loop_backs: n
  expanded_at_loop: n
  next_move: form | pivot | mutation | customer | use case | none
  rejects: [form ids, comma-separated, or none]
  rejects_family: no | yes
| form | kind | of | status | right_owner | risk_bearer | upside_recipient | cost_payer | control_holder | reference_or_reason |
|---|---|---|---|---|---|---|---|---|---|
| F1 | form | - | tested | ... | ... | ... | ... | ... | [file and verdict] |
| M1 | mutation | F1 | tested | ... | ... | ... | ... | ... | [file and verdict] |
| F2 | form | - | open | ... | ... | ... | ... | ... | - |
| F3 | form | - | screened out | ... | ... | ... | ... | ... | [why] |
```

- `kind` is form, mutation or pivot. `of` names the row a mutation or pivot came from.
- `status` is tested, screened out or open. This table is the form-coverage matrix.
- `expanded_at_loop` is the loop-back at which the list of forms was last regenerated. It is 0 on the first turn.
- `theory` says what the theory allows as well as what it claims. The list of forms is read against this line, and a bare statement of the problem can read as a ban on a form.
- `earlier_records` names what was read. Each risk or ownership form those records hold goes in as a row, with that record as its reference. Item 31 of the run verification standard reads this field row by row (`earlier_records_read`, `earlier_forms`).

## Scope of a verdict

A failed Simulate rejects the form tested and nothing wider. `rejects` names tested rows only. `rejects_family: yes` needs every row closed (tested or screened out), every tested row rejected, and at least two different maps among the forms. Until then the only true statement is "this form fails".

## The third loop

After three loop-backs, compare the maps of everything tested. If they all keep one map, regenerate the list of forms before any further mutation, and write the loop-back in `expanded_at_loop`. Attempts count per map, so testing a form on a second map does not reset the count on the first. A tested pivot counts as an attempt on its map, and does not supply the second map among the forms. A fourth attempt on one map needs the list regenerated first, and is refused while a form with another map is still open. Once the others are tested or screened out with a reason, a mutation may continue. It stays a tactic and is not a new candidate.

## What the checking script can and cannot do

`balm-challenge-1-custom/scripts/check_form_space.py` reads the block and refuses what is missing or inconsistent. It cannot tell whether a map is true, whether a form fits the theory, whether a form is material, or whether the verdict's prose claims more than its fields. Those are for the Head of Verification.

## Canon

Alternatives generation and trade study: SEBoK *Analysis and Selection between Alternative Solutions*; NASA SE Handbook §6.8; ISO/IEC/IEEE 15288 §6.4.4 and §6.3.3. 15288 allocates functions to elements. Allocating rights, risk, upside, cost and control among actors has no SE analogue found: a venture-specific finding.
