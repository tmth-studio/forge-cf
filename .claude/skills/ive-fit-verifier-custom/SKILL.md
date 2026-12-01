---
name: ive-fit-verifier-custom
description: FIT Design Review reader for IVE ventures. At Design Reviews 1 to 3 (after FIT R3, R6 and R9) it prints FIT's four readings — customer return, margin of safety, key revenue drivers and key cost drivers — against FIT's targets, and records the review's choice — proceed, proceed with conditions, or iterate. Not a gate. Nothing it prints stops a design.
---

<!-- RD-111 FIT block -->
> **FIT Startup is the method (Tom, 24 November 2026: "Fit for everything pls"; RD-111).** Run this skill in FIT Startup's order and on FIT's criteria. Where this file and FIT differ, FIT wins: record the difference in the run and tell the Head of R&D.
> - Read the margin on FIT's targets (margin of safety at least 50%, customer return 50% to 100% small ticket, 300% to 1,000% where large sums are at risk before value arrives). Which reading decides a verdict is the Head of Verification's item 30.
> - The switch, and each IVE rule retired or changed: `04-Projects/TMTH_Venture_Studio/R_and_D/rd-111/rd-111-fit-switch-2026-11-24.md`.
> - Price: `04-Projects/TMTH_Venture_Studio/Forge/WS1/pricing-standard.md`. VA-189 (today's route caps price) and VA-191 (per-group ceiling at the key cost removed) are retired wherever this file names them.
> - Also retired at item 30 (run verification standard, content v1.0; retired from v0.8, 24 November 2026): the per-group price ceiling and the flat 1.25 charge on the cost floor. Each prints only and decides nothing. Item 30 reads FIT's test: margin of safety 50% or more, customer return 50% or more (300% where large sums are at risk upfront), state "robust".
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
> **FIT alignment — 24 November 2026.** Authority: Tom, 24 November 2026: "Fit for everything pls" and "Yes, fix them all". Source: FIT Startup Design Reviews 1 to 3 (`06-Resources/IVE/FIT_Startup_snapshot_2026-11-04/landing_page_v14.html`, about lines 6675 to 6968; review fields at 6739, 6744, 6751 and 6756, repeated at about 6837 to 6854 and 6935 to 6952), the review rule (10946 to 10953) and FIT's targets (855). Fault list: `04-Projects/TMTH_Venture_Studio/Operations/plan-90/kr410-root-cause-2026-11-24.md`, section "Design reviews, Simulate and faults A, D and E", faults 1, 5 and 8. Where this file and FIT differ, FIT wins. This note governs every place below that it names.
>
> - **FIT's design review reads four things** "to sense-check the financial viability of the current business concept before continuing" (6734): customer ROI (6739), margin of safety (6744), key revenue drivers (6751) and key cost drivers (6756). The three reviews come after R3, R6 and R9.
> - **The review is not a gate** (10946: "The review is not a gate. Its job is to make the carried exposure explicit and record a decision about it"). It ends with a choice: proceed, proceed with conditions, or iterate (10950 to 10953). FIT also says of carried risk: "Deliberately NOT a gate: progress is never blocked" (10760).
> - **What this skill prints at each review, each as information:**
>   - margin of safety = (low willingness to pay − high full unit cost) ÷ high full unit cost, against FIT's target of 50% or more (855)
>   - customer return = low value ÷ high price − 1, against FIT's targets: 50% to 100% or more for a small ticket, 300% to 1,000% or more for a big ticket (855)
>   - the key revenue drivers and the key cost drivers, each with its figure and source
>   - a reading below target prints `WARNING — carried to the next challenge`. A warning is not a stop.
> - **Changes in this file:**
>   1. The description, Step 6, Step 7 and the notes: the skill records the review's choice (proceed, proceed with conditions, iterate). It gives no PASS, BORDERLINE or FAIL on the margin and sends nothing back.
>   2. The 25% test (the "test" line and the F1-to-F2 gate) is now a printed reading. It decides nothing.
>   3. The 25% per-requirement bands and the 60% Phase II bands print as information beside FIT's 50%. The 60% comes from Simanis, *Built to Hold*, not FIT. FIT's target is 50% (855).
>   4. The line that said FIT's 50% targets are "Not IVE marks" is replaced. They are the targets each review prints against.
>   5. Customer return is one of the four review readings. The line that said it "decides nothing" now says it prints against FIT's targets at each review.
>   6. Key revenue drivers and key cost drivers are added to the review print (Step 4 and Step 6).
>   7. The skill may also be run after any single requirement, for a printed reading. It never holds a requirement.
>   8. "Moving a design to engineering" no longer quotes the 6 November IVE pass (v0.6/v0.7, "both 25% or more, a borderline is a fail"). It now states item 30 as in force: content v0.8, 24 November 2026, FIT's test — margin of safety 50% or more and customer return 50% or more (300% where large sums are at risk upfront), at the cautious ends, at the stated at-scale volume. The 25% readings print only. The Head of Verification owns item 30.
>   9. The F3 barrier scores (C8, C9, C10, Step 5b) have no FIT source. Their threshold of 5, their "verdict bands", C10's "architecture needs redesign" and its NCR trigger now print as diagnostics and risk-register rows. Nothing there sends the design back.
> - **Not changed:** item 30 and its price-source rule (fault D). Item 30 still reads at the verdict, and the verdict stays with the Head of Verification. The sealed checking scripts (`fit_margin.py`, `check_record_sums.py`) run as before and their results print. The I and T checks and the F3 barrier scores print as before.
> - **Open for the Head of R&D:** the criteria registry still holds the 25% and 60% bands as gates. This file no longer reads them as gates.

# IVE FIT Verifier

## Architecture discipline — assess only from confirmed challenges

**Only assess cost floor, customer value, willingness to pay and viability using inputs grounded in challenges formally completed (marked ✓) at or before the current point in the IVE sequence.**

Do not include value claims or cost assumptions from mechanisms not yet established. If a value driver or cost input requires a later challenge, flag it as `[REQUIRES C[N]+]` and exclude it from the verdict calculation. The FIT Verifier assesses the architecture as it exists now — not as it will exist when fully designed.

---

## Moving a design to engineering: item 30, FIT's test (content v1.0; FIT's test from v0.8, 24 November 2026)

Item 30 of the run verification standard now reads FIT's test (`04-Projects/TMTH_Venture_Studio/Forge/WS1/run-verification-standard.md`, content v1.0; FIT's test from v0.8, 24 November 2026; Tom, 24 November 2026: "Fit for everything pls"). It replaces the 6 November "lets stick to ours" IVE pass and the v0.6/v0.7 test. This section does not change the review readings below.

**Item 30 reads FIT's test at the cautious ends, at the stated at-scale volume:**
- margin of safety 50% or more
- customer return 50% or more, or 300% or more where large sums are at risk upfront

The old 25% all-worst tests (fit margin = price ceiling ÷ cost floor − 1; business margin = price ÷ whole cost − 1) still print. They decide nothing. "A borderline is a fail" no longer applies. The Head of Verification owns item 30.

**Who decides:** this skill prints the readings. The Head of Verification gives the verdict. This skill gives no PASS or FAIL on the margin. Step 6 records the design review's choice: proceed, proceed with conditions, or iterate (FIT v14 10950 to 10953).

**The 25% and 60% bands are information only (24 November 2026).** 25% per requirement, with its 15–24 and under-15 bands, prints beside FIT's 50% target and does not stop the run (Tom, 9 November 2026: "Just optimise for creating something that passes all challenges"). A low reading tells the later challenges what they must close. 60% (Simanis, *Built to Hold*), with its 25–59 and under-25 bands, also prints as information. FIT's target is 50% (v14 855). All-worst margins print at each challenge and decide only at item 30.

**FIT's targets are the marks each review prints against (FIT v14 855; 24 November 2026):** margin of safety 50% or more; customer return 50% to 100% or more for a small ticket, 300% to 1,000% or more for a big ticket. (This line used to say these were "Not IVE marks". That was out of date: Tom, 24 November 2026, "Fit for everything pls".) FIT's other figures (2.25 and 6, the money-at-risk band, price solved at 25 or 40, stated at-scale volume) stay a reference under FIT's name. Older records keep their dates; their verdicts are not rewritten. The text replaced on 6 November is in `04-Projects/TMTH_Venture_Studio/R_and_D/rd-068-ive-restored-2026-11-06.md`.

---

Runs FIT's Design Reviews 1 to 3: after FIT R3 (create), after FIT R6 (exchange) and after FIT R9 (retain). It is not a gate between functions (FIT v14 10946).

**The reading:** the four things FIT's review reads (v14 6739 to 6756): customer return, margin of safety, key revenue drivers and key cost drivers. Each prints against FIT's targets. The 25% margin prints beside them as information and decides nothing.

Then the review records one choice (v14 10950 to 10953):
- **Proceed** — risks understood and carried
- **Proceed with conditions** — continue, with named risks to resolve by a stated point
- **Iterate** — reopen requirements and redesign before continuing. This is the review's choice, not a fail. Diagnose which lever is off and name the requirement to reopen.

---

**Star items (run verification standard content v1.0, 25 November 2026):** ★ 18, 24, 28 (independence only), 32 (staff test only). Items 16 and 31 carry no star: they print and correct the record. A reading at exactly its bar passes (50 is a pass). Gate readings per requirement print only; item 27's 60 decides Phase II capital only. Head of R&D, RD-119.

## Where this fits in the IVE sequence

```
R1 → R2 → R3 → Design Review 1 → R4 → R5 → R6 → Design Review 2
   → R7 → R8 → R9 → Design Review 3 → Simulate
(FIT numbers. Each review prints four readings and records
 proceed / proceed with conditions / iterate. No review blocks progress.)
```

This is not a model-building exercise. It is a sense-check. It takes five to ten minutes. Do not skip it.

---

## The FIT diagnostic

**F — Financial Margin of Safety (FMOS)**
The gap between the low-point estimate of customers' willingness to pay and the high-point estimate of total unit costs (including cost of capital), expressed as a percentage of the high-point unit cost estimate. Source: Simanis, *Built to Hold* (Jan 2025, p. 7).

`FMOS = (Low willingness to pay − High full unit cost) / High full unit cost`

A 50% FMOS means the venture remains profitable even if total unit costs rise 50% above the high-end cost estimate (or if unit prices fall 33% below the low-end price estimate). The average cost overrun for complex engineering projects is 62% (Flyvbjerg & Gardner, 2023) — so ≥60% is the IVE target before Phase II.

**The target the reading prints against is FIT's: 50% or more (v14 855).** Below 50%, print `WARNING — carried to the next challenge`. Design continues.

Our own bands print beside it as information only (24 November 2026). They label nothing and decide nothing. Their canonical record is `04-Projects/TMTH_Venture_Studio/Forge/WS1/criteria-registry.md`:
- **Per-requirement bands:** 25% or more · 15–24% · under 15%. Printed as information. A low reading tells the later requirements what to close.
- **Phase II bands (Simanis, *Built to Hold*):** 60% or more · 25–59% · under 25%. Printed as information. FIT's target is 50%. The average complex-project overrun is 62% (Flyvbjerg & Gardner, 2023), which is why the 60% line is printed.

**Corner set — the "residue at its legal minimum" corner (VA-149, RD-035 (Head of R&D, 21 Sep 2026, object-after 23 Sep 12:30)).** Wherever the cost floor carries a statutory or licensed line — hours a rule reserves to a licensed person, a filing, a regulated assessment — the verifier runs one more corner. That corner is the floor with the line at the minimum the law fixes, read from the statute or regulator text R1 cited, not from the hours the profession spends. The margin is reported at that corner beside the others. Testing the neighbourhood of an assumed figure (a fee line, a rate, a client count) and never the figure itself is the defect a loop-back of 17 September 2026 found. `[evidence: VA-149]` A floor that carries such a line with no R1 source for the minimum is reported as **unverifiable at this corner**, and the verdict is capped at PROVISIONAL.

Always report FMOS against FIT's 50% target first, then print the gap to 25% and to 60% as information.

**I — Intrinsic Performance Capability**
Does the BFF have a built-in cost-reduction mechanism, or does it rely on operational efficiency? A BFF that is cheap only when run perfectly is not IVE-grade architecture.

**T — Theorem-Driven Design**
Is the Workaround Strategy grounded in a proven theory (social learning, peer accountability, process substitution)? Architecture without a mechanism of action is a guess.

This skill runs all three checks. F is quantitative. I and T are qualitative.

---

## R1 form space (VA-185; Head of Verification, 7 November 2026)

At R1, run `balm-challenge-1-custom/scripts/check_form_space.py` on the record. Any exit other than 0 is a finding. Exit 0 is not enough: print the `FORM SPACE READ` block in item 31 of `run-verification-standard.md`. A reading of "this form fails" is admissible. A reading against a family of forms is admissible only with `rejects_family: yes`, exit 0, and `screening_reasons` holding for every screened-out row.

## Step 1: Establish context

Ask the user:

1. **What is the venture?** One sentence.
2. **What is the unit of transaction?** (e.g. "one loan disbursed", "one dispute resolved", "one month of service")
3. **What is the target scale?** Units per year at the scale the architecture is designed for.
4. **What are the three reference volumes?** Pilot (launch cohort, units/month), Ramp (intermediate — typically 20–30% of at-scale, units/month), At-scale (design scale, units/month). These become the three columns in the unit economics table.

Do not proceed without these four. They frame every number that follows.

---

## Step 2: Collect the R1 cost floor

The cost floor is the total cost to deliver one unit across **all four cost layers**. FMOS calculated on only some layers is always too optimistic — and will show a margin that the full architecture does not have.

**The four layers (PVC → RC → SC → IC):**

| Layer | What it includes | Expressed per unit as |
|---|---|---|
| **PVC** (Product Variable Cost) | Cost of goods — upfront capital committed per unit before revenue | £X per unit |
| **RC** (Running Cost) | Direct labor (all activities) + general operating (rent, software, comms) | £X per unit |
| **SC** (Startup & Scaling Cost) | CapEx + Development & launch + **customer acquisition** (SC is usually significant — often larger than RC per unit) | SC total ÷ investment period ÷ annual volume |
| **IC** (Investment Cost) | Debt cost + equity cost (required IRR on capital); includes two types of WC — see below | Cost of capital × capital at risk |

**Two types of working capital — keep separate:**
- **WC to fill losses** — cash needed to fund operational losses during the ramp from zero to at-scale customer base → IC
- **WC for customer financing** — cash tied up in the gap between cash-out (commitment per unit) and cash-in (settlement received); formula: `cost_of_goods × (cost_of_capital/12) × weighted_avg_months_to_resolution` → IC, and typically the **dominant cost driver** for capital-commitment models, microfinance being the published example `[evidence: CS-10]`

Both types of WC are IC, not RC. Do not treat them as operating costs.

Ask:

> "What does it cost to deliver one unit at your target scale across all four layers — PVC, RC, SC, and IC? If you've run `/ive-fin-sim-custom`, give me the 'total costs per unit' line from the unit economics summary, confirming it includes SC and IC."

If they haven't run the fin-sim yet, collect:
- **PVC per unit** — cost of goods committed per unit
- **RC per unit** — direct labor (all activities, including pre-purchase activities at the right volume driver) + consumables + general opex per unit
- **SC per unit** — CapEx + Dev/Launch + customer acquisition costs ÷ (investment period months × monthly volume at scale). If SC is not yet designed (R3 not complete), flag it as `[REQUIRES R3]` and proceed with PVC + RC only — but note the FMOS verdict is optimistic until SC is included
- **IC per unit** — WC for customer financing + cost of capital on equity. WC for customer financing = PVC × (cost_of_capital/12) × weighted_avg_months_to_resolution
- **Any mechanism cost** (from R3 scaling design, if applicable)

Confirm the total. Label it: **Cost Floor (£X per unit — [layers included])**.

If the user has only rough numbers, proceed — flag that the verdict is indicative until the fin-sim is run.

**Individual line items (for unit economics table — collect alongside layer totals):**

For each cost component within the four layers, collect:
- **Name** — short label (e.g. "LMU specialist labour", "Platform technology")
- **Layer** — PVC / RC / SC / IC
- **Behaviour** — variable / semi-fixed / fixed (allocated)
- **Cost per unit at each of the three reference volumes** — if fixed or allocated, show the dilution across pilot / ramp / at-scale
- **Driver description** — one sentence explaining what drives this cost and the formula behind it (e.g. "265 min/claim × £20/hr blended rate including employer on-costs")

If the fin-sim has been run, pull the individual line items directly from the AOM output rather than re-collecting. If the AOM groups costs in ways that need splitting for the table, ask the user to confirm the split.

These line items are not used in the FMOS calculation — they exist solely to populate the drillable unit economics table in Step 8.

---

## Step 3: Collect the R2 customer value and willingness to pay

Keep the five pricing figures apart (`Forge/WS1/pricing-standard.md` section 1a; RD-120). The Screen required revenue per customer is a screening figure only. It is not collected here and enters no reading.

Collect, from the R2 record:
- **Customer economic value** — the low and high of the R2 value curve. The Key Monetizable Cost (the cost the customer bears now that the venture removes or takes on) is part of the evidence for it. It is not the price.
- **Willingness to pay** — the low and high, from FIT's credible price or the chosen price under the pricing standard (P1 to P5). Never above value. The cost floor does not set it. Comparable spend is evidence, not a limit.
- **Selected selling price** — the price chosen from the surplus between value and full unit cost, under FIT's customer return and margin of safety targets.

If no research or sourced comparison exists yet, print willingness to pay as that value, mark it "upper limit: no customer return taken off", and prompt:

> "What research or sourced comparison would show the price this customer would pay? Customer return (low value ÷ high price − 1) prints at each design review against FIT's targets: 50% to 100% or more small ticket, 300% to 1,000% or more big ticket (v14 855). A reading below target prints a warning carried forward. It stops nothing."

The checker `fit_margin.py` still names the low willingness to pay "price ceiling" in its model file and output. Enter the low willingness to pay there.

---

## Step 4: Run the FMOS calculation

> ⛔ **THE ARITHMETIC IS RUN BY A SCRIPT, NOT BY YOU (added 10 September 2026, Tom's ruling).**
> Write the inputs into a fit model file and run the checker. Do not add the layers yourself.
>
> ```
> python3 .claude/skills/shared/generators/fit_margin.py --template > <venture>-fit-model-at-C<N>.yaml
> # fill it in, then:
> python3 .claude/skills/shared/generators/fit_margin.py <venture>-fit-model-at-C<N>.yaml
> ```
>
> **Then recalculate the record (VA-193, RD-082/083/086, 11 Nov 2026).** The margin the
> checker gives is pasted into the record. Every result the record prints must then be
> recalculated from the lines printed beside it:
>
> ```
> python3 -I .claude/skills/shared/generators/check_record_sums.py --gate <record>
> ```
>
> It adds each COST LINE, recalculates each SUM, checks each IN COST LINE claim, refuses a
> percentage in the gate verdict block that no SUM gives, refuses text that says a cost is
> in a row without an IN COST LINE claim, and checks each KMC TRACE against an itemised KMC
> cost line. Exit 1 fails the financial limb until the record is repaired. Why: The reference venture run 2
> printed −94.5%, −53.9% and −71.5% where its own figures give −94.4%, −52.8% and −70.8%, and
> said a £20 fee was in a cost it never entered (audit, 11 Nov 2026).
>
> **The output block below is unprintable without the checker's output.** A verdict
> stated without it is not a verdict. If the checker refuses, the gate has no
> result — report the refusal and repair the model file. Never weaken the check.
>
> **Why the file, and not the four figures.** A formula whose inputs the run
> itself defines is judgement wearing arithmetic. The file makes every figure
> state its amount, its unit, its period, its scale state and its source, names
> the operating model and customer model it came from, and says whether a cost
> layer is derived from activities or asserted. The checker then refuses a mixed
> unit, a mixed scale state, a stored figure that contradicts the arithmetic
> beneath it, an asserted rate with no reason, a figure with no source, and a
> missing cost layer.
>
> **What it does not do.** It checks that the inputs are declared, dimensioned,
> sourced and consistent. It cannot check that any figure is true of the world.
> An empty model of the right shape passes every check in it.

The relation the margin of safety reads (run verification standard item 30):

```
FMOS = (Low willingness to pay − High full unit cost) / High full unit cost × 100%
```

The denominator is **cost**, not price. This expresses the margin as a markup over cost — consistent with Simanis (*Built to Hold*, Jan 2025, p. 7). A 50% FMOS means costs can rise 50% before the low willingness to pay stops covering them.

Then print the willingness to pay that FIT's 50% target would need, with 25% and 60% beside it, as information. None of these is a price to charge, a limit on value or a limit on cost.

```
Willingness to pay needed for 50% (FIT target) = Cost Floor × 1.50
Willingness to pay needed for 25% (information) = Cost Floor × 1.25
Willingness to pay needed for 60% (information) = Cost Floor × 1.60
```

Show the working with full layer breakdown:

| | £ per unit | Notes |
|---|---|---|
| **PVC** | £X | Cost of goods per unit |
| **RC** | £X | Labor + operating costs |
| **SC** | £X | CapEx + dev + acquisition ÷ volume — or `[REQUIRES R3]` |
| **IC** | £X | WC (customer financing) + cost of capital |
| **Cost Floor (all layers)** | **£X** | Sum PVC + RC + SC + IC |
| Modelled required price | £X | NPV nil at the target return, cost inputs high (item 30 full unit cost) |
| Willingness to pay, low (R2) | £X | Research, comparison or chosen price under P1 to P5 |
| Customer economic value, low (R2) | £X | R2 value curve. Never cut to fit a price |
| Selected selling price | £X | Chosen from the surplus. Never copied from the Screen figure |
| Net contribution | £X | Low willingness to pay − Cost Floor |
| **FMOS** | **X%** | Net contribution ÷ **Cost Floor** |
| Gap to FIT's 50% | £X | Clears by £X, or short by £X |
| **Customer return** | **X%** | Low value ÷ high price − 1. FIT target 50–100%+ small ticket, 300–1,000%+ big ticket |
| **Required penetration** | **X%** | At the selected price and these costs (below) |
| **Key revenue drivers** | — | List each, with figure and source (FIT v14 6751) |
| **Key cost drivers** | — | List each, with figure and source (FIT v14 6756) |

**Recalculate market size, required penetration and investment economics** whenever the selected price, the costs or the investment need change (pricing standard section 1a). Required revenue comes from the modelled investment, the target return and the net margin after delivery and operating cost, with the capital charge left out. Required penetration = required revenue ÷ (selected price × target population), over the PCO period. Print `REQUIRED PENETRATION · [x]% at selected price £[p] (Screen assumed [y]%)`. If operating cost is at or above the selected price, print that no penetration meets it.

If SC is excluded (R3 not yet run), add a flag row: "⚠ SC layer not included — FMOS is indicative only."

**Paste the checker's own output beneath the table**, including its count of checks that reached a verdict. A green result that verified nothing reads identically to one that verified everything unless the count is shown (VA-105).

---

## Step 5: Run the I and T checks

### I — Intrinsic Performance Capability

Source: Simanis, *Built to Hold* (Jan 2025, p. 8). "A venture's intrinsic performance capability controls value conversion — the amount of customer value generated for every dollar of inputs deployed. It sets a ceiling on a venture's value curve and a floor on its cost curve."

Intrinsic performance capability is established at the **core strategy level** — the pivotal choices that forge the venture's DNA. To have high value conversion potential, core strategies must circumvent **both**:
1. The customer's **key value bottleneck** (KVB) — the factor responsible for the customer's pain with the highest monetizability
2. The venture's **key cost drivers** (KCDs) — the handful of factors behind operations responsible for a disproportionate share of full unit costs, across startup, scaling, and at-scale stages

The Airbnb example from the paper: the sunk-cost home asset circumvented the KVB (time scarcity for hosts) **and** the KCDs (skills verification cost + scaling/acquisition cost) simultaneously with one strategy. That is the I standard.

**Apply two sub-checks:**

**I-Value (customer value):** Does the core strategy directly target and circumvent the KVB? Does it raise the customer value curve structurally — not by adding features, but by removing the root cause of customer suffering?
- PASS: Strategy removes the KVB at the design level
- FLAG: Strategy reduces the KVB but doesn't circumvent it — customers still bear the root cost in part

**I-Cost (cost floor):** Does the core strategy directly target and circumvent the key cost drivers? Does it lower the cost floor structurally — not because the team operates well, but because of how the product is designed?
- PASS: Strategy removes a key cost driver at the design level. Cost floor is a design outcome.
- FLAG: Cost reduction depends on operational efficiency. Cost floor assumes good execution.

**Overall I verdict:**
- **PASS:** Both I-Value and I-Cost pass — the strategy achieves high value conversion (more customer value per dollar of input)
- **PARTIAL:** One passes, one flags — the architecture has an intrinsic customer value or cost floor weakness
- **FAIL:** Both flag — the venture's economics depend on execution quality, not design quality

### T — Theorem-Driven Design

Source: Simanis, *Built to Hold* (Jan 2025, p. 10). "Unlike theories or hypotheses — which usually rest on little more than fuzzy intuition and anecdotes — theorems are statements whose veracity flows from a chain of logic made up of simpler, established truths."

A theorem has the form: *"If A and B are true, then C follows."* It is not a named theory applied to a context. It is a logical chain where each link is an established truth and the conclusion is unavoidable given the premises.

**Apply two sub-checks:**

**T-Chain:** Is the Workaround Strategy formulated as a theorem — a step-by-step chain of established causal logic — or as an analogy, a named theory, or an intuition?
- PASS: The strategy has an explicit logical chain. Each premise is individually defensible. The conclusion follows necessarily.
- FLAG: The strategy references a theory or precedent but the chain from theory to this specific context is not fully specified.
- FAIL: No chain. The strategy is a design choice stated as if its effect were obvious.

**T-Robustness:** Are the premises in the chain themselves reliable? Check whether any link relies on a finding with a known replication problem.

High-risk fields (replication failure common): social psychology, behavioural economics, educational psychology, positive psychology.
Lower-risk fields: economics (RCT-based), clinical medicine, evolutionary biology, cognitive psychology, game theory.

Known fragile results — flag immediately if cited: ego depletion (Baumeister) — large-scale replication failed; power posing (Cuddy) — effect size collapse; social priming (Bargh et al.) — largely failed; growth mindset at scale (Dweck) — weak classroom effects; stereotype threat generalisation — narrow conditions only; money priming (Vohs) — failed replication; IAT → behaviour link — weak predictor.

- PASS: All premises are from robust fields or have strong replication records
- FLAG: One or more premises are from high-risk fields or are known fragile results — mark as critical Phase II fieldwork assumptions
- FAIL: The chain rests primarily on fragile findings — the theorem cannot be relied upon

**Overall T verdict:**
- **PASS:** T-Chain pass + T-Robustness pass
- **FLAG:** T-Chain pass + T-Robustness flag — the logic is sound but the evidence base is uncertain
- **FAIL:** T-Chain fail (no chain) or T-Chain flag + T-Robustness fail

---

## Step 6: Design review record

This step records FIT's design review (v14 6675 to 6968). It is not a verdict and not a gate (v14 10946). The verdict on the design stays with the Head of Verification (item 30).

**Print the four readings** (v14 6739 to 6756), each against FIT's target (v14 855):

| Reading | Figure | FIT target | Status |
|---|---|---|---|
| Customer return | X% | 50–100%+ small ticket · 300–1,000%+ big ticket | on target / `WARNING — carried to the next challenge` |
| Margin of safety | X% | 50% or more | on target / `WARNING — carried to the next challenge` |
| Key revenue drivers | list | — | each with figure and source |
| Key cost drivers | list | — | each with figure and source |

Beside the margin, print as information only: the gap to 25% and to 60% (Simanis). Print the I and T check results from Step 5 as findings.

**Record the review's choice** (v14 10950 to 10953). This is a decision, not a pass or fail. A low reading does not force iterate.

### Proceed

> **Design review [1/2/3]: proceed.** Risks understood and carried. Margin of safety X% against FIT's 50%. Customer return X% against FIT's target. [Any warning, carried to the next challenge, with the requirement that must close it.]
>
> **Next:** [the next FIT requirement, or Simulate after Design Review 3].

### Proceed with conditions

> **Design review [1/2/3]: proceed with conditions.** Margin of safety X%. A cost overrun of more than X% removes the profit. The average overrun on complex projects is 62% (Flyvbjerg & Gardner, 2023).
>
> **Conditions, each with the point by which it is resolved:**
>
> - [Specific cost lever: e.g. "The working capital cost per unit must fall from £X to £Y — achievable if average resolution time falls from X months to Y months at scale"]
> - [Or: "The Key Monetizable Cost needs to be re-validated — the current low willingness to pay of £X gives X% margin of safety"]

### Iterate — options when the gap is driven by cost

Use this only when the review chooses iterate. It names what to reopen. It is not a fail.

> **Design review [1/2/3]: iterate.** Margin of safety X%. At the current cost floor of £X per unit, FIT's 50% needs a willingness to pay of £[Cost Floor × 1.50]. The low willingness to pay is £Z.
>
> **Diagnosis:** the cost floor is the binding input.
>
> **Options:**
> 1. Is there a scaling mechanism that materially reduces the cost floor at volume? If so, re-run the calculation at the adjusted cost.
> 2. Is the working capital part of the cost floor dominant? A form that reduces the capital commitment per unit may be the fix.
> 3. Does a different Workaround Strategy exist — one that bypasses the cost bottleneck more completely? (Reopen R1.)

### Iterate — options when the gap is driven by willingness to pay or value

> **Design review [1/2/3]: iterate.** Margin of safety X%. The cost floor (£X) is reasonable, but the low willingness to pay (£Y) is below what FIT's 50% needs (£[Cost Floor × 1.50]).
>
> **Diagnosis:** the monetised cost may not be large enough to fund the workaround. Either the KMC is underestimated, or the wrong cost is being monetised.
>
> **Options:**
> 1. Is the KMC fully captured? Are there hidden costs (time, stress, downstream consequences) the customer bears that are not yet counted?
> 2. Is there a larger cost further up or down the customer's value chain that the venture can address instead?
> 3. Is the customer segment right? A different segment may have the same problem but a larger KMC. (Reopen R2.)

### Finding — T check (no theorem)

> **Finding: the architecture lacks a named mechanism of action.** The Workaround Strategy is a design choice without a grounded theory, so the cost floor assumption has no stated reason behind it. Printed for the review. Run `/theory-of-change-custom` on R1 to ground it. This finding does not stop the design.

---

## Step 5b: F3 barrier quantification (C8, C9, C10 only)

F3 challenges (R8–R10; FIT R7 to R9) print an additional quantified barrier score beyond F/I/T. Each challenge has its own scoring framework. Run the relevant one after F/I/T when reading a completed F3 challenge.

*FIT alignment (Tom, 24 November 2026: "Yes, fix them all"): FIT has no barrier score. The three scores below, their reference line of 5, their labels and any NCR trigger are printed diagnostics. They decide nothing. A low score prints `WARNING — carried to the next challenge` and goes in the risk register. It does not send the design back and is not a non-conformance. Only a design review's choice to iterate changes the design.*

---

### C8 — SCIS (Switching Cost Intensity Score)

Tests whether the switching cost clears an architecturally meaningful threshold. Source: Klemperer (1987, 1995) — SC Ratio as price umbrella test. Farrell & Klemperer (2007): switching costs of the order of one period's expenditure are economically significant. Above 1.0 = meaningful. Above 2.0 = very strong.

**SC Ratio = switching cost / annual spend with vendor**

**Three-dimension composite — max 7, printed reference line 5 (no FIT source):**

| Dimension | 0 | 1 | 2 | 3 |
|-----------|---|---|---|---|
| **Magnitude** (SC Ratio) | <0.25 | 0.25–1.0 | 1.0–2.0 | >2.0 |
| **Portability** — can accumulated assets transfer to a competitor? | Fully portable | Partially portable | Non-portable | — |
| **Trajectory** — does switching cost grow materially in first 24 months? | Static | Moderate growth | Compounds (D&C asset mass efficiencies) | — |

**Printed labels (diagnostic, no FIT source):**
- 6–7: Architecturally durable — competitor must offer multi-year value surplus to poach
- 4–5: Strong — significant price/quality advantage required to switch
- ≤3: Weak — overcome by modest competitor improvement

**Note:** Annual spend inputs are typically assumed at architecture stage. Flag all assumed inputs with † and note they require validation in operator conversations.

---

### C9 — FIS (Flywheel Intensity Score)

Tests whether the compounding accuracy advantage is durable and capital-independent. The flywheel is the mechanism by which the resource moat widens automatically: more claims → better calibration → better pricing → more volume → more claims (Arrow 1962 learning-by-doing).

**Three-dimension composite — max 7, printed reference line 5 (no FIT source):**

| Dimension | 0 | 1 | 2 | 3 |
|-----------|---|---|---|---|
| **Compound rate** — how steeply does accuracy improve with volume? | Static — no compounding | Slow — marginal gains, flattens early | Moderate — meaningful improvement to ~10k claims | Strong — steep learning curve, multi-variable model improving continuously |
| **Replication lag** — how long for a competitor to reach flywheel maturity? | <12 months | 12–36 months | >36 months / structurally impossible | — |
| **Capital independence** — can the flywheel be replicated through investment? | Capital-replicable — can be bought, synthesised, or fast-tracked | Partially — can be accelerated but not fully replicated | Capital-independent — requires verified real-world outcomes that cannot be synthesised | — |

**Printed labels (diagnostic, no FIT source):**
- 6–7: Architecturally durable flywheel — widens automatically, cannot be skipped with capital
- 4–5: Strong — meaningful lead but replication window exists
- ≤3: Weak — flywheel can be caught or bypassed

**Key test for capital independence:** would secondary market participants (insurers, buyout operators) price against synthetic or transferred data? If no, capital independence = 2. If uncertain, = 1.

---

### C10 — HRS (Hold-Up Risk Score)

Tests whether key suppliers can hold the architecture to ransom. Higher score = lower hold-up risk = better architecture. Run per supplier — score each independently, then identify the binding constraint.

**Three-dimension composite — max 7, printed reference line 5 (no FIT source):**

| Dimension | 0 | 1 | 2 | 3 |
|-----------|---|---|---|---|
| **Asset ownership** — who holds the critical assets? | Supplier owns critical IP, data, or methodology | Shared — some assets with supplier, some with venture | Venture owns all critical assets — methodology, standards, data | — |
| **Alternative availability** — how many qualified replacements exist? | Single-source — no alternatives | Limited (1–2 alternatives, significant setup) | Multiple alternatives (3+, standardised onboarding) | Commodity — available from competitive market, minimal setup |
| **Replacement time** — time to restore full capacity if primary supplier withdraws | >12 months | 3–12 months | <3 months | — |

**Printed labels (diagnostic, no FIT source):**
- 6–7: Low hold-up risk — supplier is structurally replaceable
- 4–5: Moderate risk — replacement feasible but disruptive; monitoring required
- ≤3: High hold-up risk — supplier has genuine leverage; print a warning and a risk-register row for the design review

**Printed flag (old "NCR trigger", diagnostic only):** a supplier scoring ≤3 prints `WARNING — leverage strategy (SR3) has not resolved this supplier's hold-up risk — carried to the next review` and goes in the risk register. A supplier scoring 4–5 where the architecture describes a fix but has not specified the design commitment (timing, minimum count, structural terms) prints as an open item in the risk register. Neither is a non-conformance or a stop.

---

## Step 7: Output a summary card

After the review record, produce a one-page summary as an HTML file.

Save to: `04-Projects/{venture-slug}/fit-verifier-{date}.html`

Use the standard design system (DM Sans + Lora, #f5f4f1 background, #0f2744 navy panel). The card contains:

- **Venture** and **unit** at the top
- **FMOS calculation table** (Step 4 output)
- **The four review readings** — customer return, margin of safety, key revenue drivers, key cost drivers — each against FIT's target, with any `WARNING — carried to the next challenge`
- **I check** and **T check** — printed as findings, one line each
- **Review choice** in a navy panel — proceed / proceed with conditions / iterate (FIT v14 10950 to 10953)
- **Next step** — one sentence
- **Date** and a footer: "FIT Design Review [1/2/3] — not a gate (FIT v14 10946)"

Open in browser after saving.

---

## Step 8: Output a unit economics table

After the review card, produce a companion unit economics HTML file. This is a standard output at every gate — it shows the cost structure at the current challenge state, updates with each gate, and provides a drillable view of what drives every line item.

Save to: `04-Projects/{venture-slug}/{venture-slug}-unit-economics-{challenge}-{date}.html`

**Table structure:**

| Section | Contents |
|---|---|
| Header | Navy panel — venture name, challenge gate, date, exchange model note if applicable |
| Controls | "Show all drivers" toggle button (top right of table label row) |
| **PVC** | Individual variable cost items · cost per unit is volume-invariant |
| Total VC per unit | Subtotal row |
| **Whole costs / unit** | Unit sales per month (dim row) · "Cost categories" sub-label · individual RC/SC/IC items allocated per unit across three volumes |
| Subtotal | Total allocated whole costs / unit |
| **Cost, value and price** | Total cost per unit · modelled required price · willingness to pay and customer value (from R2) · selected price · required penetration · dim note on excluded items (challenges not yet designed) |
| **Surplus / (deficit)** | Difference per unit with tags · Total difference per month (highlighted row) |
| Summary table | FMOS at low willingness to pay per scenario · breakeven volumes |
| Footer note | What's excluded at this gate and why · source file reference |

**Drillable rows:**
- Every individual cost line item is clickable
- Clicking expands a driver row beneath it showing the formula/description collected in Step 2
- "Show all drivers" button expands/collapses all simultaneously; individual rows also toggle independently
- Driver rows styled with accent-blue left border and accent-light background

**Three columns:** pilot (launch cohort volume) / ramp (intermediate) / at-scale (design scale) — from Step 1 context.

**Currency:** whole numbers throughout. Percentages to whole numbers.

**Excluded items:** any cost not yet designed at this challenge gate (e.g. NTP fee at C3, defendant fee before C6) must appear in the dim footer note — not in the cost rows. Do not include `[REQUIRES C[N]+]` items in the table figures.

**Format authority:** the field list and gate structure stated in this skill. Do not read another venture's unit-economics page to learn the layout. `[evidence: VA-BS1]`

Open in browser after saving.

---

## Notes

- This is a custom skill, protected from Dex updates
- Edit `.claude/skills/ive-fit-verifier-custom/SKILL.md` to modify
- **Runs at:** Design Review 1 (after FIT R3, `/balm-challenge-7-custom`), Design Review 2 (after FIT R6, `/balm-challenge-6-custom`) and Design Review 3 (after FIT R9, `/balm-challenge-10-custom`). May also be run after any single requirement for a printed reading.
- **If fin-sim has been run:** pull 'total costs per unit' directly from `{venture-slug}-fin-sim.html` rather than re-collecting cost components
- **On proceed or proceed with conditions:** next skill is the next FIT requirement, or Simulate after Design Review 3
- **On iterate (a choice, not a fail):** reopen the requirement the Step 6 diagnosis names
- **FMOS formula:** `(Low willingness to pay − High full unit cost) / High full unit cost` — denominator is **cost**, not price. Source: Simanis, *Built to Hold* (Jan 2025, p. 7). A 50% FMOS = costs can overrun 50% before breaking even. Target: FIT's 50% (v14 855). The 25% and 60% bands print as information only. Neither is the test for "verified" or for engineering; item 30's FIT test is. Do NOT use the gross margin formula `(P−C)/P` — that is a different metric and gives a materially lower number.
- **Related skills:** `/ive-fin-sim-custom` (full model), `/theory-of-change-custom` (R1/R2 ToC), `/verify-balm-custom` (completeness audit). Note: `/ive-ctm-custom` and `/ive-aom-custom` are deprecated — CTM/AOM update mode now lives inside each `balm-challenge-N-custom` skill (Sections 5 and 6). Diagram format specs: `.claude/skills/shared/ctm-diagram-spec.md` and `.claude/skills/shared/aom-diagram-spec.md`.
