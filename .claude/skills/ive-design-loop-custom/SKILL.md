---
name: ive-design-loop-custom
description: IVE Design Loop — OPTIONAL status-board and router across the nine FIT requirements. As of June 2026 the Diagnose→Theorize→Productize→Simulate loop and the printed margin reading are embedded INSIDE each balm-challenge-N-custom skill — so invoking a challenge skill directly already runs the full loop. Use this wrapper only when you want the cross-challenge status board (which Rn are done, with any warnings carried) and the routing rules between challenges. Nothing here stops progress between requirements (FIT v14 10760). It is no longer required to enforce the loop.
---

<!-- RD-111 FIT block -->
> **FIT Startup is the method (Tom, 24 November 2026: "Fit for everything pls"; RD-111).** Run this skill in FIT Startup's order and on FIT's criteria. Where this file and FIT differ, FIT wins: record the difference in the run and tell the Head of R&D.
> - The status board runs over FIT's nine requirements, not IVE's ten. Use the mapping in the switch note.
> - The switch, and each IVE rule retired or changed: `04-Projects/TMTH_Venture_Studio/R_and_D/rd-111/rd-111-fit-switch-2026-11-24.md`.
> - Price: `04-Projects/TMTH_Venture_Studio/Forge/WS1/pricing-standard.md`. VA-189 (today's route caps price) and VA-191 (per-group ceiling at the key cost removed) are retired wherever this file names them.
> - Also retired at item 30 (run verification standard, content v0.8, 24 November 2026): the per-group price ceiling and the flat 1.25 charge on the cost floor. Each prints only and decides nothing. Item 30 reads FIT's test: margin of safety 50% or more, customer return 50% or more (300% where large sums are at risk upfront), state "robust".
> - A deciding input with no direct data: `04-Projects/TMTH_Venture_Studio/Forge/WS1/estimating-standard.md`.
> - Which site page each step fills: `04-Projects/TMTH_Venture_Studio/Forge/WS1/fit-site-step-map.md`. How the site is worked: `04-Projects/TMTH_Venture_Studio/Operations/fit-site-working-rule-2026-11-24.md`.
> - Write the step's entries in the venture's entries file (`<run folder>/site-entries/`). The keeper enters them on the site and reads them back. This skill does not drive the browser.
> - The verdict stays with the Head of Verification, on the run verification standard as it stands on the day.

<!-- RD-112 nine requirements block -->
> **Nine requirements, in FIT's order (Tom, 24 November 2026: "Sure"; RD-112).** Requirements carry FIT's numbers from today. Run them in this order:
>
> | Step | FIT requirement | Skill to run | Old IVE number |
> |---|---|---|---|
> | Create | R1 critical limiting operation | `balm-challenge-1-custom` | R1 |
> | Create | R2 value bottleneck | `balm-challenge-2-custom` | R2 |
> | Create | R3 gateway barrier | `balm-challenge-7-custom` | R7 |
> | Design Review 1 | after R3 | `ive-fit-verifier-custom` | after old R3 |
> | Exchange | R4 want | `balm-challenge-4-custom` | R4 |
> | Exchange | R5 use | `balm-challenge-5-custom` | R5 |
> | Exchange | R6 buy | `balm-challenge-6-custom` | R6 |
> | Design Review 2 | after R6 | `ive-fit-verifier-custom` | after old R7 |
> | Retain | R7 customer defection | `balm-challenge-8-custom` | R8 |
> | Retain | R8 pricing race | `balm-challenge-9-custom` | R9 |
> | Retain | R9 supplier control | `balm-challenge-10-custom` | R10 |
> | Design Review 3 | after R9 | `ive-fit-verifier-custom` | after old R10 |
> | Simulate | payment-timing check, not a requirement | `balm-challenge-3-custom` | R3 |
>
> - Source: *The Wrong Level* p. 11 to p. 14 (three functions, nine requirements, gateway third). Map of old to new numbers: `04-Projects/TMTH_Venture_Studio/R_and_D/fit-sources/nine-requirements-map-2026-11-24.md`.
> - Skill folders keep their old numbers so the regression checks still find them. A folder's number is not the requirement's number.
> - Where text below says R1 to R10, "ten", F1 (R1 to R3), F2 (R4 to R7) or F3 (R8 to R10), read it through the table: create is R1 to R3, exchange is R4 to R6, retain is R7 to R9, and there are nine requirements. A bare "R3" in old text means the working-capital work, which now runs at Simulate.
> - Old IVE R3's work is kept. It runs at Simulate as the payment-timing check: cash lines for money owed to the venture and not yet paid, costs paid before revenue arrives, and the cost of financing that gap (item 16). It counts toward no requirement total and carries no requirement verdict.
> - A new verdict record names requirements by FIT number, R1 to R9. Old run records keep their old numbers and are not rewritten.


<!-- FIT alignment 24 Nov 2026 -->
> **FIT alignment — 24 November 2026.** Authority: Tom, 24 November 2026: "Fit for everything pls" and "Yes, fix them all". Source: FIT Startup v14 (`06-Resources/IVE/FIT_Startup_snapshot_2026-11-04/landing_page_v14.html`): the architectural risk register (about lines 10757 to 10761), the design review rule (10946 to 10953) and FIT's targets (855). Fault list: `04-Projects/TMTH_Venture_Studio/Operations/plan-90/kr410-root-cause-2026-11-24.md`, section "Design reviews, Simulate and faults A, D and E", faults 1, 2 and 5. Where this file and FIT differ, FIT wins.
>
> - **FIT has no stop between requirements.** The risk register "Replaces the per-requirement sense checks" and is "Deliberately NOT a gate: progress is never blocked" (10760). The design reviews after R3, R6 and R9 end with a choice — proceed, proceed with conditions, or iterate (10950 to 10953) — and "The review is not a gate" (10946).
> - **What prints as information after each requirement:** margin of safety against FIT's 50% target, and customer return against FIT's targets (50–100%+ small ticket, 300–1,000%+ big ticket) (855). A reading below target prints `WARNING — carried to the next challenge`. The 25% and 60% bands print beside them as information only.
> - **Changes in this file:**
>   1. Description and "Read this first": the "FIT gate with teeth" and "loop-back on FAIL" now read as a printed margin reading.
>   2. The bands line and the "you cannot proceed without a FIT PASS" rule are replaced. Bands print as information.
>   3. The sequence and the status board record done, with warnings carried, not PASS / FAIL.
>   4. The gate rule that told the skill to "refuse" a move to the next requirement is removed.
>   5. Step 5 records the reading and moves on. A low reading is carried as a warning. Redesign happens only when a design review chooses iterate.
>   6. The 60% Phase II gate becomes information. FIT's target is 50%.
> - **Not changed:** item 30 and its price-source rule. Item 30 still reads at the verdict, and the verdict stays with the Head of Verification. The routing between requirements and the Consistency Audit prompt are unchanged.
> - **Open for the Head of R&D:** the criteria registry still holds the 25% and 60% bands as gates.

# IVE Design Loop — optional status board / router

**Read this first.** The design loop now lives inside each challenge skill. As of June 2026, every `balm-challenge-N-custom` skill carries its own "This skill IS a design loop" section — the full Diagnose→Theorize→Productize→Simulate sequence, the printed margin reading (correct cost-denominator FMOS, stress test, a warning carried forward when below target), and the pivot discipline. None of these stops the design (FIT v14 10760). **Invoking a challenge skill directly runs the complete loop.** You do not need this wrapper to get the loop. R1's loop is longer: it adds Form-Space Expansion and Select Form between Theorize and Productize (VA-185).

**What this wrapper is still good for:** the cross-challenge view — the status board (which of the nine are done, and which warnings are carried), the routing rules between requirements, and the design review reminders after FIT R3, R6 and R9. It orchestrates. It enforces nothing.

**Targets:** FIT's margin of safety target is 50% or more (v14 855). Our bands print beside it as information only (record: `04-Projects/TMTH_Venture_Studio/Forge/WS1/criteria-registry.md`): per requirement 25 / 15–24 / under 15; Phase II (Simanis) 60 / 25–59 / under 25. They decide nothing. All-worst margins print beside them. Item 30's test decides the move to engineering.

**The rule (FIT v14 10760):** progress is never blocked. Each requirement ends with a printed reading. A reading below target is carried to the next challenge as a warning.

**The sequence for each requirement:**

```
1. DIAGNOSE   — run the BALM challenge skill for R[n]
2. THEORIZE   — run /theory-of-change-custom if a ToC is required
3. PRODUCTIZE — write the Strategy, then update CTM and AOM
4. SIMULATE   — run /ive-fit-verifier-custom
        ↓
   print the reading → mark R[n] done → proceed to R[n+1]
   (below target: carry the warning forward; after R3, R6, R9: design review)
```

**The Strategy comes before CTM/AOM updates.** It operationalises the ToC — it is the design decision. CTM and AOM updates then reflect that decision. Do not update the CTM or AOM until the Strategy is written and confirmed.

---

## Requirement map

| # | Requirement | BALM skill | Named output | CTM phase affected | 4-D product | AOM stream |
|---|---|---|---|---|---|---|
| R1 | Workaround | `/balm-challenge-1-custom` | Workaround Strategy + Workaround ToC | Phase 2 — Consuming (core delivery) | Working Product | Making + Using |
| R2 | Efficacy | `/balm-challenge-2-custom` | Key Monetizable Cost + Efficacy ToC | Phase 2 — Consuming (value realisation) | Working Product | Using |
| R3 | Scaling | `/balm-challenge-3-custom` | Scaling Mechanism | Phase 3 — Paying (working capital) | Payment Product | Making (WC structure) |
| R4 | Attraction | `/balm-challenge-4-custom` | Want Block solution | Phase 1 — Becoming (conviction) | Communications Product | Selling + Marketing |
| R5 | Adoption | `/balm-challenge-5-custom` | Use Block solution | Phase 2 — Consuming (activation) | Working Product | Using |
| R6 | Amortization | `/balm-challenge-6-custom` | Buy Block solution | Phase 3 — Paying (payment trigger) | Payment Product | Using |
| R7 | Gateway Partners | `/balm-challenge-7-custom` | Partner activation mechanism | Phase 1 — Becoming (awareness + sign-up) | Partner Product | Selling |
| R8 | Lock-in | `/balm-challenge-8-custom` | Switching cost mechanism | Phase 2 — Consuming (accumulation) + Phase 4 | Working Product | Using |
| R9 | Lock-out | `/balm-challenge-9-custom` | Lock-Out Strategy + Lock-Out Theory of Change | Phase 4 — Repeating (competitive moat) | Working Product | Making |
| R10 | Leverage | `/balm-challenge-10-custom` | Leverage Strategy + Leverage Theory of Change | Phase 4 — Repeating | All products | All streams |

---

## Opening — orient the session

When the user invokes `/ive-design-loop-custom`, first ask:

> "Which requirement are we working on? And do you have the venture's current CTM and AOM files? (If this is R1, we'll create them from scratch. For R2+, we'll update what's already there.)"

Then display the current status board:

```
VENTURE: [name]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

F1 — Neutralise the Value Barrier
  R1  Workaround        [ ] / [✓ done] / [✓ done, warning carried]
  R2  Efficacy          [ ] / [✓ done] / [✓ done, warning carried]
  R3  Scaling           [ ] / [✓ done] / [✓ done, warning carried]

F2 — Normalise the Customer Routine
  R4  Attraction        [ ] / [✓ done] / [✓ done, warning carried]
  R5  Adoption          [ ] / [✓ done] / [✓ done, warning carried]
  R6  Amortization      [ ] / [✓ done] / [✓ done, warning carried]
  R7  Gateway Partners  [ ] / [✓ done] / [✓ done, warning carried]

F3 — Lock In the Market Position
  R8  Lock-in           [ ] / [✓ done] / [✓ done, warning carried]
  R9  Lock-out          [ ] / [✓ done] / [✓ done, warning carried]
  R10 Leverage          [ ] / [✓ done] / [✓ done, warning carried]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Current: R[n] — [Requirement name]
```

Update this board at the close of every requirement loop.

**No gate between requirements (FIT v14 10760).** If the user asks to move to R[n+1] before the R[n] reading has printed, run the reading first, then move on. Never refuse the move.

---

## Step 1: DIAGNOSE — run the BALM challenge skill

> "Run `/[balm-skill-for-R[n]]` now. Come back here when you have the requirement solution."

While the user works through the BALM skill, the Design Loop waits. When they return with the solution, confirm:

- What is the core design choice? (The strategy — what the venture will do differently)
- What is the critical assumption? (The condition that must be true for the strategy to work)
- What does this change about the cost structure? (More or fewer activities? More or less capital commitment? Higher or lower working capital?)

For R1 and R2, also confirm:
- Has `/theory-of-change-custom` been run for this requirement? If not, prompt them to run it before continuing — the ToC grounds the strategy in a named mechanism, which is required for the T check in the FIT Verifier.

---

## Step 2: THEORIZE — confirm the Theory of Change

For R1, R2, R3, and any requirement where the strategy involves a novel mechanism (not standard industry practice):

> "What is the theory grounding this strategy? Name the mechanism and the precedent."

If the user has run `/theory-of-change-custom`, this is already done — ask them to confirm the named theory and the critical assumption from the ToC output.

If not run yet: prompt them to run it now. The FIT Verifier's T check requires a named theory.

For requirements where the strategy is standard industry practice (no novel mechanism), the T check defaults to PASS — note this explicitly.

---

## Step 3: PRODUCTIZE — write the Strategy, then update CTM and AOM

This step has three sub-steps in order: Strategy first, then CTM, then AOM. The Strategy is the design decision; the CTM and AOM record its operational implications. Skipping 3a means the CTM and AOM have no confirmed design to reflect.

### 3a — Write the Strategy

The Strategy operationalises the Theory of Change. It is the venture's specific answer to the requirement — what it will do, why it works (grounded in the ToC), and how it changes the cost or value structure.

Ask:

> "What is the R[n] Strategy? Specifically:
> - What does the venture do to circumvent or eliminate the challenge named in DIAGNOSE?
> - Why does this work — which mechanism from the ToC fires, and under what conditions?
> - What does this change about the cost structure, value delivered, or working capital requirement?
> - Does this solution create new value, or does it redistribute an existing cost?"

The last question is a test for R3 in particular: cost-shifting is not architecture (see IVE institutional memory). A genuine Strategy creates new value. Confirm this before proceeding.

When the Strategy is confirmed, write it into the BALM design memo's Strategy cell for R[n].

### 3b — CTM update

Using the requirement map table above, identify which CTM phase and 4-D product component this requirement affects.

Ask:

> "What product component does R[n]'s solution add or change? Specifically:
> - Which phase of the customer journey does it affect? (Becoming / Consuming / Paying / Repeating)
> - Which 4-D product delivers it? (Working / Communications / Payment / Partner)
> - What is the specific element? (e.g. 'a peer group session that substitutes for expert facilitation')
> - What state change does it produce in the customer? (Cognitive / Emotive / Behavioural)"

If this is R1 (first requirement): create the CTM from scratch per Section 5 of `/balm-challenge-1-custom` — write `[venture]-ctm-model-at-C1.yaml` and run the generators in `.claude/skills/shared/generators/` (`/ive-ctm-custom` is deprecated — do not invoke; never hand-write the HTML). The CTM starts with standard industry practice; R1's Workaround Strategy is the first override.

If R2+: update mode — add or modify only the affected row(s) in the CTM. Do not rebuild the whole document. Update the relevant phase and sub-phase in the existing CTM file.

Confirm the CTM update is complete before moving to 3c.

### 3c — AOM update

Using the requirement map table, identify which operating unit level and activity stream this requirement affects.

Ask:

> "What activities does R[n]'s product component require? Specifically:
> - Which stream? (Making / Selling / Marketing / Using)
> - Which level? (LMU / Territory / HQ)
> - What role delivers it?
> - How long does it take per unit?
> - What is the volume driver? (per unit / per inquiry at X% conversion / per stage at Y% probability / fixed per LMU)"

If this is R1: create the AOM from scratch per Section 6 of `/balm-challenge-1-custom` — write `[venture]-aom-model-at-C1.yaml` and run the generators in `.claude/skills/shared/generators/` (LMU first; `/ive-aom-custom` is deprecated — do not invoke; never hand-write the HTML).

If R2+: update mode — add or modify only the affected activity rows. Do not rebuild the whole AOM. Confirm the activity cost driver is fully specified (volume driver, time, role, operating level).

Check for the common errors:
- Has a pre-purchase activity been divided by the conversion rate?
- Has a new enabler role been added if the delivery role requires supervision or QA?
- Has a new HQ function been added if R[n]'s solution requires central support (technology, compliance, partner management)?

Confirm the AOM update is complete before moving to Step 4 (SIMULATE).

---

## Step 4: SIMULATE — run the FIT Verifier

With the CTM and AOM updated, the cost structure has changed. Run the verification.

> "Run `/ive-fit-verifier-custom` now. Bring the updated cost floor from the AOM, and willingness to pay and customer value from R2."

**For R1:** The cost floor is the R1-designed BFF cost structure (from the AOM activities just mapped), engineered bottom-up. The Screen required revenue per customer and today's price are not inputs to it, and a floor above the Screen figure is not a failure. Willingness to pay and customer value are not known before R2, so the margin of safety is `not read at R1` (pricing standard section 1a).

**For R2:** R2 engineers the customer value curve and reads willingness to pay. Choose the selling price from the surplus between full unit cost and value, then recalculate required penetration (`Forge/WS1/pricing-standard.md` section 1a). This is the first definitive FMOS check.

**For R3–R10:** The cost structure changes with each requirement (new activities, new product components). Re-run the FIT Verifier with the updated AOM cost floor after each one.

**Updating the fin-sim:** If `/ive-fin-sim-custom` has been built for this venture, update the relevant Group 4 activities with the new AOM rows before running the FIT Verifier. The FIT Verifier should pull costs from the fin-sim if it exists, not from rough estimates.

---

## Step 5: Verdict and routing

### Reading on or above target

> "R[n] — [Requirement name] — ✓ done
> Margin of safety: [X]% (FIT target 50%). Customer return: [X]% (FIT target [small/big ticket]).
>
> Proceed to R[n+1] — [Requirement name]."

Update the status board. Mark R[n] as ✓ done.

### Reading below target

> "R[n] — [Requirement name] — ✓ done, warning carried
> Margin of safety: [X]% (FIT target 50%). `WARNING — carried to the next challenge`.
>
> [Which lever is off: cost floor or willingness to pay, from the reader's output]
> [Which later requirement can move it]
>
> Proceed to R[n+1] — [Requirement name]."

Mark R[n] as ✓ done, warning carried, and list the warning on the status board. Do not hold the move. The user may choose to revise R[n] first; that is their choice, not a rule.

### Design reviews (after FIT R3, R6 and R9)

Run `/ive-fit-verifier-custom`. It prints the four readings and records proceed, proceed with conditions, or iterate (FIT v14 10950 to 10953). Only an iterate choice reopens a requirement. It is a choice, not a fail.

Route to the next requirement:
- R1 → R2 (also trigger `/ive-research-design-custom` before fieldwork if not yet run)
- FIT R3 → Design Review 1 → FIT R4
- FIT R6 → Design Review 2 → FIT R7
- FIT R9 → Design Review 3 → `/ive-consistency-audit-custom` and Simulate

---

## Special routing rules

**R1 → Architecture Generator:** Before running `/balm-challenge-1-custom`, check whether `/ive-architecture-generator-custom` has been run. If not, prompt:
> "Have you run the Architecture Generator to identify Workaround Strategy candidates? If not, run `/ive-architecture-generator-custom` first — it produces the candidate the R1 skill designs from."

**R2 → Research Design:** After R2 is done, prompt:
> "R2 is the last F1 requirement. Before beginning R4 (F2 starts here), run `/ive-research-design-custom` to design a unified fieldwork protocol that covers both R2 analysis and F2 block classification in one wave."

**R3 → FIT Verifier context note:** R3 solves the scaling cost bottleneck (working capital). Its primary impact is on the AOM's cost-of-goods and working capital structure, not on direct labor. Remind the user: "R3's solution should change the working capital cost per unit in the fin-sim (Groups 2–3). Update those inputs before running the FIT Verifier."

**FIT R9 → Consistency Audit:** After FIT R9 (old R10) is marked complete, automatically prompt:
> "All nine requirements complete. Run `/ive-consistency-audit-custom` before finalising the architecture — it checks cross-requirement dependencies that the sequential design process cannot detect."

---

## Resuming a session

If the user invokes `/ive-design-loop-custom` mid-project, ask:
> "Where are you in the requirement sequence? I'll show the status board and pick up from the last completed requirement."

Reconstruct the status board from whatever the user shares about completed requirements. Do not require them to re-run completed requirements — only the current incomplete one.

---

## Core discipline — prior outputs are inputs, not substitutes

Every requirement's diagnostic framework must be applied in full, regardless of how much earlier challenges appear to have addressed the current requirement. The intent of each challenge is maximisation: given the current BFF, how do we use this requirement's framework to extract the most value and remove the most cost?

**The rule:** a previous challenge's mechanism that happens to touch the current requirement is a bonus — it is not a reason to abbreviate the diagnostic. Discovering the overlap is the start of the work, not the end. The full sub-requirement sequence still runs.

**Applied:** if C3's independent assessment org addresses part of the R4 Want Block, that is good architecture. R4 still runs all five sub-requirements. R4 may surface additional conviction mechanisms C3 didn't cover. The framework exists to find what hasn't been found yet.

---

## Notes

- This is a custom skill, protected from Dex updates
- Edit `.claude/skills/ive-design-loop-custom/SKILL.md` to modify
- **BALM skills R3–R10:** skills beyond `/balm-challenge-2-custom` may not yet exist in the vault. If a skill is missing, run the Design Loop steps manually: Diagnose (work through the requirement directly), Theorize (name the theory), Productize (update CTM/AOM), Simulate (FIT Verifier). The reading logic is the same: print, carry any warning, move on.
- **Margin target:** FIT's 50% (v14 855), printed after each requirement and at each design review. The 25% per-requirement bands (25 / 15–24 / under 15) and the 60% Phase II bands print as information only and decide nothing (24 November 2026). All-worst margins print beside them. Item 30's test decides the move to engineering. Band record: `04-Projects/TMTH_Venture_Studio/Forge/WS1/criteria-registry.md`.
- **CTM and AOM update mode:** see Section 5 (CTM) and Section 6 (AOM) inside each `balm-challenge-N-custom` skill — update mode is now venture-specific and lives in the challenge skill, not in the deprecated generic skills. Diagram format specs: `.claude/skills/shared/ctm-diagram-spec.md` and `.claude/skills/shared/aom-diagram-spec.md`.
- **Fin-sim:** if `/ive-fin-sim-custom` has been built, update Group 4 activities after each requirement before running the FIT Verifier. The fin-sim is the source of truth for the cost floor.
- **Related skills:** `/ive-architecture-generator-custom`, `/balm-challenge-1-custom` through `/balm-challenge-10-custom`, `/theory-of-change-custom`, `/ive-fin-sim-custom`, `/ive-fit-verifier-custom`, `/ive-research-design-custom`, `/ive-consistency-audit-custom`. Note: `/ive-ctm-custom` and `/ive-aom-custom` are deprecated — their guidance now lives inside the challenge skills.
