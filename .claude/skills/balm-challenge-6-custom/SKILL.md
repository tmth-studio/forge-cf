---
name: balm-challenge-6-custom
description: FIT R6 (old IVE R6) — Circumvent the Cash Flow Constraint (Buy Block). Identifies the Critical Value Threshold — the upfront commitment that exceeds what the customer can or will pay as a lump sum, from absolute price, a missing budget line or a timing mismatch. Produces an Amortisation Strategy that restructures how the customer pays so purchase fits their actual cash flow (FIT v14 5358, 5367).
---

<!-- RD-111 FIT block -->
> **FIT Startup is the method (Tom, 24 November 2026: "Fit for everything pls"; RD-111).** Run this skill in FIT Startup's order and on FIT's criteria. Where this file and FIT differ, FIT wins: record the difference in the run and tell the Head of R&D.
> - IVE R6 is FIT R6 (buy). Design Review 2 follows it.
> - The switch, and each IVE rule retired or changed: `04-Projects/TMTH_Venture_Studio/R_and_D/rd-111/rd-111-fit-switch-2026-11-24.md`.
> - Price: `04-Projects/TMTH_Venture_Studio/Forge/WS1/pricing-standard.md`. VA-189 (today's route caps price) and VA-191 (per-group ceiling at the key cost removed) are retired wherever this file names them.
> - Also retired at item 30 (run verification standard, content v1.0; retired from v0.8, 24 November 2026): the per-group price ceiling and the flat 1.25 charge on the cost floor. Each prints only and decides nothing. Item 30 reads FIT's test: margin of safety 50% or more, customer return 50% or more (300% where large sums are at risk upfront), state "robust".
> - A deciding input with no direct data: `04-Projects/TMTH_Venture_Studio/Forge/WS1/estimating-standard.md`.
> - Which site page each step fills: `04-Projects/TMTH_Venture_Studio/Forge/WS1/fit-site-step-map.md`. How the site is worked: `04-Projects/TMTH_Venture_Studio/Operations/fit-site-working-rule-2026-11-24.md`.
> - Write the step's entries in the venture's entries file (`<run folder>/site-entries/`). The keeper enters them on the site and reads them back. This skill does not drive the browser.
> - The verdict stays with the Head of Verification, on the run verification standard as it stands on the day.

<!-- FIT alignment 24 Nov 2026 -->
> **FIT alignment — 24 November 2026.** Authority: Tom, 24 November 2026: "Fit for everything pls" and "Yes, fix them all". Source: FIT Startup R6 (`06-Resources/IVE/FIT_Startup_snapshot_2026-11-04/landing_page_v14.html`, about lines 5350 to 5657). Fault list: `04-Projects/TMTH_Venture_Studio/Operations/plan-90/kr410-root-cause-2026-11-24.md`, sections "R3 to R9 faults against FIT" and "Design reviews, Simulate and faults A, D and E". Where this file and FIT differ, FIT wins. This note governs every place below that it names.
>
> - **FIT's R6 output is one thing:** "An Amortisation Strategy — a specific restructuring of how the customer pays for the product such that the Critical Value Threshold is circumvented and purchase becomes possible within the customer's actual cash flow" (v14 5367). The lifecycle, the threshold and the theory of change are the steps that produce it. There is no second output: the gateway was designed at FIT R3.
> - **FIT's R6 steps:** 1 Detect (research the Product Value Lifecycle), 2 Diagnose (the Critical Value Threshold), 3 Derive (Amortisation Theory of Change, then Amortisation Strategy), 4 Productize (carry forward the Workaround, Efficacy, Alignment, Attraction and Adoption strategies, v14 5533), 5 Evaluate Risk · Design Review 2 (v14 5550). FIT has no price gate and no margin gate at R6. Design Review 2 is "Deliberately NOT a gate: progress is never blocked" (v14 10760).
> - **What prints at R6, each as information:**
>   - margin of safety = (low willingness to pay − high full unit cost) ÷ high full unit cost, against FIT's target of 50% or more
>   - customer return = low value ÷ high price − 1, against FIT's targets: 50% to 100% or more for a small ticket, 300% to 1,000% or more for a big ticket
>   - a reading below target prints `WARNING — carried to the next challenge`. A warning is not a stop. A checking script named below still runs, and its result is printed, not a stop. Item 30 at Simulate stays with the Head of Verification.
> - **The one loop-back (FIT's staff test, as at R1).** FIT: the payment structure is "embedded in the product's value architecture, not managed as a collections or financing operation", and "the operating concept requires no special payment infrastructure" (v14 5526; "not through operational accommodations", 5530). If the Amortisation Strategy needs collection or financing staff work for each customer, R6 goes back to Derive. Nothing else sends R6 back.
> - **Changes in this file:**
>   1. The definition, Purpose and Output follow FIT (v14 5358, 5367). R6 covers absolute price and a missing budget line as well as timing (v14 1098, 5435). "R6 is not a pricing problem" and "timing, not level" are replaced.
>   2. The Critical Value Threshold takes FIT's definition (v14 5460) and FIT's caution: "Do not reduce price before diagnosing the structural source of the block" (v14 5464).
>   3. Instalments, pay-as-you-go, income-contingent payments and input financing are allowed strategy types (v14 5490). The incumbent test prints as a diagnostic only.
>   4. The Gateway Partner output (old sub-requirement 4b and its output block) is removed. A payment-route actor is a note carried to the actor business cases.
>   5. The theory of change asks FIT's question: "What parameter governs whether the Critical Value Threshold can be overcome?" (v14 5500).
>   6. The 25% pass, borderline and fail bands, the fail line and the loop-back on margin (Simulate; Section 8 verdicts) are removed. "Never a clean PASS on unvalidated inputs" is removed. The margin prints against FIT's 50%.
>   7. Customer return prints against FIT's targets as a warning carried forward. It no longer "stays information".
>   8. Productize carries forward R3's Alignment Strategy as well as R1, R2, R4 and R5 (v14 5533).
>   9. FIT's Evaluate Risk step is added (sub-requirement 6, and a risk register in the output). Design Review 2 follows and is not a gate.
>   10. The staff test is added to the quality tests, Productize, the quality check and the close.
>   11. These rules of ours have no FIT source and now print as diagnostics that do not stop or hold a design: the "provisional" caps (VA-90, VA-95, VA-153 branch 3, Step 4 dispositions, Step 7); the mutation gate and justification-mode stop (VA-3, sub-requirement 4); the handoff hold and the hard gate on the design record; the FIT-staleness suspension (VA-74); the actor-surplus fail (VA-127); the blank-table fails (VA-103, VA-157); the VA-202 form search before the next challenge; "It blocks" for an unowned defect (VA-82); the three-loop-back limit and the search ladder (VA-151, VA-177, VA-184); the three-limb close (VA-89, VA-91); the registry close check. Where the text below says "stop", "FAIL", "refused", "blocks" or "hard gate" for one of these, read "print the result and go on".
> - **Kept, and why:** the timing and lumpiness types and the income-event example help find FIT's structural source of the block (v14 5435, 5464). The R3 working-capital interaction stays: it feeds the payment-timing check at Simulate. The incumbent test prints as a diagnostic only.
> - **Not changed:** the sealed checking scripts. They run as before. Their results print.
> - **Ruled, RD-121 (26 November 2026):** (a) all gateway work sits at FIT R3; R6 records only a payment-route actor, and a second gateway is a change to R3 (source: v14 5367, one R6 output; inference for the rest). (b) Instalments are an R6 strategy (source: v14 5490). The old ban reads as: an instalment plan that needs collections or financing staff work for each customer fails the staff test (v14 5526, 5530). Spreading the payment does not cut the total price (v14 5489).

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


# FIT R6 (old IVE R6) — Circumvent the Cash Flow Constraint

**Purpose:** Identify the structural reason why customers who want the product (R4 solved) and can use it (R5 solved) cannot sustain payment for it. Produce an Amortisation Strategy: "a specific restructuring of how the customer pays for the product such that the Critical Value Threshold is circumvented and purchase becomes possible within the customer's actual cash flow" (FIT v14 5367).

**When to run:** After R5 is solved. R5 addresses whether customers can activate the product in their routine. R6 addresses whether they can pay for it sustainably once they are using it. Do not conflate price sensitivity (a value perception problem, addressed at R2/R4) with the buy block. FIT: "Some customers are blocked by absolute price; others by timing mismatch between cost and benefit. Detect which dominates before designing the strategy" (v14 5435).

**Output:** FIT gives one output: an Amortisation Strategy (v14 5367). The Product Value Lifecycle, the Critical Value Threshold and the theory of change are the steps that produce it. The refined business concept (C1–C6) is FIT's "second financial model input" (v14 5526). The gateway was designed earlier, at FIT R3.

**Handoff to (FIT order, RD-112):** Design Review 2 (`/ive-fit-verifier-custom`), then FIT R7, customer defection (`/balm-challenge-8-custom`). The gateway was designed earlier, at FIT R3.

---

## IVE framework — where this skill fits

**Integrated Venture Engine (IVE)** is a structured process for building new Core Business Architectures. Source: the IVE canon — Simanis, E. et al. (2021), Cornell SC Johnson College of Business, and the co-authored papers 2023–2025 (Simanis, Manuel et al. 2023; Simanis et al. 2024; Simanis 2025). Full list at the foot of this skill or in `architect-custom`.

**Three nested levels of commercial architecture:**

| Level | What it is |
|-------|-----------|
| **Core Business Architecture (CBA)** | The logic that sets both the cost curve and value curve for an industry. No single company owns it. |
| **Business Form Factor (BFF)** | The essential shape product and operations take given a CBA. The default way the product is made, sold, delivered, and paid for. |
| **Business Model** | A company's unique strategy for outcompeting others within a shared BFF. |

IVE intervenes at the CBA/BFF level. Business model thinking comes after.

**The full sequence:**

```
PCO — Prime Commercial Opportunity (scope-setter; runs before all requirements)
│
├── F1 — Neutralise the Value Barrier
│   ├── R1: Circumvent At-scale Cost Bottleneck       [P&L — sets the cost floor]
│   ├── R2: Eliminate Customers' Value Bottleneck      [customer value — what the customer gains; not the price]
│   └── R3: Circumvent Scaling Cost Bottleneck         [balance sheet — working capital at scale]
│
├── F2 — Normalise the Customer Routine
│   ├── R4: Circumvent Customer Doubt about Value
│   ├── R5: Eliminate the Biggest Learning Disruption
│   ├── R6: Circumvent the Cash Flow Constraint
│   └── R7: Activate Gateway Partners
│
└── F3 — Lock In the Market Position
    ├── R8: Create a Switching Cost
    ├── R9: Manufacture a Resource Moat
    └── R10: Manufacture Replaceability of the Key Supplier Input
```

**→ This skill: R6 — Circumvent the Cash Flow Constraint** (F2, third requirement; requires solved R5)

**Design principle — architect for at-scale, not for launch.** Every requirement is designed for the venture operating at the scale required to pay back all investment capital at a competitive rate of return. Early-stage operational constraints are sequencing problems, not architecture problems.

---

## R6 definition

> "Circumvent the Critical Value Threshold — the minimum dollar commitment required to purchase the product that exceeds the customer's current capacity or willingness to pay as a lump sum. Even customers who want the product and can use it will not buy it if the upfront cost structure exceeds their threshold. The Amortisation Strategy restructures how value is exchanged without reducing the total value created." (FIT v14 5358)
>
> The Buy Block lives in Phase 3 (Paying) of the Customer Transformation Model.

R6 covers two kinds of block. FIT's summary: "Circumvent the absence of an existing budget line item from which customers would pay for the offering" (v14 1098). FIT's research note: "Some customers are blocked by absolute price; others by timing mismatch between cost and benefit" (v14 5435). A customer who cannot pay £50 this week may be able to pay £50 next week when their salary arrives: that is timing. A customer with no budget line for a large upfront sum is blocked by the size of the commitment. For both, FIT says: "Do not reduce price before diagnosing the structural source of the block" (v14 5464).

**R6 vs R2 distinction:** R2 identifies the Key Monetizable Cost — the value the customer is escaping and, by extension, their aggregate willingness to pay. R6 identifies the payment architecture — the mechanism by which payment is structured and timed. A customer can agree on value (R2) while still facing a Buy Block (R6) if the payment structure does not align with their cash flow reality.

---

## The Buy Block — structural types

| Type | What it is | What it looks like |
|------|-----------|-------------------|
| **Timing mismatch** | The customer's income or cash flow arrives at a different frequency or timing than the payment cycle the venture requires. The customer is not poor — they are illiquid at the payment moment. | A farmer with seasonal income cannot sustain monthly subscription payments during the planting season when cash is depleted. A freelancer paid on 90-day terms cannot pay a monthly SaaS fee in month one or two. |
| **Lumpiness** | The payment required at any single moment is too large relative to the customer's available liquidity, even if they could afford the total cost over time. | A smallholder farmer who can afford £150 for seed over an entire season cannot access £150 in a single payment at the point of purchase. A household that can afford £10 per week cannot access £500 upfront for an appliance, even though they would pay more in total over 12 months. |

**Diagnosis discipline:** identify the primary type before designing the Amortisation Strategy. A strategy designed to solve a timing mismatch (pay after income arrives) will not resolve a lumpiness problem (no single moment when sufficient liquidity exists). The two types require different architectural responses. Lumpiness covers FIT's absolute-price block and the missing budget line (v14 1098, 5435); timing mismatch covers FIT's "timing mismatch between cost and benefit".

---

## Instalments and the incumbent test

FIT lists the strategy types: "installments, pay-as-you-go, income-contingent payments, or input financing" (v14 5490). Instalments are an R6 strategy. What FIT asks is that the payment structure is "embedded in the product's value architecture, not managed as a collections or financing operation" (v14 5526). An instalment plan chased by a collections team fails the staff test. One built into the product's rhythm passes.

The incumbent test is ours (no FIT source) and prints as a diagnostic: could an incumbent adopt this without changing their architecture? A Yes goes in the risk register as a weak point. It does not reject the strategy.

**Worked contrast — agricultural inputs:**
- **Weaker:** a 12-instalment payment plan for seed and fertilizer, collected by staff.
- **Stronger:** payment collected as a fixed percentage of the crop sale — automatically deducted at the point the farmer receives income from their harvest. The payment structure is designed around the income event, not an arbitrary calendar cycle. This requires a new BFF (payment processing at the point of sale for the farmer's output), and incumbents cannot adopt it without fundamentally changing how they integrate into the agricultural value chain.

Both are FIT strategy types. The second is built into the product's rhythm, as in FIT's microfinance example (v14 5530); the first needs a collections operation. Prefer the second.

---

## R6 and working capital — the R3 interaction

When R6 shifts payment to a different point in the cycle, the working capital calculation from R3 changes. Payment timing directly affects how long the venture must carry costs before revenue arrives.

**If R6 delays payment** (customers pay after they receive value): working capital requirements increase. Flag for R3 update — the balance sheet model must reflect the new receivables cycle.

**If R6 prepays or bundles payment** (customers pay before they use): working capital requirements decrease. This may also improve R3's model, reducing the venture's dependence on external capital during scaling.

**Requirement:** whenever R6 changes the payment timing, update R3's working capital model to reflect the new receivables and payables cycle. The two requirements are not independent.

---

## This skill IS a design loop

Running R6 is not a four-section form filled once. It is one turn of the IVE design loop — **Diagnose → Theorize → Productize → Simulate** — and the loop closes when FIT's five steps are done and the staff test holds. The point of the loop is *learning by reasoning*: to reason this design to failure on paper and pivot **here, in simulation — not after launch, in market.**

The four steps map onto this skill's existing structure:
- **Diagnose** — the diagnostic sub-requirements (SR1 Product Value Lifecycle, SR2 Critical Value Threshold — isolating the Buy Block).
- **VA-23 at Diagnose (Head of R&D, 21 Sep 2026, object-after 23 Sep 12:30) — the bottleneck is the at-scale one.** A launch constraint — no cash, the founder's hours, no cold outreach, a pilot's volume, a phase — is not a bottleneck and does not enter Diagnose, Theorize, Productize or Simulate at any of C1–C10. Test every candidate block: can the workaround be described without a phase, a pilot, a joint venture or a bootstrap? If not, it is a launch-instance item; write it in the carried-items row "carried to pilot-instance design after R10" and nowhere else. Tom's correction, 17 Sep 2026; RD-033.
- **Theorize** — the Amortisation Theory of Change (SR3); named mechanism, prescriptive not descriptive.
- **Productize** — the Amortisation Strategy + BFF (C1–C6) + the CTM/AOM update (the design decision and its operational imprint).
- **Simulate** — run the Model Stack (CTM→AOM→ARM→Financial Simulation→required cost per unit→FMOS); print the readings against FIT's targets. It is not a gate.
- **Evaluate Risk** — FIT step 5 (sub-requirement 6): the risk register. Then Design Review 2, which is not a gate (FIT v14 5550, 10760).

### Simulate = run the Model Stack — not "estimate a floor"

Simulate is the IVE Model Stack carried through to a number. It is **not** a guessed cost floor or a top-down `£X ÷ volume`. That shortcut is the "high resolution, low fidelity" failure Simanis (2023, *Financial Simulations*) warns against — detailed numbers disconnected from the commercial logic (the solar-fridge team modelled a cheaper sales channel the product couldn't actually use). The chain:

**CTM → AOM → ARM → Financial Simulation → required cost per unit → FMOS.**
- **CTM** (demand side): the 4-D product components each customer state change requires.
- **AOM** (supply side): who does what, where, at what volume, to deliver them (Ops Map of product/information/money flows; LMU first).
- **ARM** (At-Scale Resourcing Model): the cost structure built **from first principles via resource drivers** — the step that makes this a simulation, not a spreadsheet. Three driver types combine to size every resource: **customer transaction drivers** (reachable market, penetration, share, product life, churn — tie cost to unit sales), **work drivers** (the activities each resource supports), **activity drivers** (time/quantity per granular activity). Output: the four cost layers **PVC · RC · SC · IC**, LMU-first.
- **Financial Simulation**: project the ARM across the volume ramp + the scaling/investment period, **discount for cost of capital**, reduce to the **required cost (and price) per unit**.

**Fidelity guardrail (hard):** every cost must trace to a resource the architecture requires → to a work/activity driver → to a customer-transaction driver tied to unit sales. A cost that can't be traced that way is low-fidelity and does not go in the model. Conversely, every money-flow *outflow* on the Ops Map (e.g. a guarantee payout, a refund, a fee) MUST appear — leaving one out is the most common fidelity failure. `[evidence: VA-FID1]`

**Simulate — print the readings (mandatory; do not skip on illustrative data).** Run Simulate even with placeholder figures, and print what it shows. It is not a gate (FIT alignment note, 24 November 2026). A reading below FIT's target prints `WARNING — carried to the next challenge`. The Section 8 block prints it; the rules below govern what it shows.

1. **Use the correct FMOS formula — cost denominator.**
   `FMOS = (WTP_low − Cost_high) / Cost_high` (Simanis, *Built to Hold*, p.7).
   Do **not** use `(Price − Cost) / Price` (gross-margin / price denominator) — it is a different, incompatible metric and understates the figure. WTP_low = the low end of the price the customer would pay, from research or a sourced comparison, and never above value. Value is the part of the R2 Key Monetizable Cost the venture removes for each customer group, read from what that group carries today (VA-191). Where no research or comparison exists, willingness to pay is entered as that value, marked "upper limit: no customer return taken off". The Key Monetizable Cost sets value. It is not the price. Cost_high = the AOM high-point unit cost. **Print the margin of safety against FIT's target of 50% or more.** Print customer return = low value ÷ high price − 1 against FIT's targets (50% to 100% or more small ticket; 300% to 1,000% or more big ticket). Either reading below target prints `WARNING — carried to the next challenge`. The 25% per-requirement bands and the 60% Phase II bar are not used at R6. All-worst margins print beside it and do not decide (VA-179). Item 30's test, at Simulate after R9, decides the move to engineering and stays with the Head of Verification.
2. **Name the load-bearing assumptions.** Which 2–3 inputs does the FMOS most depend on? `[evidence: CS-7]`
3. **Run the stress test.** "What is FMOS if the three biggest cost/value assumptions all resolve badly at once?" (Flyvbjerg: complex projects average a 62% cost overrun — a passing design survives it.)
4. **State the flip value explicitly.** Write the value at which the reading falls below FIT's 50% target: *"Falls below 50% if [assumption] crosses [value]."* Carry it to the risk register (sub-requirement 6).
5. **Placeholder figures print as such.** If figures are placeholders (red), print the reading with "placeholder figures — [the data that would settle it]". The reading is still information, not a verdict.

### Loop-back and the pivot discipline

- **The one loop-back is FIT's staff test.** If the Amortisation Strategy needs collection or financing staff work for each customer (FIT v14 5526, 5530), return to Derive (sub-requirement 3). A margin or customer-return reading below target does not loop the design back: it prints `WARNING — carried to the next challenge`, with the lever that is off (cost floor too high, or customer value too low).
- **Our own search rules, printed only (no FIT source).** The loop counter, the search ladder, the end rules and the four loop-gate branches below are diagnostics. No margin reading at R6 triggers them, since none fails. Where a runner chooses to pivot, they record it. They never stop, hold or cap a design, and FIT sets no loop-back limit.
- **A pivot changes the theorem or the strategy, not the tactics.** If the core mechanism is unchanged, it is optimisation, not a pivot. The runner may choose a pivot; nothing at R6 forces one.
  - *Pivot when:* FMOS is negative/below-gate and cannot be fixed within the current design; a key assumption is disconfirmed and the theorem no longer holds.
  - *Do not pivot when:* results are ambiguous, or the strategy wasn't actually tested (flawed execution of the reasoning).
- **Loop counter and the third loop (VA-151, RD-036) (Head of R&D, 21 Sep 2026, object-after 23 Sep 12:30).** Print `loop_backs: n` in the gate verdict block. At the third loop-back the run states whether the next turn is a **pivot** (the theorem or the strategy changes) or a **different form** (same theorem, at least one allocation changes; `shared/form-space.md`, VA-185), and names the FIT line that decides it. A third loop that names neither has not climbed: name one, then continue up the search ladder below (VA-177).
- **Search ladder: a run that fails does not stop at the first strategy, and a gate is never lowered (VA-177, RD-055) (Head of R&D, 23 Sep 2026, object-after 25 Sep 17:00; the principal's ruling of 23 Sep 2026: "method should keep going until a way forward is found").** Where loop-backs on one candidate do not converge, the designer may climb one rung and records why. No count triggers the climb (RD-121). Each rung widens the design move, never the test.
  1. *Tactics.* The current strategy, re-run with the FIT diagnosis as the brief (the loop-back above).
  2. *Pivot.* A new theorem or strategy for this requirement. Run `/ive-architecture-generator-custom` on the bottleneck for cross-domain candidates.
  3. *A different form.* The same theorem with at least one allocation changed (`shared/form-space.md`, VA-185). A change only to price, threshold, timing or percentage is a mutation, which is a rung 1 tactic and not a candidate here.
  4. *A different customer.* Return to C2 and take the next customer it ranked and did not select. For a named-business entry, take a different line of the named business and return to C1 SR1.
  5. *A wider opportunity.* Return to the PCO, widen the use case one level, and run the new shortlist from C1.
  - **Order.** Rungs 2 and 3 run in the order the FIT line decides (VA-151). A theorem the result disproves goes to the pivot first. A sound theorem in the wrong form goes to a different form first. Both rungs finish before rung 4.
  - **Written list.** Before a rung starts, write its candidate list. Rung 1 has one candidate. Rung 2 takes every candidate the generator returns. Rung 3 takes every different form named in the CONSIDERED / NOT CHOSEN block and any new one. Rungs 4 and 5 take every customer, line or use case that passes the PCO screen. No count limits the loop-backs (RD-121). A rung is finished when every candidate on its list is tried. A candidate already tried is not tried again. When every list is finished, the search does not end: see the end below (VA-184).
  - **The test stays where it is.** FIT's 50% margin target, the stress test and the evidence rule are the same at every rung. Climbing changes the design, never the test. Since 24 November 2026 the ladder is ours (no FIT source): it prints a search record and stops nothing.
  - **Where the ladder is climbed.** A FAIL whose lever a later requirement owns routes forward first (VA-153 branches 1 and 2). The ladder is climbed at the requirement that owns the lever. An all-worst reading below FIT's target prints a warning and does not climb the ladder (VA-179, amended 6 Nov 2026; FIT alignment 24 Nov 2026). A no pass from the Head of Verification sends the run back, by the rule in `/ive-conductor-custom` (VA-184).
  - **Rulings.** A rung that a dated principal ruling closes (for example, a ruled customer of record closes rung 4) is written "closed by ruling [date]" and skipped. With no person present, climb; never stall (VA-153 branch 4).
  - **The end (VA-184, RD-070; the principal's ruling of 7 Nov 2026: "the agent keeps working until it finds something that is verified across all challemges - not helpful to have failures").** The run ends on one of two things: the Head of Verification's word "verified" on a design with all ten requirements complete, or a dated stop from the person you are working with. A failed form, an empty list, "provisional" and the end of a session do not end it. No gate, band or pass mark moves, and every failure stays in the record. **Desk end (VA-199, RD-095; Tom, 11 November 2026: "Yes, adopt it").** On desk figures the best word is "provisional · desk figures". A finished record, all ten requirements complete and every ★ item passing, reads that word, and the desk run ends there: it prints the deciding inputs to measure and searches no further forms on a margin. "Provisional · measured" routes as a margin.
    - *No count of loop-backs (fault E; Tom, 24 November 2026: "Yes, fix them all").* FIT has no limit on iterating (v14 10953, 10760). The count of three below is printed as information. A candidate is not dropped because it reached three loop-backs. It is dropped only when the run writes that no further change to the theory, the strategy or the form is left to try, with the reason. Fault list: `04-Projects/TMTH_Venture_Studio/Operations/plan-90/kr410-root-cause-2026-11-24.md`.
    - *Tried.* A candidate is tried once the designer has iterated on it and recorded why it was set aside, it was struck at an opportunity screen on its own terms, or it read a no pass on a finished record (RD-121). A read of an unfinished record stands as dated record, and that candidate is not yet tried.
    - *An empty list.* Which design has not been tried, and what would it need? Run `/ive-architecture-generator-custom` on the binding constraint from the ledger's shortfalls, one level wider. A new candidate differs from every ledger entry in its theorem (what is sold, or which cost line it removes), in its allocation map (who owns, bears risk, receives the upside, pays the running cost or holds control; `shared/form-space.md`, VA-185), or in its customer or use case. A change in a number alone is a mutation and not a candidate. A corrected range or new evidence may re-read a tried form, as a new dated reading with the reason; the first reading stays.
    - *Nothing new appears.* Write that, tell the person in one line and wait for new input. Do not invent candidates. This is not an end and not a failure.
    - *Early screen.* A desk sum or a printed all-worst reading may order the list and may place a candidate below another. It adds no mark and gives no verdict, and the candidate below stays untried.
    - *A failed form.* It goes in the ledger with its reading, and the run moves on. It is not a report to the person. If asked how it is going, tell the truth, including that nothing has passed.
    - *`SEARCH STATE` block.* Print it at each change of stream and at a stop. It is not an end, and each candidate's verdict stays as read. It holds five things:
      - the best design found: the candidate closest to the gate at the same stress conditions, with its FIT band and margin
      - the binding constraint with its arithmetic: "the gate needs X, the best design reaches Y, short by X minus Y"; name which constraint binds and by how much, and write "too small", never "impossible"
      - what would have to be true for it to pass: the value of each binding input at which the gate passes, with its evidence class
      - the ladder log: rung, candidate, FIT result and loop-backs used, one line each
      - each rung closed by ruling, and what opening it would allow.
    - *After R10, between sessions and across streams.* `/ive-conductor-custom` holds the rules.
- **Four loop-gate branches (VA-153, RD-037) (Head of R&D, 21 Sep 2026, object-after 23 Sep 12:30).**
  1. *Later owner, adjacent:* a FAIL whose lever the next requirement owns routes forward with the FAIL inherited and the owner named in the verdict block.
  2. *Later owner, non-adjacent:* routes in sequence, the FAIL inherited through every requirement between, with a VA-85 lock on the owner; no requirement between may claim the repair.
  3. *Repair on a re-derived upstream figure:* the repair is claimed, the re-derived figure is named as the critical assumption, the label PROVISIONAL prints (it caps nothing), and the upstream requirement's row is annotated, not overwritten.
  4. *Warning band with no person present (autonomous mode):* accept with conditions and record the decision, or revise once and record the loop-back. Never stall; never choose silently. The choice and its reason go in the verdict block. This branch covers a warning band at the gate reading only. An all-worst reading below FIT's target needs no branch: it prints and does not decide (VA-179, amended 6 Nov 2026).
- **All-worst reading, printed at each challenge (VA-179) (ruled 6 Nov 2026 by the TMTH Chief of Staff under Tom's "U decide"; amended the same day by the same authority after Tom's "Yes, FIT replaces it"; Head of R&D, RD-061).** From the first challenge with a cost and a value figure, print both margins at the all-worst case, volume included, using item 25's table (`Forge/WS1/run-verification-standard.md`: every input at its worst end in one table). Volume is the lowest the design must pass through on its ramp, not the scale it aims at; state it. Where more volume reads lower in this form, the high end is the harmful end: find the end by search for each reading, do not carry it from another form or basis, and read the range script's harmful-ends line (VA-183). Where the model at this challenge does not vary with volume, print the reading at the file's volume, say so and name volume as not yet read; the first challenge whose model varies with volume reads it. If no price is set, willingness to pay stands in; say so. The Screen required revenue per customer never stands in (RD-120). Whole cost is the lines built so far plus known head-office and capital lines; name the missing lines. A reading below FIT's 50% target does not stop the run, is not a FAIL and needs no `closes:` arithmetic. It prints `WARNING — carried to the next challenge`. Nothing in this section decides whether design continues (FIT v14 10760). Item 30's test decides the move to engineering. Margin points do not add, and a band moves only with a source or measurement for the new end (VA-169).
  - **Scope.** All modes, mode 3 included: RD-024's "reported, not gating" holds for this reading. The VA-171 rule still sets the pessimistic values, and the old gate bands are labels only, which decide nothing (RD-121).
  - **Search.** The search continues while rungs remain: record each form's all-worst margins. 60 per cent at all-worst is a search aim only and decides no pass. Write the input table before forms are scored and hold it across forms; a form moves an input only through a named mechanism and may not narrow a band to win. When no candidate is left on any list, write a new list (VA-184), and record in the search state that the surplus between customer value and full unit cost is too small, and which constraint binds.
  - **Limits.** This reading uses the run's own figure. Whether a re-estimated figure reads instead sits with the Head of Verification under items 16 and 28. No past verdict changes. A run under way reads this at its next challenge; what it has already recorded stands.
- **Range reading, information only (VA-180, RD-062) (Head of R&D; countersigned by the Head of Verification 6 Nov 2026; object-after 8 Nov 2026 11:13; Tom may strike it).** Print `.claude/skills/ive-fin-sim-custom/scripts/range_reading.py` on the model the run holds: chance of nil margin, chance of 50 per cent (FIT's margin-of-safety target; RD-121), and the difference volume makes. Nil reads "investors earn the cost of capital" only where all four cost layers are populated; otherwise it reads "nil on the lines built so far; indicative only". State one meaning for band ends for the run, a limit or one chance in ten, and name any exceptions. If the script cannot read what the run holds, the field reads n/a with the reason. This reading is not a test. It moves no item, does not stand in for a VA-171 pessimistic value, and the item 28 scorer does not see it.
- **Customer return, reading only (VA-181, RD-065) (Head of R&D; countersigned by the Head of Verification 6 Nov 2026; object-after 8 Nov 2026 11:13; Tom may strike it).** From C2, print low value ÷ offered price − 1 at worst, with whether cash is paid upfront or from proceeds. Offered price is the high end of the price band, or the set price where price is fixed. So price sits at its low end in the margin and its high end in the return. Print `independence: NOT shown · shared input: price` (VA-160). If price is set at value × an assumed share, say the return only restates that share (VA-97). The run record prints two bars beside the reading: 50 per cent low ticket, 300 to 1,000 per cent high ticket (Built on Sand, ch. 2); value ÷ price 3 or more (OCV standard, Gate 2). The bars stay out of business cases and anything leaving the studio. **FIT alignment, 24 November 2026:** FIT puts customer return first of its two targets (v14 855). It prints at R6 against FIT's targets (50% to 100% or more small ticket; 300% to 1,000% or more big ticket). A reading below target prints `WARNING — carried to the next challenge`. It does not stop the design. What item 30 reads stays with the Head of Verification.
- **Close criterion.** Mark R6 complete when FIT's five steps are done (lifecycle, threshold, theory of change and strategy, productize, evaluate risk) and the staff test holds. The margin and customer-return readings print with the close, with any warning carried forward. Placeholder figures are named as such. Design Review 2 follows and is not a gate.

---

## How this skill runs

Open by showing the user this checklist:

```
R6 sub-requirements — we will step through each in order:

[ ] 1. Product Value Lifecycle + Lifecycle Diagram   (FIT 1 Detect)
[ ] 2. Critical Value Threshold                      (FIT 2 Diagnose)
[ ] 3. Amortisation Theory of Change                 (FIT 3 Derive)
[ ] 4. Amortisation Strategy                         (FIT 3 Derive)
[ ] 5. Business Form Factor (C1–C6)                  (FIT 4 Productize)
[ ] 6. Evaluate Risk                                 (FIT 5 Evaluate Risk · Design Review 2)
```

Then work through each sub-requirement one at a time. Show the name and definition, ask the user to answer it, confirm the answer, mark it complete, then move to the next. Do not proceed until the current sub-requirement is confirmed.

---

## Sub-requirement 1: Product Value Lifecycle

**FIT (v14 5435):** "Map value delivery timing, not just total value. The gap between when the customer must pay and when value is received is the structural source of the buy block. Some customers are blocked by absolute price; others by timing mismatch between cost and benefit. Detect which dominates before designing the strategy."

**Definition:** *A description of when and how the product creates value for the customer across the full consumption period — specifically whether value delivery is continuous, progressive, or punctuated.*

**Note:** map the full lifecycle for each customer party — typically both sides of the exchange (e.g. claimant and defendant, buyer and seller). For each party, identify: the stages of use, which stages are active vs passive, when perceived value rises, and where payment falls relative to value delivery. The Buy Block diagnosis in SR2 depends on this lifecycle — without a clear map of when value lands, you cannot identify whether the constraint is timing, lumpiness, or reference point.

**Diagnostic questions:**
- What does the customer do at each stage? Which steps require active effort from them and which are passive?
- When does value first arrive for the customer — and when does it fully materialise?
- Is the value delivery event a point in time (punctuated), a gradual accumulation (progressive), or ongoing (continuous)?
- Is there a gap between when the customer must commit (payment, effort, sign-up) and when value arrives? How long is it?
- For each party: what does "receiving value" look like? Is it financial, relational, operational, psychological?

**State as:** a stage-by-stage description for each customer party, identifying the type of each stage (active, passive, decision point, value delivery, persistent resolution) and the moment at which perceived value materially changes.

---

### SR1 mandatory output: Inline Lifecycle Diagram

After confirming the value lifecycle prose for all parties, **always produce an inline lifecycle diagram** embedded directly in the SR1 answer cell of the design memo. Do not link to a separate file. The diagram is the SR1 answer — it is not supplementary.

**Diagram structure (HTML + inline SVG):**

The diagram must contain two visual components per customer party:

**1. Stage grid** — a horizontal row of stage tiles, one per stage, rendered as a CSS grid. Each tile contains:
- Stage number/label (e.g. "Step 1", "D0")
- Stage title (bold, 14px)
- Stage description (12px, 2–3 lines)
- Timing note (e.g. "~20–30 min", "Point event", "Passive")
- A stage-type tag, colour-coded as follows:

| Stage type | Background | Border-top | Tag colour |
|------------|-----------|------------|------------|
| Active | `var(--accent-light)` | `var(--accent)` | Blue tag |
| Passive | `#f5f4f1` | `#b0b8c4` | Grey tag |
| Decision point | `var(--warning-bg)` | `var(--warning-border)` | Yellow tag |
| Value delivered | `var(--green-bg)` | `var(--green-text)` | Green tag |
| Retained | `var(--green-bg)` | `var(--green-text)` | Green tag |
| Forced engagement | `var(--accent-light)` | `var(--accent)` | Blue tag |

**2. Value curve** — a `<svg viewBox="0 0 900 80">` below the stage grid for each party showing:
- A horizontal zero line (perceived value baseline)
- A polyline tracing how perceived value changes across stages — low/zero during passive waiting, rising toward value delivery, sustained post-resolution
- Dashed red/amber segments where the customer bears deferred cost or unquantified exposure (pre-engagement, ignoring phase)
- A vertical dashed green line marking the Critical Value Threshold (SR2 answer, added here as annotation)
- Stage labels on the zero line, aligned to the polyline

**3. Threshold and buy block cards** — two `threshold-card` components below each party's diagram:
- Left card: "Critical value threshold" — when and why the threshold is crossed
- Right card: "Buy block type" — whether the constraint is timing, lumpiness, or reference point (not cash flow, contingent payoff, certainty premium, etc.)

**CSS variables to use** (standard design system):
```css
--accent: #1f4fa8; --accent-light: #e8eef8; --green-bg: #e6f4ec;
--green-text: #166534; --green-border: #a7d4b8; --warning-bg: #fff8e6;
--warning-border: #d4820a; --border: #dde1e7; --text: #0f1923;
--text-secondary: #4a5568; --text-muted: #718096; --panel-bg: #0f2744;
```

**Grid column proportions:** set `grid-template-columns` to reflect relative stage duration — passive waiting stages should be proportionally wider than point events. Use fractions (e.g. `1fr 2.5fr 1fr 1.5fr 1.5fr`).

**Where the diagram goes:** inline in the design memo, inside the `<td class="req-answer">` cell for SR1. The cell contains the diagram HTML followed by (or preceded by) a short prose summary of the lifecycle structure.

---

## Sub-requirement 2: Critical Value Threshold

**Definition (FIT v14 5460):** *"The Critical Value Threshold is the specific price point or payment structure at which purchase becomes infeasible or irrational for the target customer, given their cash flow pattern and risk tolerance. It is not simply 'price' — it is the structure of the exchange that creates the block."*

**FIT's caution (v14 5464):** "The buy block is often misdiagnosed as a simple affordability problem. The customer may be able to pay the total price — just not at the time and in the format currently required. Do not reduce price before diagnosing the structural source of the block."

**Our earlier reading, kept as a help:** the threshold is also the point in the value lifecycle at which the customer's forward-looking calculation tips positive.

**Note:** the tipping point is not necessarily the moment value is fully delivered — it is the moment the customer's forward-looking calculation tips positive. For contingent or punctuated value delivery, the threshold is often crossed before any value is received, at a moment of sufficient conviction that the payoff will materialise. State this precisely: the specific trigger event, the comparison the customer is making, and why the comparison tips in the product's favour at that moment.

**Apply to all parties.** In multi-party products, each party faces a structurally different threshold — the comparison they are making, and the trigger event that tips it, will differ. Identify each party's threshold separately: state the trigger event, what comparison they are making at that moment, and why it tips positive for them. Do not assume the threshold is the same event for both sides.

**Diagnostic questions:**
- At what point does the customer's expected net payoff from proceeding first exceed the expected net payoff from the best alternative?
- What information or event triggers that calculation — and is it available at the right moment in the lifecycle?
- Is the comparison the customer makes at the threshold moment concrete and quantified, or vague and estimated?
- For contingent payoffs: what makes the future value credible enough to act on now?

**State as:** trigger event, the comparison being made, and why the comparison tips positive at that moment — for each party.

---

## Sub-requirement 3: Amortisation Theory of Change

**Definition:** *The class of problem the cash flow constraint represents and the theory/ies most effective in explaining how to solve it.* FIT: "The mechanism by which restructuring the payment timeline — aligning it with the customer's value receipt pattern — converts a non-buyer into a buyer without reducing total price" (v14 5489).

**FIT's question (v14 5500):** "What parameter governs whether the Critical Value Threshold can be overcome? What does the science or research literature say about how to solve for that parameter? Look for analogous cases."

Run `/theory-of-change-custom` (invoke as "R6 Amortisation"). It will produce the Amortisation Theory of Change in CMO format (Pawson & Tilley, 1997).

**Format (five fields):**
- **Parameter:** the parameter that governs whether the Critical Value Threshold can be overcome (FIT v14 5500)
- **Class of problem:** the structural mechanism producing the Buy Block (timing mismatch, lumpiness, reference point anchoring, contingent payoff uncertainty, certainty premium resistance, etc.)
- **Theory:** cite the peer-reviewed theory that predicts how addressing this mechanism changes payment behaviour
- **Current state:** how the Buy Block currently manifests — specific and observable
- **Desired state:** the state after the Buy Block is circumvented — stated as a completed state

**Discipline:** theory section contains only established, citable findings. The design claim belongs in Sub-requirement 4.

Confirm the Amortisation ToC before moving to Sub-requirement 4.

---

## Sub-requirement 4: Amortisation Strategy

**Definition (FIT v14 5490):** *"The specific restructuring of the payment exchange — installments, pay-as-you-go, income-contingent payments, or input financing — that circumvents the Critical Value Threshold and enables purchase within the customer's cash flow constraints."*

**Before writing the Amortisation Strategy, work these three steps in order** (ours, VA-3; no FIT source — a missing step prints as a diagnostic):

**Step 4a — Baseline honestly.** State where the current BFF stands on the Buy Block / cash flow constraint. Not "not yet addressed" and not "already solved" — what does it actually do, and what does it leave unresolved?

**Step 4b — Generate ≥2 candidate BFF mutations.** Structural changes (not features) that could align payment with the customer's cash flow rhythm materially better than the baseline. If you cannot produce two genuine mutations, say so explicitly — that is justification mode. Do not paper over it. Print the flag and go on to Step 4c (since 24 November 2026 this is a diagnostic, not a stop).

**Step 4c — Evaluate and decide.** For each candidate: could an incumbent adopt it without structural change (a diagnostic for the risk register)? Does it need collection or financing staff for each customer (FIT's staff test)? Does it change when payment fires relative to the customer's income event? What does it cost in coherence with R1–R5? Record the decision. Adopt a mutation (restate the evolved BFF) or hold the current one with explicit reasons each alternative was rejected. Never "it already works."

**The conditional part of R2's key cost is paid on capture (VA-198, RD-093; Tom, 11 November 2026: "this is what the latter buy block solves for").** Read each R2 `PRICED` line. Where it has a conditional part, the Amortisation Strategy must say when and how that part is paid once the customer captures the return: from proceeds, as a share, or on a named event. The customer return line reads "from proceeds" for that part. Enter the delay in the venture's cash flow: the conditional part arrives after capture, never upfront. If no form pays the conditional part on capture, say so and price on the unconditional part alone. Canon: ISO/IEC/IEEE 15288 §6.4.1 business or mission analysis. `[evidence: VA-198]`

**OUTPUT CONTRACT — emit this block before writing the Amortisation Strategy** (ours, no FIT source; a missing block prints as a diagnostic).

```
MUTATION GATE — R6
baseline: [one sentence: what the current BFF does on this dimension and what it leaves unresolved]
mutation_A: [structural change] | reason_considered: [why it could do better] | verdict: adopted/rejected | reason_verdict: [why]
mutation_B: [structural change] | reason_considered: [why it could do better] | verdict: adopted/rejected | reason_verdict: [why]
[mutation_C if generated]
differsFromBaseline: true/false
justificationModeFlag: true/false  ← set true if zero genuine mutations were produced
adoptedMutation: [name of adopted mutation, or "baseline_held"]
evolvedBFF: [one-sentence cumulative BFF incorporating the adopted mutation, or restatement of current BFF if held]
synthesisCheck: [real business analogue] for [domain], because [shared mechanism] — or "synthesis not yet earned"
```

If `justificationModeFlag: true`, print it as a diagnostic, try Step 4a once more, then write the strategy (not a stop since 24 November 2026).

Only after the contract block is emitted, write the Amortisation Strategy.

**Note:** the BALM framework calls this an "Amortisation Strategy" — not a cash flow strategy or payment strategy. The question it answers is: how does the payment structure align with the customer's actual cash flow rhythm so that the absence of a pre-existing budget line item does not prevent purchase? Must be stated as a strategy, not just payment terms.

**The architectural decision test:** a Strategy answer names the single structural decision that makes the Theory of Change fire in this specific venture context — not a description of what will happen as a result. Operational consequences (what will happen if the strategy works) are evidence the strategy is correct; they are not the strategy itself. Ask: "Is this an architectural decision, or a description of outcomes?" If the answer lists what will happen rather than naming the structural move that causes it, the strategy has not been found.

**Critical constraints:**
- Must work within the BFF the Workaround Strategy from R1 established
- Must not violate the R1 cost floor
- Must flag the R3 interaction — if payment timing changes, the working capital model must be updated

**Quality tests:**
- Does the strategy align with the customer's actual cash flow rhythm — or with a payment schedule the venture finds convenient?
- Is it stated as a strategy (a direction of architectural intervention), not as easier payment terms?
- Could an incumbent adopt it without changing their architecture? (Diagnostic; a Yes goes in the risk register.)
- Is the payment structure built into the product, with no collections or financing operation and no staff work for each customer (FIT v14 5526, 5530)? If staff work is needed for each customer, go back to Derive. This is the only loop-back at R6.
- Does the payment structure change the R3 working capital model? If so, flag for R3 update.

**Diagnostic questions:**
- What would it mean to design payment around the customer's income event rather than a calendar cycle?
- Who in the customer's value chain controls the moment when cash arrives? Could that actor become the payment collection point?
- Does the Amortisation Strategy change how much the customer is effectively willing to pay (R2 interaction) — because restructured payment changes the customer's perception of affordability?

---

## Note: payment-route actor (not an R6 output)

FIT gives R6 one output, the Amortisation Strategy (v14 5367). The gateway was designed at FIT R3 (`/balm-challenge-7-custom`). Old sub-requirement 4b, "Gateway Partner", is removed as an output (FIT alignment, 24 November 2026).

Where the Amortisation Strategy routes payment through an actor who sits where the customer's cash arrives (an employer, aggregator, retailer, platform or bank), name that actor and its role in the payment, and carry it to the actor business cases (VA-127). Check it against the gateway design from FIT R3: is it the same actor or a different one?

---

## Productizing R6 — Strategy → BFF

The Amortisation Strategy names the payment structure that aligns with the customer's cash flow reality. Productizing it means shaping the Payment Product so collection is triggered automatically by an event in the customer's routine. FIT: "Refine the product concept — carrying forward R1–R5 designs — so the payment structure is embedded in the product's value architecture, not managed as a collections or financing operation" (v14 5526).

**Target product component:** Payment Product (Using — payment trigger)

Work through these three questions before writing the cumulative BFF:

**1. Trigger in the architecture.** Is payment collection built into the delivery mechanism — triggered by a product use event, an income event, or a routine the customer already performs — or does it require a separate collection step? A collection step that lives outside the product appears in the AOM as a recurring cost that grows with scale. The payment trigger should be a property of the product form, not a process the venture runs. FIT's key question: "How does the product concept align the customer's payment experience with when and how they receive value — structurally, not through operational accommodations?" (v14 5530). **Staff test:** if collection or financing needs staff work for each customer, go back to Derive (sub-requirement 3). This is the only loop-back at R6.

**2. Accumulation.** Carry forward every earlier strategy (FIT v14 5533): Workaround (R1), Efficacy (R2), Alignment (R3), Attraction (R4) and Adoption (R5). Does the payment architecture sit compatibly within that BFF shape? Specifically: does the payment trigger align with the point in the customer's use routine where value has been realised (R2) and the product has been activated (R5)? Payment triggered too early (before value is realised) drives abandonment. Payment triggered too late (after the customer has moved on) drives collection cost. Confirm the timing is right for the architecture already established.

**3. R3 interaction.** Does this payment architecture change the working capital model? If the Amortisation Strategy shifts when cash arrives relative to when it is spent, the R3 BFF may need updating. Flag any timing changes for the R3 Scaling Architecture and note them explicitly in the BFF statement.

**4. At-scale test.** Is this mechanism designed for the venture operating at capital-payback scale — the volume at which all required investment is paid back at the required IRR — or is it designed for the first cohort? A BFF that requires founding-team bandwidth, managed-by-exception operations, or pilot-only concessions is a launch-phase design, not an architecture. Name the at-scale volume explicitly. If the mechanism breaks before reaching it, print `WARNING — carried to the next challenge` and add it to the risk register.

When all three are confirmed, identify the architectural spine before writing anything.

**Step 0 — Find the architectural spine.** The architectural spine is the single mechanism that runs through all prior requirements — the element whose removal would cascade failures across the most of C1 through C6. Every BFF has one. Finding it before writing forces the statement to be an architecture, not a list.

Diagnostic question: what would break first if you removed one core element from the design? The mechanism that cascades failures across the most requirements is the spine.

Write the opening sentence of the BFF around it. If the opening sentence could be "A product that does X (C1); does Y (C2); does Z (C3)..." — the spine has not been found. Go back and find it.

Write the cumulative BFF (C1–C6).

**Order of work — BFF C1–C6 confirmed.** Next, run sub-requirement 6 (Evaluate Risk) and Sections 5–8, then edit the design record. Announce: "BFF C1–C6 confirmed. Running Evaluate Risk and Sections 5–8 now." This is an order of work, not a hold: nothing in Sections 5–8 stops Design Review 2 or FIT R7 from opening (FIT alignment note).

---

## Sub-requirement 5: Business Form Factor (C1–C6)

**Definition:** *A cumulative statement of the venture's form factor incorporating all solutions from C1 through C6.*

Ask the user to state the updated BFF — a single coherent description that incorporates the Amortisation Strategy (and any payment-route actor) alongside the solutions from R1 through R5.

**The test for a BFF statement vs a list:** remove the challenge labels (C1, C2, C3...) and read it cold. Does it describe a product? Or a checklist? If a checklist, the architectural spine has not been found. A properly constructed BFF reads as a description of one coherent product — the challenge labels appear as parenthetical citations, not as the structural joints holding the sentence together.

---

## Sub-requirement 6: Evaluate Risk (FIT step 5 · Design Review 2)

**FIT's question (v14 5550):** "What could make this architecture fail? Then review the design so far." FIT: "An architectural risk is an assumption the design rests on — if it turns out to be false, something structural stops working. Risks carry forward and are re-checked at each requirement" (v14 10870).

Write the risk register for R6. One row for each assumption the Amortisation Strategy rests on:
- **Assumption** — stated so it could be false (for example, "the customer's income event arrives before the payment falls due")
- **What fails if it is false** — required; name the structural part that stops working
- **How to test it** — what would tell you, and by which route (desk, then count it ourselves, then ask; Research SOP)

Then re-check each live risk carried from R1 to R5: still live, removed by a design choice (name it), settled by evidence (name it), or accepted (give the reason). Add the flip value from Simulate rule 4 and any incumbent-test Yes as rows. Then run Design Review 2 (`/ive-fit-verifier-custom`). Neither step is a gate: FIT says "progress is never blocked" (v14 10760).

---

## R6 output format

```
SUMMARY
  Amortisation Strategy: [strategy in one sentence — the architectural direction]
  Buy Block type: [absolute price or no budget line / timing / lumpiness / reference point / contingent payoff / certainty premium]
  Critical Value Threshold: [the price point or payment structure at which purchase becomes infeasible (FIT v14 5460), and the trigger event at which each party's calculation tips positive]
  R3 working capital impact: [flagged / not applicable]

R6 — CASH FLOW CONSTRAINT (BUY BLOCK)
---
PRODUCT VALUE LIFECYCLE
  [Inline lifecycle diagram — HTML/SVG, embedded in design memo SR1 cell]
  Claimant lifecycle: [stage-by-stage summary — active, passive, value delivery, retained]
  Defendant/secondary lifecycle: [stage-by-stage summary]
  Value structure type: [punctuated / progressive / continuous — per party]

CRITICAL VALUE THRESHOLD
  Claimant: [trigger event + comparison + why it tips positive]
  Defendant/secondary: [trigger event + comparison + why it tips positive]
  Buy block type (per party): [timing / lumpiness / reference point / contingent payoff / certainty premium]

AMORTISATION THEORY OF CHANGE
  Parameter: [the parameter that governs whether the Critical Value Threshold can be overcome — FIT v14 5500]
  Class of problem: [named mechanism]
  Theory: [citation — peer-reviewed, citable]
  Current state: [specific and observable]
  Desired state: [completed state after the Buy Block is circumvented]

AMORTISATION STRATEGY
  [One to three sentences — the architectural direction]
  Strategy type (FIT v14 5490): [installments / pay-as-you-go / income-contingent / input financing / other — name it]
  Payment trigger: [the event in the customer's routine that fires collection]
  Staff test (FIT v14 5526): [no collections or financing staff for each customer / staff needed — back to Derive]
  Payment-route actor (if any): [who, and its role; carried to actor business cases]
  R2 interaction: [does restructured payment change effective willingness to pay?]
  R3 interaction: [does this affect working capital?]
  Customer upfront exposure (RD-063): [money the customer still has at risk before value arrives, after this design, at scale. It sets no price test unless Tom and the Head of Verification rule a bar]

STRATEGIES CHANNELLED INTO THE PRODUCT (FIT v14 5533)
  Workaround (R1): [...]   Efficacy (R2): [...]   Alignment (R3): [...]   Attraction (R4): [...]   Adoption (R5): [...]   Amortisation (R6): [...]

BUSINESS FORM FACTOR (C1–C6)
  [cumulative BFF statement]

READINGS (information — FIT alignment note)
  Margin of safety: [x]% against FIT 50% · [at or above target / WARNING — carried to the next challenge]
  Customer return: [x]% against FIT [50–100%+ small ticket / 300–1,000%+ big ticket] · [at or above target / WARNING — carried to the next challenge]

RISK REGISTER (FIT step 5 — Evaluate Risk · Design Review 2, not a gate)
  Assumption | What fails if it is false | How to test it | State (live / removed / settled / accepted)
  [one row per assumption; carried rows from R1 to R5 re-checked]

CONSIDERED / NOT CHOSEN (VA-4 — show your working)
  Baseline on this dimension: [honest current position of the BFF]
  Candidate mutations / options:
    A. [structural change or option] → [why it could do better] → [adopted / rejected because…]
    B. [structural change or option] → [why it could do better] → [adopted / rejected because…]
  Decision: [adopted mutation X — evolved BFF restated / held current BFF; alternatives rejected for reasons above]

SYNTHESIS CHECK (VA-1)
  Real-business analogue: [the venture now looks like [business], because [mechanism]]
  If none: [flag — parts not yet cohered; what is missing]

ACTOR BUSINESS CASES (VA-127) — one row per behaviour the architecture needs from anyone but the venture; a blank table prints "NOT FILLED" as a diagnostic (ours, no FIT source)
  For every actor whose behaviour this requirement's mechanism depends on (customer, counterparty, partner, payer, supplier, regulator):
    Actor: [role, not a name]   Behaviour needed: [the act, as a verb]   How often: [per transaction / once / per period]
    What it gains: [priced, by class — expended / foregone / risk-borne / friction; central with band; source tier]
    What it costs: [priced — time at loaded rate, money, risk taken on; band]
    Best alternative for this actor: [what it does today, or the rival it could use; its deflated surplus]
    Arithmetic (VA-157 — two literal lines; a row without both prints "NOT FILLED"):
      central:      gain £[x] − cost £[y] − alternative's surplus £[z] = surplus £[s]
      pessimistic:  gain £[x] − cost £[y] − alternative's surplus £[z] = surplus £[s]
      pessimistic reads at the combined band, never at every input's harmful end at once (VA-171 (Head of R&D, RD-053, 23 Sep 2026, object-after 25 Sep 17:00)): name the groups of inputs that share a cause; state independence or the correlation used (0.3 unless evidence sets another); spread one-off lines over the VA-162 count; print the all-at-once corner as a stress line.
    Surplus vs alternative: [positive at pessimistic · positive at central only · WARNING if ≤ 0 at central — printed, carried to the risk register]
    If WARNING or unpriced: the other force that supplies the behaviour: [a named party's request · a contract · a regulation · a relationship the architect holds — and what it costs that party]
  A behaviour the architecture needs with no positive surplus and no named force prints as a design-defect diagnostic and goes in the risk register (VA-89). It does not stop the design.

VA-102 — actor tracks opened at arrival / dispositions stated / counterparty drivers with acquiring transition: [list or 'no new actor or counterparty this challenge']

BFF DELTA AND UPSTREAM RE-VERIFICATION (VA-103) — a blank table prints "NOT FILLED" as a diagnostic (ours, no FIT source)
  What changed in the BFF at this requirement: [the structural change, or "no change — held"; at C1 this is the baseline BFF]
  Earlier requirements this same move ALSO serves (VA-106): [requirement numbers, and for each the mechanism by which this one move serves it — or "none: this move serves this requirement only"]
  For every earlier requirement (C1 to C[N-1]), on the BFF as it now stands (at C1: "none — first requirement"):
    C1  named checks: [unchanged / re-verified / FAILED — which check]   FIT: [unchanged / re-verified: FMOS x% / FAILED]
    C2  …one row per earlier requirement, none omitted…
  Any FAILED row: prints as a warning carried forward; the row's requirement is annotated, not overwritten (VA-95 cap now prints only)
  Function-gate re-run (only at C3, C7, C10): [every earlier requirement re-run in full on the cumulative BFF — filename of the consistency audit + verification artefact, or NOT YET]

QUALITY CHECK
  Does the value lifecycle diagram appear inline in the design memo SR1 cell? [Yes / No]
  Is the Buy Block correctly diagnosed — absolute price or timing (FIT v14 5435), and not conflated with price sensitivity? [Yes / No]
  Is the Amortisation Strategy architectural (not just easier payment terms)? [Yes / No]
  Does it work without collections or financing staff for each customer (FIT v14 5526, 5530)? [Yes / No — back to Derive]
  Could an incumbent adopt it without changing their BFF? [Yes — risk register / No — good] (diagnostic)
  Has the R3 working capital impact been flagged? [Yes / Not applicable]
  Confidence: [High / Medium / Low]
  What would increase confidence? [one specific check]
```

---

## Common failure patterns at R6

| Failure | What it looks like | What it means |
|---------|-------------------|---------------|
| Instalments run as a collections operation | Standard BNPL or 12-month instalment finance, chased by a collections team, is proposed as the Amortisation Strategy | FIT allows instalments (v14 5490) but wants the payment "embedded in the product's value architecture, not managed as a collections or financing operation" (v14 5526). Build the schedule into the product's rhythm. Staff work for each customer fails the staff test: back to Derive. |
| Price cut before diagnosis | Lowering the price is proposed before the block is diagnosed | FIT: "Do not reduce price before diagnosing the structural source of the block" (v14 5464). The block may be absolute price or timing (v14 5435). The Amortisation Strategy restructures the exchange "without reducing the total value created" (v14 5358). |
| Ignoring working capital implications | R6 shifts payment timing without updating R3 | Payment timing directly affects working capital. If R6 delays payment, the venture carries costs longer before revenue arrives. R3 must be updated to reflect the new receivables cycle. |
| Designed for average income | The Amortisation Strategy is built around an assumed average income rhythm | The cash flow map must reflect the actual income rhythm of the target customer — including the outliers and seasonal extremes — not a convenient average. The strategy that works for the median customer fails for the customers who need it most. |
| Conflating R6 with R2 | The Buy Block is attributed to price sensitivity rather than cash flow timing | R2 addresses what customers are willing to pay in aggregate (value perception). R6 addresses whether they can pay in the size and at the time required (the structure of the exchange, FIT v14 5460). Solve both separately. |
| Operational description as Strategy | Listing outcomes ("multiple providers compete", "fees fall", "customers persist") instead of naming the architectural decision that produces them. An outcome is evidence the strategy works — it is not the strategy. | Name the single structural move whose removal would make the outcome impossible. That is the architectural decision. Everything else is consequence. |
| Semicolon chain as BFF statement | "A product that does X (C1); does Y (C2); does Z (C3)..." | A semicoloned list of challenge solutions is a checklist, not a BFF. The statement should describe one coherent product architecture. Find the architectural spine — the single mechanism whose removal would cascade failures across the most prior requirements — and write the opening sentence around it. The challenge labels should appear as parenthetical citations, not as the structural joints holding the sentence together. |

---

## Relationship to other BALM requirements

**Sequence:**
- **R5** (prerequisite) → solves the Use Block; proves customers can activate and consistently use the product
- **R6** → solves the Buy Block; ensures customers who are using the product can pay for it sustainably
- **R7** → addresses gateway partners; who controls access to customers at scale

**R6 vs R2 distinction:** R2 sets the height of the customer value curve from the Key Monetizable Cost, and reads willingness to pay separately; value is not what the customer will pay. R6 addresses the payment architecture — how and when that payment is collected. A customer can accept the value proposition (R2) while still facing a Buy Block (R6) if the payment structure does not match their cash flow reality. Solve both independently.

**R6 → R3 link:** any change to payment timing in R6 directly affects the working capital model from R3. If R6 delays collection, the venture must carry costs for longer before revenue arrives — increasing working capital requirements. If R6 moves to prepayment or income-event collection, working capital requirements may decrease. Flag the interaction and update R3 when R6 is finalised.

---

## Optimisation intent

FIT's 50% margin target is a target, not a ceiling. Given everything built so far, use this requirement's framework to create the most efficacy for the target customer outcome and remove the most cost — i.e. increase the financial margin of safety. The goal is the most architecturally efficient solution: the highest ratio of customer value and FMOS improvement to complexity added. A passing answer leaves value on the table.

After arriving at any answer, ask: is there a simpler version of this mechanism that does the same work with less architectural complexity? Reduce to the minimum load-bearing form before closing the requirement.

---

## Generative discipline — mutate the BFF, don't justify it (VA-1 / VA-3 / VA-4)

Reference: `04-Projects/Family_High_Performance/context/va-design-discipline.md`

This challenge's job is **not** to confirm the current BFF already handles the cash flow constraint (the Buy Block). It is to find out whether changing the BFF could handle it **materially better**. Treat the current BFF as the baseline to beat — not the answer to defend.

**VA-3 — generate before you justify.** Before writing this challenge's Strategy:
1. **Baseline, honestly.** Where does the current BFF stand on the cash flow constraint (the Buy Block)? Not zero, not solved.
2. **Generative target.** "How could we change the BFF to do materially better on the cash flow constraint (the Buy Block) than the baseline?"
3. **Generate ≥2–3 candidate BFF mutations** — structural changes to the business, not features bolted on.
   ⚠ If you cannot produce two genuine mutations, say so explicitly. That is the tell you have slipped into justification mode — do not paper over it by restating the existing BFF.
4. **Evaluate each against the whole** — gain on the cash flow constraint (the Buy Block) vs cost to coherence (VA-1) and to dimensions earned in earlier challenges.
5. **Decide and record** — adopt a mutation (restate the evolved BFF) or hold the current one with explicit reasons each alternative was rejected. Never "it already works."

**VA-4 — show your working.** The candidates considered and rejected are not scratch work. Record them in the "considered / not chosen" block of the output format so the choice is auditable. Where a sub-requirement selects among options, first consider 2–3 — across the relevant customers/partners — then record which won and why the others lost.

**VA-1 — synthesis test.** When the (possibly evolved) BFF is stated, anchor it: "this now looks like [real business], because [shared mechanism]." If no clean analogue exists, flag it — the parts have not yet cohered into one business.

**VA-103 — the juggling question, made mechanical.** Canon reconceives the form factor after every theory of change, asking which BFF best supports all of them so far (Business Architecture Framework, 2023, p.10); a system solved for its functions sequentially is the failure the method names (Core Business Archetype, 2024, p.10). So at every requirement, after the synthesis check: (1) state what changed in the BFF; (2) re-run every earlier requirement's named checks and FIT on the BFF as it now stands, one row each, marked unchanged / re-verified / FAILED — an earlier pass is not evidence once the BFF has moved; (3) at each function gate (C3, C7, C10) re-run every earlier requirement in full on the cumulative BFF and run the consistency audit and venture verification there (extends VA-90's trigger list to after F2). Arrows point inward until nothing moves; only then may the BFF be said to explain the challenges. The closing state at C10 is ten verdicts on one BFF, each re-verified on the same cumulative state — a requirement whose last verification predates the last BFF move is not closed. (Tom, 8 September 2026, on delegation.)

**VA-202 — a part added to a held form must meet this requirement's own test, or the close searches the untried forms (Head of R&D, RD-106, 19 November 2026; from Tom's question that day, whether the method counts this as a failure, since the point is to make one product, not to add parts).** `[evidence: VA-202]` VA-3 lets a challenge hold the form with reasons, and VA-1 asks for one real business. Neither had a result that a close could fail on. So a run of 11 November 2026 held one form from C3 to C10, added a part at each challenge, failed its own test at C7, C8, C9 and C10, and closed each with a warning. Ask four questions at the close, after VA-103:
1. **Did the form change here?** Read the form space row (`shared/form-space.md`, VA-185). A new part, role, fee line, account or second route on the same row is not a form change.
2. **Did this requirement's own test pass?** The own test is the pass level that this skill or `/ive-fit-verifier-custom` sets for this requirement's outcome. Examples are a seven-point score with a pass level of five, or the share of orders that a new route carries. It is not the margin reading. The 9 November 2026 ruling (criteria registry, FMOS gates) makes the margin reading a warning. It does not make a failed own test a warning.
3. **If the form was held and the own test failed, which later requirement owns the lever?** Name it by number, with the lever that its skill names (VA-153 branches 1 and 2). At C10 no later requirement exists. At a function gate (C3, C7), a requirement in the next function counts only if its skill names this outcome as its own lever.
4. **Which one real business has every move that the form now holds?** In the synthesis check, list the moves of C1 to this challenge and print `analogue covers: k of N moves`. An analogue that needs two businesses ("joined to") or that does not have a move is the VA-1 flag: the parts have not cohered.

**The result.** When question 3 names no later owner, the close prints a `FORM SEARCH (VA-202)` block, and the next challenge opens whether or not it is filled (ours, no FIT source; a diagnostic since 24 November 2026). The block lists every form in the venture's form ledger that is not yet tried. It gives each form's reading on this own test. It records the decision: adopt a form (a form change, so VA-103 re-verifies every earlier requirement), or mark each form tried on this test, with its reading. At a function gate, the same block also closes a question 4 flag (an unowned design defect, VA-82). At other challenges, a question 4 flag prints and carries. This rule stops no run, fails no margin and moves no gate or band (VA-184: the run goes on). It adds one step before the next challenge. It applies to runs from 19 November 2026 and does not reopen a closed record (VA-52).

Print this block after the VA-103 table:

```
FORM HELD AND OWN TEST (VA-202)
  form changed here: [yes — row X to row Y / no — row held]   form held: [n] challenges in a row
  own test: [name] · [reading] against [pass level] · [met / not met]
  later owner (only if held and not met): [R-number and the lever its skill names / none]
  analogue covers: [k] of [N] moves · not covered: [moves, or none]
  FORM SEARCH (VA-202): [section or file / not owed — why]
```


**VA-127 — every actor the architecture needs carries a priced business case, gated against its own alternative.** VA-99 says an enabler carries a business case rather than a KMC; it does not say the case must be priced, and no challenge's output contract asks for the number. So a mechanism can be true (the partner already performs the act) and worthless (routing it through the venture is worth nothing to the partner) and clear every named check. One studio run, 11 September 2026: the anchor buyer's stated value — its statutory payment-practices report as a by-product — priced at about £1,000 a year against a £1,285 compilation cost, once an OCV was actually computed for the buyer; the small buyer's surplus was £4 at central and negative at the pessimistic corner. The behaviour the whole architecture rested on — confirmation — was allocated to the actor the record had studied least, and the Integration ToC read as answered because it named a theory (North 1990) without pricing the cost the theory says drives adoption. The rule: for each behaviour the architecture depends on, name the actor, price what it gains and what it costs, show the surplus against its best alternative — or name the other force that supplies the behaviour and what that force costs its supplier. Unpriced and unforced is a design defect. (Tom, 11 September 2026: "should always explain why actor carries the product.")

**VA-106 — name the earlier requirements this move also serves, or say it serves none.** The ten requirements are constraints the whole business form factor must satisfy together, so one structural move can close several at once, and a design in which no move ever does is a set of parts rather than one business (VA-1). **State the count and the mechanism at every requirement, in the table above.** "None: this move serves this requirement only" is a legitimate and common answer — the rule asks the question and forbids no answer. **The verification pass scores this from the table you wrote, not from its own reading**, so a requirement that leaves the line blank has not completed its output block. `[evidence: VA-106]`

*(VA-102 insert — Head of R&D, 16 Sep 2026, object-after 18 Sep 12:00; closes canon-sweep finding (i))*

**VA-102 — every actor track opens at arrival, and a named absence names its substitute.** The customer's four fixed states put arrival at the front of the customer's journey. They bind no other actor, so a user track or a partner track can open on an actor already engaged with the venture and nothing objects. Whenever this requirement's move adds or changes an actor track (a user, a partner, a payer, a funder, a supplier) or adds a resource-model driver that scales with a count of counterparties, answer three questions in the output block. **(1) Where does each actor's track open?** At a state in which the actor does not yet know the venture exists — or with a recorded reason for opening later. A non-customer track may compress the customer's four states; it may not skip arrival silently. **(2) Where a transition carries no product by decision, what activity does the work instead?** Name it, and put it in the operating model with a driver. An activity named in prose and performed by a person is in the operating model, or it is not in the venture; assigning it to the principal moves it to a resource nothing sizes. **(3) For every driver that scales with a count of counterparties, which routine is accountable for it and which journey transition acquires them?** The rule asks a question and forbids no answer: "no acquisition activity, by design" passes where the mechanism that replaces it is named and its cost is driven. The abuse test: an actor whose participation the architecture asserts may not be disposed of as not-applicable; if the design fails when that actor declines, the actor arrived somehow, and the model says how. **The score this run will meet:** `validate_model.py` runs `_check_track_arrival` on every user track and partner track, and it is a hard error on any model dated on or after `ARRIVAL_RULE_FROM = 2026-09-07`; regression R-CTM9 checks clause 1 and R-W15 checks clause 3, in both directions. A requirement that adds no actor and no counterparty driver writes "no new actor or counterparty this challenge" on the line, and that answer passes. `[evidence: VA-102]`

---

## Process discipline

These rules apply to every session working through this skill's sub-requirements.

### 1 — One field at a time, strictly gated

For each sub-requirement, the sequence is fixed:
1. **Display the definition** — output the sub-requirement number, name, and its full definition verbatim as a blockquote, exactly as written in this skill document
2. **Then ask** — only after the definition is shown, invite the user to respond
3. **Never reverse this order** — do not propose a solution, suggest an answer, or ask a question until the definition has been displayed

Do not move to the next sub-requirement until the current one is confirmed by the user. If the user drifts into the next sub-requirement, name the drift and complete the current one first.

### 2 — No design solutions until the Theory of Change is complete

The Strategy cell is locked until class of problem, theory, context, and outcome are all confirmed. Do not propose mechanisms, tactics, or architectural moves during Diagnose or Theorize. Design thinking before theory produces solutions without foundations.

### 3 — Theory stress-testing before acceptance

Before accepting any theory as the basis for a ToC, ask: has this been undermined by the replication crisis? Is there a Peters/ergodicity critique that reframes the finding as rational rather than biased? Peer-reviewed theories that have been substantially challenged should not be used as primary theoretical anchors. If a theory is contested, name the challenge and find a more robust alternative before proceeding.

### 4 — Cross-requirement elegance: check the sequencing

When claiming that a previous requirement's mechanism also solves the current one, verify that the mechanism actually reaches the customer at the right moment in their use routine. A mechanism that fires at the wrong time — after the decision point, or before the customer encounters the block — does not solve the current requirement, even if it addresses the same underlying problem.

### 5 — Distinguish three questions that challenge fields often conflate

When diagnosing any block or bottleneck, keep these three questions separate:
- **Where does it manifest?** — the specific step in the use routine or operating model where the block appears
- **What is the main factor causing it?** — the underlying factor, not the location
- **What class of problem does it represent?** — the theoretical category that determines which body of research applies

These belong in different fields. Collapsing them produces vague diagnoses and mismatched theories.

### 6 — No forward references (VA-80)

Solve this challenge with what exists at this challenge: the PCO and the solutions of the challenges before it. Do not use a later challenge's mechanism, actor or vocabulary to close a gap here. If a condition cannot be met with what exists, record it as a residual carried to the later requirement by number, and say nothing about how that requirement solves it. A cell that names an actor or mechanism the architecture has not yet introduced is not complete; it is borrowing.

### 7 — Credibility mechanisms: name the receiver, the instrument and the supplier (VA-81)

Whenever a cell relies on an element whose job is to make an actor believe something — an endorsement, a certification, a signal, a warranty, a published record, a guarantee, "independent" anything — the cell is not complete until it states, in this order:

1. **Receiver.** The named actor whose belief changes, and the decision that belief changes (settle sooner; buy the portfolio; integrate the product).
2. **Proposition.** The one thing the receiver must accept as true.
3. **Instrument in use today.** What that receiver relies on now to accept propositions of this kind, with evidence. Their routine of trust, not ours.
4. **Instrument test.** The element must be that instrument, or a substitute the receiver already accepts. A signal the receiver cannot read is not a signal: it must be costly to fake and cheap for *that receiver* to read (Spence).
5. **Supplier test.** At least one named organisation sells or issues that instrument today, shown from public record *before* the element is admitted. If none does, the element is a component the venture must build and cost, not a partner to be found; write it as such.
6. **Re-derivation.** If a later challenge changes the receiver or the decision, the element is re-run at that challenge. It is never inherited by its label.

Properties of the provider — "independent", "no stake", "standing" — are necessary and never sufficient; "standing" has no meaning until the receiver is named. An element a later challenge depends on may not be deferred to "implementation".

*The failure this cures:* a cell required a provider property rather than a named receiver; the shortlist was chosen on fit and speed; nobody asked which actor had to be convinced, what that actor reads, or whether the supplier sells the thing. A later challenge then moved the receiver, and the element was carried forward by label to the end of the run. `[evidence: VA-81]`

---

### 8 — Test whether an X exists before designing for one, and admit an internal holder (VA-92)

Every requirement that asks *who is the X* — the gateway partner, the block, the intermediary, the supplier, the constraint — must first test whether an X exists on this venture. Enumerate candidates only after the test.

**Three dispositions, not one.** Each is a legitimate answer:

- **(a) An external holder, activated.** The conventional answer the requirement was written for.
- **(b) An internal holder the architecture has already activated.** A function inside the customer's own organisation, or inside the venture, that is already performing the work without being named as the thing the requirement asks for. Where this is the answer, **the requirement's work is to make its output portable to the next customer, not to recruit it.**
- **(c) A stated absence, on falsifiable tests, with the arithmetic published.** Name the tests, answer each from the record, and publish the numbers that settle them.

**Run the affordability screen before enumerating candidates.** State the maximum the architecture can pay any holder of this role, derived from the venture's own binding gate, before a single candidate is named. **Invert it where the role holder pays the venture rather than being paid by it (added 4 September 2026).** For a customer, a payer or any role that is a source of money, the screen becomes **the minimum the architecture must charge**, derived the same way from the binding gate. The Screen required revenue per customer is not that gate and sets no such minimum (RD-120). Stating a maximum-payable for a role that pays you is meaningless, and a run that follows the wording literally will either skip the screen or produce a number with no referent. `[evidence: VA-92]`

**The failure this cures runs in both directions.** A run following the form literally when no X exists will either manufacture one — the exact failure the "do not manufacture a partner" instruction warns against — or record the requirement as not applicable and lose its whole value. On the venture that produced this rule, two requirements reached the right answer only by working against the skill's framing, and both answers came from the redirect rather than from the enumeration. `[evidence: VA-92]`

**Where the absence is found, redirect rather than close.** State the question that is live instead. A worked redirect from the cash-flow requirement — *what observable event fires payment, and is it the event the financial model assumes?* — carried the whole of that requirement's value. `[evidence: VA-92]`

---

### 9 — Challenges that share the cumulative business form factor do not close in parallel (VA-85)

The dependency matrix already knows which requirements share inputs. Sequence those. Where a run must proceed in parallel on the principal's instruction, it is **forbidden from closing its gate on a shared input** and must declare that slot OPEN in its cumulative statement.

*Failures this cures, both within two days (2–4 September 2026):* four workstreams resolved 22 findings in parallel without reading each other, and the re-run audit scored every original finding closed while returning ten fresh contradictions, all of one kind — a resolution written without reading a resolution of the same date. Then R2 and R3 ran in parallel: R3 declared its C2 slot OPEN, correctly, and the damage was one assembled sentence in the design record rather than a contradiction. The rule is what made the second outcome cheap.

---

### 10 — A long production run writes incrementally (VA-88)

For any step expected to run long: **create the output file with its section headings before reading the sources, and save after each section.** Work on disk survives an interrupted run. Work held in context does not. **The skeleton exists so the file exists; its headings carry no authority (added 4 September 2026).** Headings written before the skills are read will sometimes be wrong — a challenge may define four sub-requirements where the skeleton assumed five. Overwrite them without ceremony. A run that keeps a wrong heading because it wrote it first has inverted the purpose of this rule.

*Failure this cures (3 September 2026):* three runs on one venture stalled with the same signature — a long stretch of reading with no write, then the run ended. The two that had already written files lost nothing. The one that had written nothing lost everything. The next run was told to write the skeleton first and completed cleanly.

---

## Notes

- This is a custom skill, protected from Dex updates
- Edit `.claude/skills/balm-challenge-6-custom/SKILL.md` to modify
- **Skill chain:** `/balm-challenge-5-custom` (R5) → `/balm-challenge-6-custom` (R6) → Design Review 2 (`/ive-fit-verifier-custom`, not a gate) → `/balm-challenge-8-custom` (FIT R7)
- **R3 interaction:** R6's payment structure changes the working capital model — flag for R3 update if payment timing shifts
- **Related skills:** `/theory-of-change-custom` (ToC tool, invoke with "R6 Amortisation" if a formal ToC is required); `/ive-fit-verifier-custom` (FIT Design Review reader; Design Review 2 runs after R6 and is not a gate, FIT v14 10760)
- IVE source — the canon is a body of co-authored work, not one paper:
  - Simanis, E., Samani, S., Burnett, P. & Stuart, J. (2021). *Introduction to the Integrated Venture Engine.* Cornell SC Johnson College of Business
  - Simanis, E., Manuel, T., Khater, M., Palmer, E. & Bergmann, J. (2023). *Rediscovering Capitalism: How Blue-Chip Builders Created Transformative Impact and Profit.* YNOT Institute Working Paper 1, Queens' College Cambridge
  - Simanis, E., Manuel, T., Khater, M., Palmer, E. & Bergmann, J. (2023). *The Business Architecture: The Hidden Code of Industry Disruption.* YNOT Institute Working Paper 2, Queens' College Cambridge — the Business Architecture Framework
  - Simanis, E. et al. (2024). *The Core Business Archetype* (Jan); *Engineering New Market Ventures* (Apr); *The Market Creator's Dilemma* (Nov)
  - Simanis, E. (2025). *Built to Hold* — the FMOS gates; Simanis, E. & Donohue, K. (2025). *Deciphering the Market Creator's Dilemma.* MIT Sloan Management Review
  - Attribution rule (WS1 feedback log, 5 and 17 Sep 2026): Tom Manuel is a co-author on the 2023 papers; "co-developer of the method" is not supported. TMTH's own additions are the WS1 standards, the VA register, the circle end-state and the direction rule
- VTS source: IVE Venture Training Studio, Half-Solved + Cornell MCL, July–October 2025
- Customer Transformation Model (CTM) reference: Simanis (2021) — Phase 3 (Paying) is where the Buy Block lives

---

## Integrated Model Build & FIT Gate

> **🧍 PROPERTY-HOLDER TEST (VA-71, mandatory before the CTM update — added 1 Sep 2026).** Read the workaround (or this challenge's strategy) and the requirement back, and name every property they assert — watch for: *credible · trusted · willing · convinced · perceives · believes · finds it rational · treats it as*. Each names a state inside a person. For each property, name the actor who holds it. If that actor is not the customer, they get a `user_tracks` (or `partner_tracks`) entry in the CTM, and every transition on it is carried by a product component or explicitly flagged with the reason. **A property asserted and not carried to its holder is a relocated bottleneck, not an eliminated one.** `[evidence: VA-71]`

> **🧮 FIT-STALENESS RULE (VA-74, Tom's ruling 1 Sep 2026: "the check is always the FMOS of the product").** The FIT gate's check is measured against the venture's whole cost structure, customer value and willingness to pay — the FMOS — never against a narrower stack. The FIT block must record the **component set it was computed on** (the CTM roster at computation time). If this challenge's component set changes on any later run — a component added, removed or re-carried — the FIT reading is **stale by definition**: print `STALE` beside it and recompute the margin against the new set. This is our own rule (no FIT source); since 24 November 2026 it prints and does not suspend Complete. Adding a component and leaving the FIT verdict untouched is the recorded failure this rule exists to stop.


These sections run after the BALM diagnostic work above is confirmed. They make R6 self-contained: it updates the CTM and AOM, updates the financial model, and runs the FIT gate before marking R6 complete.

**Model file naming convention — challenge-labeled, not version-numbered.**

Every model file is named by the challenge it reflects, not by an incrementing version number. The format is:

| Model | Filename convention | Example |
|-------|-------------------|---------|
| CTM | `[venture]-ctm-at-C[N].html` | `acme-ctm-at-C6.html` |
| AOM | `[venture]-aom-at-C[N].html` | `acme-aom-at-C6.html` |
| Fin-Sim | `[venture]-fin-sim-at-C[N].html` | `acme-fin-sim-at-C6.html` |

When updating a model for challenge N: copy the prior challenge file (`at-C[N-1]`) to a new `at-C[N]` file, apply the targeted edits, and save. The prior version is preserved unchanged. Do not use version numbers (v1, v2, v6) — they convey no information about which architectural state the model reflects.

If a prior file uses version-number naming, rename it to challenge-labeled naming before editing. The canonical naming is `at-C[N]`.

### Section 5 — CTM Update *(gate: strategy confirmed)*

**Order of work — Sections 5–8 before the VDR edit.** Do CTM, AOM, Fin-Sim and the FIT readings before editing VDR content. This is an order of work, not a gate (since 24 November 2026). It exists because skipping Sections 5–8 and going straight to VDR editing is a known failure pattern (logged WS1, 4 June 2026).

Ask the user:
- "What product component does the Amortisation Strategy add or change?"
- Which CTM phase does it affect? **Phase 3 — Paying (payment trigger)**
- Which 4-D product delivers it? **Payment Product**
- What is the specific element? (e.g. "payment collected as a fixed percentage at the customer's income event — harvest sale, salary date")
- What state change does it produce in the customer? (Cognitive / Emotive / Behavioural)

**R6 — update mode:** Add or modify only the affected Phase 3 rows in the existing CTM. The Amortisation Strategy adds or modifies the payment trigger mechanism in Phase 3 — Paying. Do not rebuild the whole document.

**Catch-up mode:** If the CTM does not yet exist (because prior challenges were run without this integrated structure), build it retrospectively from all confirmed strategies for R1 through R5, then add R6's payment mechanism.

**Diagram format:** follow `.claude/skills/shared/ctm-diagram-spec.md` exactly — horizontal swimlane flow diagram: sparse white state rectangles, coloured hexagon product nodes sitting *between* states on the transition arrows, decision diamonds where the journey forks, escalation box for formal/default tracks. No THINK/FEEL/DO matrix rows, no product tags inside state boxes. Read the spec before generating.

**File naming:** `[venture]-ctm-at-C[N].html` — label by challenge, not version number (per the naming table above).

**Execution route (mandatory — edit the model, generate the views):** the CTM lives as a model file, `[venture]-ctm-model-at-C[N].yaml`; the HTML record and the layered draw.io view are GENERATED from it and never hand-written.
1. Copy the prior challenge's model file to the new `at-C[N]` name, then apply this challenge's confirmed strategy as edits to states / transitions / component IDs (Flow Register format, e.g. `WP-2`). The format authority is `.claude/skills/shared/ctm-diagram-spec.md`. Do not read another venture's model file to learn the format. `[evidence: VA-BS1]`
2. Generate both views:
   `python3 .claude/skills/shared/generators/generate_ctm_html.py <path>/[venture]-ctm-model-at-C[N].yaml`
   `python3 .claude/skills/shared/generators/generate_ctm_drawio.py <same YAML>`
3. The generators self-check and REFUSE to write on an incoherent model (a transition with no component and no flag, an unknown state, a malformed component ID). Fix the YAML — never hand-edit a generated file, never weaken the check.
4. **Catch-up:** if no model file exists yet (venture predates the model-file pattern), build the YAML from the current CTM record first, generate, confirm the output matches the record, then apply this challenge's changes.

Before proceeding to Section 6, confirm the CTM file has been written.

---

### Section 6 — AOM Update *(gate: CTM written)*

Ask the user:
- Which stream? **Using** (payment collection is a Using-phase activity — the customer uses the product and payment fires)
- Which level? (LMU / Territory / HQ)
- What role manages the payment collection trigger?
- How long does it take per unit?
- What is the volume driver? (per unit / per inquiry at X% conversion / per stage at Y% probability / fixed per LMU)

**Check for common errors before writing:**
- Has a pre-purchase activity been divided by the conversion rate?
- Has a new enabler role been added if the delivery role requires supervision or QA?
- Has a new HQ function been added if this solution requires central support (e.g. income-event payment processing at HQ)?

**LMU sizing check:**
1. Is this LMU large enough to be economically viable? (Enough volume to cover fixed LMU costs?)
2. Is this LMU small enough to replicate fast? (Can we stand up another one in weeks, not months?)
If both YES → PASS. If either NO → FLAG before proceeding.

**R6 — update mode:** Add or modify only the affected Using stream activity rows. Do not rebuild the whole AOM.

**Catch-up mode:** If the AOM does not yet exist, build it retrospectively from all confirmed strategies for completed challenges before updating for R6.

**R3 interaction:** If R6 changes payment timing (earlier or later), flag the working capital impact — the R3 fin-sim model may need updating. Note explicitly in the AOM whether this is cash-positive (earlier collection) or cash-negative (later collection) relative to the R3 baseline.

**Diagram format:** follow `.claude/skills/shared/aom-diagram-spec.md` exactly — Ops Map + flow diagram, not a table. Build the Ops Map first; activities are derived from flows, not invented.

**File naming:** `[venture]-aom-at-C[N].html` — label by challenge, not version number.

**Execution route (mandatory — edit the model, generate the views):** the AOM lives as a model file, `[venture]-aom-model-at-C[N].yaml` (actors · organisation with FTE and work drivers · components with allocations and DRIs · product/information/money flows per the IFC three-flow decomposition · spine order · waypoints). The views are GENERATED from it and never hand-written.
1. Copy the prior challenge's model file to the new `at-C[N]` name, then apply this challenge's confirmed changes. The format authority is `.claude/skills/shared/aom-diagram-spec.md`. Do not read another venture's model file to learn the format. `[evidence: VA-BS1]`
2. Generate the views:
   `python3 .claude/skills/shared/generators/generate_aom_html.py <path>/[venture]-aom-model-at-C[N].yaml` (the Op Model Map)
   `python3 .claude/skills/shared/generators/generate_aom_drawio.py <same YAML>` (layered draw.io / Lucid view)
   `python3 .claude/skills/shared/generators/generate_aom_sysml.py <same YAML>` (machine-checkable SysML v2 — optional but recommended)
3. The generators self-check and REFUSE to write on an incoherent model (a component with no flow, an allocation to a non-existent function, a flow endpoint that resolves to nothing). Fix the YAML — never hand-edit a generated file, never weaken the check.
4. **Catch-up:** if no model file exists yet, build the YAML from the current AOM record first, generate, confirm equivalence, then apply this challenge's changes.

Before proceeding to Section 7, confirm the AOM file has been written.

---

### Section 7 — Fin-Sim Update *(gate: AOM written)*

Identify which AOM activity streams and levels were updated in Section 6. Then:

1. Map those activities to the financial model's cost lines:
   - **Using stream at LMU level** → drives COGS (payment collection activities per unit)
   - **Payment timing change** → updates working capital model (earlier collection reduces WC requirement; later collection increases it)
   - **Using stream at HQ level** → drives fixed overheads

2. Update the financial simulation with the new activity costs and timing.
   - If a fin-sim exists: update the relevant cost lines and the working capital timing. Do not rebuild the whole model.
   - If no fin-sim exists: flag it — prompt the user to run `/ive-fin-sim-custom` before continuing.

Before proceeding to Section 8, confirm the fin-sim reflects the updated AOM and any revised working capital structure.

---

### Section 8 — FIT Verifier Gate *(gate: fin-sim updated)*

Run the financial margin of safety calculation. Display it in this format:

```
COST FLOOR (Cost_high, from AOM)   £[X] / unit
WILLINGNESS TO PAY (low; from R2)  £[Z] / unit    ← never above value
SELECTED SELLING PRICE (low–high)  £[P] / unit    ← from the R2 value surplus (pricing standard 1a)
REQUIRED PENETRATION               [x]% at the selected price

CUSTOMER RETURN                    [x]%           ← low value ÷ high price − 1; FIT target 50–100%+ small ticket, 300–1,000%+ big ticket
FMOS                               [X]%           ← (WTP_low − Cost_high) ÷ Cost_high

READING: [at or above target / WARNING — carried to the next challenge]  (printed; not a gate)
```

**The gate verdict block — literal, filled here, not described later (VA-157, RD-038) (Head of R&D, 21 Sep 2026, object-after 23 Sep 12:30).** The three-limb close (Step 5 below) fills this block. Print it beside the FIT result now, in this form, and fill every field; a run file that lacks the literal block prints a missing-block diagnostic (the fix R-W5 asked for; not a stop since 24 November 2026). It is the same block as Step 5's and the two must be identical.

```
GATE VERDICT — on the cumulative architecture C1 to C[N]
  logical limb:      [PASS / PROVISIONAL / WAIVED / FAIL]    checks failed: [n]   VA-176: WAIVED prints its waiver line
  operational limb:  [PASS / PROVISIONAL / WAIVED / FAIL]    checks failed: [n]
  financial limb:    [PASS / BORDERLINE / WAIVED / FAIL]     FMOS [X]% against FIT's 50% · binding gate [name]: [surplus / breach]
  dispositions:      [every failed check, with its kind]
  capacity figure:   [the single figure, and confirmation prose and arithmetic use the same one]   VA-91
  independence:      [shown / NOT shown — are the two financial halves one measure?]              VA-97
  gates driven:      [n gates tested; first to fail: [name], margin [x]]                           VA-84
  verification:      [artefact filename, or NONE — printed; NONE caps nothing since 24 Nov 2026]  VA-90
  inherited:         [worst verdict of any prior challenge this builds on, and which]
  repairs:           [any upstream failed check this closes — name it, show the arithmetic — or "none"]
  loop_backs:        [n this requirement; at 3 — pivot / different form, stated, with the FIT line that decides]   VA-151
  ladder:            [rung 1–5 · candidate k of n on that rung · rungs closed by ruling, or "none"; at a change of stream or a stop, the SEARCH STATE block]   VA-177, VA-184
  loop-gate branch:  [for every FAIL — this / adjacent / non-adjacent owner · re-derived cap · autonomous choice, with record]   VA-153
  all-worst:         [fit and business margin at all-worst, volume included: corner [x]% · searched [y]% with the search named, or searched: not run · [reason]; lowest volume stated, or named as not yet read; missing lines named]   VA-179, VA-183
  sums checked:      [`python3 -I .claude/skills/shared/generators/check_record_sums.py --gate <this record>`: exit 0, or each refused line named. Every printed result is a SUM line, every cost a COST LINE, and a cost the text says is in a row carries IN COST LINE. A result the checker cannot recalculate fails the financial limb (RD-082, RD-083, RD-086)]   VA-193
  method:            [`python3 -I .claude/skills/shared/generators/method_stamp.py write <run folder> C[N]`: print its line — commit · on GitHub yes/no · uncommitted method files N. Then `check <run folder>` exit 0. A run with no stamp at open is refused (RD-087)]   VA-195
  closes:            [optional; information only; no reading needs a close (RD-121). If given — each close: later challenge · amount · arithmetic · input moved; margin recomputed with all applied at once]   VA-179
  range reading:     [chance of nil · chance of 50 per cent (FIT's margin target; RD-121) · difference volume makes · band ends: limit or one in ten, run default, exceptions named; or n/a with the reason]   VA-180
  customer return:   [low value ÷ offered price − 1 at worst · upfront or from proceeds · independence: NOT shown · shared input: price · restates an assumed share?; n/a at C1]   VA-181
  launch constraints:[none inside SR1–SRn and this block — or the offending line, which fails the logical limb]   VA-23
  spread count:      [the one count used for any fixed-cost spread, why it is the at-scale count; margin at the PCO's other counts]   VA-162
  shared input:      [none — or the input that drives both the margin and the binding gate; then independence reads NOT shown]   VA-160
  VERDICT:           [PASS / PROVISIONAL / FAIL]  — may not exceed `inherited` unless a repair is shown
```

**FMOS formula — cost denominator.** `FMOS = (Low willingness to pay − High full unit cost) / High full unit cost` (Simanis, *Built to Hold*, p.7). Willingness to pay is FIT's credible price, or the chosen price under pricing standard P1 to P5: read from research or a sourced comparison, never above value, and never set by the key cost. Value is the part of the R2 Key Monetizable Cost the venture removes for each customer group, read from what that group carries today (VA-191). It is not the price. Where no research or comparison exists, enter value as the willingness to pay, marked `upper limit: no customer return taken off`. The selected selling price comes from the R2 customer value surplus (pricing standard 1a). The Screen required revenue per customer enters none of these figures (RD-120). Do **not** use `(Price − Cost) / Price` (gross-margin / price-denominator) — it is a different, incompatible metric and understates the figure. Customer return prints against FIT's targets (v14 855): 50–100%+ for a small ticket, 300–1,000%+ for a big ticket; below target prints `WARNING — carried to the next challenge`.

**For R6:** Use the R2 customer value, the willingness to pay and the selected selling price (pricing standard 1a). A cost this requirement adds updates the full unit cost. It does not cap the price, and the price does not cap it: recalculate the modelled required price, the margin of safety, the customer return and the required penetration. The cost added here is the payment collection activities. Note any working capital delta from the R3 baseline.

**Readings (cost-denominator FMOS) — FIT alignment, 24 November 2026:**
- **Margin of safety at or above 50% (FIT's target):** print "at or above target". Proceed to the three-limb close below — never straight to Section 9.
- **Margin of safety below 50%:** print `WARNING — carried to the next challenge`, with the lever that is off (full unit cost too high, or willingness to pay too low) and the flip value. It goes in the risk register. It is not a stop and sends nothing back (FIT v14 10760). The old 25% PASS / BORDERLINE / FAIL bands are removed.
- **Customer return:** print against FIT's targets (50–100%+ small ticket, 300–1,000%+ big ticket), with the same WARNING line below target.
- **The one loop-back is FIT's staff test (v14 5526, 5530):** if the Amortisation Strategy needs collections or financing staff for each customer, go back to Derive. Item 30's test, held by the Head of Verification, decides the move to engineering.

**Theory robustness check (embedded in FIT):**
Ask: "What is the named theory grounding the Amortisation Strategy? Name the mechanism and the precedent."
- If named + replication precedent exists → T: PASS
- If named but replication uncertain → T: FLAG (replication risk)
- If no named precedent → T: FLAG (untested)
- If no theory at all → T: WARNING (printed; name the parameter and look for analogous cases, FIT v14 5500)


---

## ⛔ THE CLOSE IS THREE CHECKS, NOT ONE (VA-89, extended by VA-91)

> **FIT alignment, 24 November 2026.** The three limbs below are our own (no FIT source). They print. A FAIL on a limb prints as `WARNING — carried to the next challenge` and goes in the risk register. Nothing in this section stops R6 or holds Design Review 2 or FIT R7. The one loop-back is FIT's staff test: collections or financing staff for each customer sends R6 back to Derive (v14 5526).

*(VA-89 added 4 September 2026, on the principal's finding that a challenge could return PASS with one of the method's own checks failed. Extended the same day, on his second observation: the close has always been three checks — logical, operational, financial — and only the third carried verdict authority. Applied under his explicit delegation, which is the only authority under which the WS1 autonomy boundary permits an edit to this section. Logged against that boundary.)*

**The margin of safety computed above is one of three limbs. It is not the gate.**

The model stack builds three things — CTM → AOM → ARM → Fin-Sim → FMOS — and each of them can fail on its own terms.

| Limb | Model layer | The question it answers | It fails when |
|---|---|---|---|
| **Logical** | CTM, and the BALM answer behind it | Does the design's own logic hold? | A named check of the method failed and nothing has disposed of it |
| **Operational** | AOM | Can the operating model carry this design at the scale claimed? | The work does not fit the capacity, the roles, or the unit |
| **Financial** | ARM → Fin-Sim → FMOS | Do the economics clear, on the gate that actually binds? | The margin of safety fails, or the venture's own binding gate fails |

Compute all three before stating any verdict. A challenge that clears one limb while another has failed has not solved its requirement.

### Step 1 — logical limb: list every named check this challenge ran, with its result

At minimum, and **each one reports a result — a check not listed is a check not run**:

| Check | Rule |
|---|---|
| property-holder test | VA-71 |
| credibility mechanism — instrument and supplier tests | VA-81 |
| pointing test | — |
| coverage of the elimination conditions | — |
| limit of the analogue in the synthesis check | — |
| completeness contract | VA-73 |
| **no forward references** — nothing named that the architecture has not yet introduced | **VA-80** |
| **binding gate found by driving every gate**, not from one formula | **VA-84** |
| **shared-input declaration** — any slot closed against a parallel run is declared OPEN | **VA-85** |
| **incremental write** — the output file existed before the sources were read | **VA-88** |
| **existence test before enumeration**, with the affordability screen stated first | **VA-92** |
| **independence of the two financial halves** shown before both are reported | **VA-97** |
| **independent verification artefact** exists for this requirement | **VA-90** |
| **no launch constraint inside any sub-requirement or the verdict** — no-cash, founder hours, cold outreach, pilot volume, phase appear only in the carried-items row | **VA-23** |
| **loop-gate branch stated for every FAIL** — owner of the lever (this / adjacent / non-adjacent requirement), re-derived-input cap, autonomous warning-band choice, each with its record | **VA-153** |
| **fixed-cost spread count stated once**, with the reason it is the at-scale count, and the margin printed at the PCO's alternative counts | **VA-162** |

*(Rows without a rule number are the method's own long-standing checks. The seven in bold were added 6 September after an enforcement audit found them stated in prose and enforced nowhere — a rule that produces no friction when broken is never noticed as broken.)*

### Step 2 — operational limb: check the AOM against the design it has to carry

Four checks. Each returns PASS or FAIL, and a FAIL is disposed of at Step 4 like any other.

1. **Capacity.** Take the work this challenge's activities drive, at the volume the design claims, against the hours the operating model has. **State the capacity figure once and derive everything from it.** Where a capacity figure appears in prose and again inside a calculation, the two must be the same number. A headline figure that contradicts the arithmetic beneath it is a FAIL, not a rounding note. `[evidence: VA-91]`
2. **Role support.** Every activity has a role that performs it and, where it needs supervision or quality control, a role that supports it. An activity with no supporting role is a FAIL.
3. **Unit sizing.** The local operating unit is large enough to cover its own fixed costs and small enough to replicate in weeks. Either answer NO is a FAIL.
4. **Component carriage.** Every transition this challenge adds to the CTM is carried by a product component, or is flagged with the reason. The generators refuse to write an incoherent model; this check covers what they cannot see, which is a transition carried by a component that no role in the AOM staffs.

**5. Role review (process flow v6 step 6b, 15 September 2026).** For every operating-model component this challenge added or changed, the role named in its `dri:` field reviews the activities under its seat against that role's craft standard (Head of Sales → `launch-sales-standard.md`; Head of Marketing → `landing-page-standard.md`, `sales-marketing-asset-standard.md`; a role with no standard reviews from general practice and records "standard missing"). One question: can this role run this activity at the cost and volume the fin-sim assumes, and what does it need that the plan does not give it? The reviewer rewards a departure from how the function is conventionally done and fails only what the role cannot execute as specified. Output is findings, disposed at Step 4 — never rewrites. A run that records no role review for a component with a `dri:` fails this check (R-V2).

**Executable checks on this limb (sealed toolchain, 16 September 2026).** From the vault root, run and paste the result lines:

```
python3 .claude/skills/shared/generators/check_model_coverage.py <ctm.yaml> --aom <aom.yaml>
python3 .claude/skills/shared/generators/check_requirement_trace.py <ctm.yaml> --aom <aom.yaml>
```

A `REFUSED` result prints the label FAIL on this limb, disposed at Step 4. A check that cannot run because a model file is missing prints as missing, never as a pass. Neither holds the requirement (RD-121).

### Step 3 — financial limb: the margin of safety AND the gate that binds

The FMOS calculation above is the first half of this limb. The second half is required:

```
BINDING GATE — [name it, with the challenge that identified it]
  measure:      [the constraint — e.g. annual run-rate capacity, working capital peak]
  threshold:    [the value at which it fails]
  this design:  [the value] — [surplus / breach, as a percentage]
```

A venture's binding gate is rarely the FMOS. Name it at the challenge that first identifies it, and print it at every challenge after that one. **Where the binding gate fails, the financial limb fails, whatever the margin of safety says.** **A verdict block that prints only the margin of safety teaches the reader to watch the wrong number.** `[evidence: VA-91]`

**How to find the binding gate — drive the model across every gate, do not compute one threshold and name it (VA-84).** A gate found from a single formula is a guess about which constraint binds. Build the check cell, run the model against every gate it has, and report the one that fails first with the margin to it. **Where that margin is a small fraction of the assumed value, the margin is the finding and is reported unsoftened.** **Separate cause from consequence before reporting (added 4 September 2026).** Where two gates fail at the same smallest departure, test whether one is a consequence of the other; report the cause as the binding gate and the consequence beneath it. Otherwise one constraint is reported several times and reads as several problems. `[evidence: VA-84]`

Where no binding gate has been identified yet, say so, and say what would identify one. Do not leave the line blank.

**Show the two halves are independent before reporting both (VA-97, added 4 September 2026).** The margin of safety and the binding gate are only two checks if they measure different things. **Where one is an algebraic transform of the other, say so, report them as one check, and state what an independent second check would have to measure.** Test it: express both from the same inputs and see whether one reduces to the other. (Found in use: on one venture the margin of safety equalled the binding-gate ratio minus one, identically, at six data points across three records — they looked independent only because the two were computed at different points of the same assumption band. The 25 per cent margin band was, in effect, a test that the venture reached 62.5 per cent of its own objective, and it could not fail while the gate passed. **That limb had never had a passing independent check.**) A limb that prints two numbers which are one number under a transform is the single-number failure this whole rule was written to stop, wearing the fix's clothes.

**The margin of safety may not be computable, and that does not stop the limb (added 4 September 2026).** Where there is no willingness to pay to compute it against — no research and no sourced comparison — **state that the FMOS is not computable and why, and close the financial limb on the binding gate alone.** Do not return "provisional, pending data": an FMOS-only reading of a venture with no willingness to pay returns a non-answer, while its binding gate may be failing outright. (Regression run, 4 September 2026: the FMOS was not computable at any of C1, C2 or C3, and the zero-spend gate was breached at the first pound.)

**Executable check on this limb (sealed toolchain, 16 September 2026).** The margin of safety is computed by the script, never by hand:

```
python3 .claude/skills/shared/generators/fit_margin.py <venture>-fit-model-at-C[N]-<band>.yaml
```

Paste its verdict lines. A ceiling or floor below tier 1 must be a band, not a point; a bar that reads its own ceiling is refused; both refusals are FAILs on this limb.

### Step 4 — dispose of every check that did not pass, on any limb

> **RD-121, 26 November 2026: labels, not gates.** PASS, PROVISIONAL, WAIVED and FAIL in this part are labels that the sealed checking scripts read. A label, a cap or a disposition stops nothing, holds nothing and sends nothing back. Each prints, with a risk register row for a failed check. FIT's staff test, where this requirement has one, is the only send-back.

Three dispositions, and only three.

| Disposition | What it means | Effect |
|---|---|---|
| **Design defect** | The design could have been different and was not. The check failed on something inside the designer's control. | Prints **WARNING — carried to the next challenge**. Name which lever is off; add it to the risk register. (Staff work for each customer is the exception: back to Derive.) |
| **Standing constraint** | The check failed on a condition the principal set before the run and recorded in the PCO or a dated instruction — a regulatory perimeter, a market or a jurisdiction the principal excluded, a counterparty the principal barred. Not a design decision. **Launch constraints — no capital, one person, no spend, no cold outreach, a pilot's volume — are not standing constraints at C1–C10 (VA-23, RD-033): a check that fails on one was run on a launch instance, not on the architecture. Re-run it at scale; the launch form goes to the pilot-instance record after R10.** | Caps the verdict at **PROVISIONAL**. State the consequence, and the condition under which the constraint lifts. |
| **Build item** | The capability does not exist yet, and the design does not claim it does. | Label **PROVISIONAL** prints (caps nothing). Needs an owner, a convergence event, and the threshold at which the design must be re-run. |

| **Structural limit** | The check failed on something no design in this class could remove. Not a property of *this* design. | Label **PROVISIONAL** prints (caps nothing). The residual must be **named**, **bounded**, and paired with **the validation that addresses it**. |

**The test that stops "structural limit" becoming the new "consciously accepted with conditions" (VA-101, added 4 September 2026, renumbered 6 September — VA-96 was already claimed by a principal ruling the same day):** *could any competitor, with any budget, remove it?* **If yes, it is not structural — it is a design defect.** A structural limit must be true of **every venture in the class**, not merely of this one. It must state how much of the venture's value rests on it. And it must name the validation that addresses it, because the un-printable residue **is** the validation target — a structural limit with no validation named is an excuse, not a disposition.

*(Why this exists: the regression run of 4 September 2026 found that VA-89's original three dispositions could not hold the R1 residual — a counterparty's free decision to transact cannot be derived. That is not a design defect, since no design removes it; not a standing constraint, since the principal did not set it; and not a build item, since no capability closes it. Under "a check you cannot classify is a design defect", **every derivation-based venture would fail at C1 for a reason true of all ventures.** The rule was made that morning and misfired the same day.)*

> ⚠ **"Caps at PROVISIONAL" is a ceiling, not a floor (clarified 4 September 2026).** It means the verdict **may not be better than** PROVISIONAL. It does **not** mean the verdict reaches PROVISIONAL. **Step 5 still governs**: if any limb fails, the verdict is FAIL, whatever disposition the failed check carried. A disposition explains *why* a check failed; it never makes the check pass. (Found in use: a run hit a breached binding gate — so the financial limb failed — while the check's disposition was a build item, and Step 4 read as though PROVISIONAL were available. The run ruled Step 5 governs and was right.)

**A check the principal waives (VA-176, RD-054 (b)) (approved under Tom's delegation of 23 Sep 2026 13:10, "Act for me"; stands unless he objects by 25 Sep 2026 13:10).** A part of the close may read `WAIVED` only where the principal has released the run from a named check, in his own words, on a date. Print: `WAIVED — by: principal · date · words: "[quoted]" · scope: [which check, which challenges] · depth run instead: [none, or what was checked and its result] · risk accepted: [what is not known as a result] · lapses at: [the event]`. Only the principal waives. A waiver covers only the checks its words name. It releases the run from running a check; it never releases a result already computed, and a computed FAIL stands under Step 5. While any waiver stands, the verdict may not be better than PROVISIONAL, and the record is not called design-complete or VERIFIED. "NOT RUN" and "SENSE CHECK ONLY" are not values: without a waiver, a check not run reads FAIL on its part of the close. Canon: waiver and deviation (NPR 7120.5F Appendix A; EIA-649). **Labels only (RD-121, 26 November 2026):** WAIVED, FAIL and PROVISIONAL here are labels. They print; they stop nothing between requirements and send nothing back (FIT v14 10760, 10946). Whether a record is called VERIFIED is the Head of Verification's.

**A check that cannot be classified prints as a design defect.** If the run cannot place a failed check in one of the three, the disposition is design defect (a printed warning, not a stop). A standing constraint must be traceable to the PCO or to a recorded instruction from the principal. A constraint invented at the gate to explain a failure is a design defect, and calling it a constraint is the failure mode this rule exists to stop.

### Step 5 — state the verdict as a conjunction of the three limbs

```
GATE VERDICT — on the cumulative architecture C1 to C[N]
  logical limb:      [PASS / PROVISIONAL / WAIVED / FAIL]    checks failed: [n]   VA-176: WAIVED prints its waiver line
  operational limb:  [PASS / PROVISIONAL / WAIVED / FAIL]    checks failed: [n]
  financial limb:    [PASS / BORDERLINE / WAIVED / FAIL]     FMOS [X]% against FIT's 50% · binding gate [name]: [surplus / breach]
  dispositions:      [every failed check, with its kind]
  capacity figure:   [the single figure, and confirmation prose and arithmetic use the same one]   VA-91
  independence:      [shown / NOT shown — are the two financial halves one measure?]              VA-97
  gates driven:      [n gates tested; first to fail: [name], margin [x]]                           VA-84
  verification:      [artefact filename, or NONE — printed; NONE caps nothing since 24 Nov 2026]  VA-90
  inherited:         [worst verdict of any prior challenge this builds on, and which]
  repairs:           [any upstream failed check this closes — name it, show the arithmetic — or "none"]
  loop_backs:        [n this requirement; at 3 — pivot / different form, stated, with the FIT line that decides]   VA-151
  ladder:            [rung 1–5 · candidate k of n on that rung · rungs closed by ruling, or "none"; at a change of stream or a stop, the SEARCH STATE block]   VA-177, VA-184
  loop-gate branch:  [for every FAIL — this / adjacent / non-adjacent owner · re-derived cap · autonomous choice, with record]   VA-153
  all-worst:         [fit and business margin at all-worst, volume included: corner [x]% · searched [y]% with the search named, or searched: not run · [reason]; lowest volume stated, or named as not yet read; missing lines named]   VA-179, VA-183
  sums checked:      [`python3 -I .claude/skills/shared/generators/check_record_sums.py --gate <this record>`: exit 0, or each refused line named. Every printed result is a SUM line, every cost a COST LINE, and a cost the text says is in a row carries IN COST LINE. A result the checker cannot recalculate fails the financial limb (RD-082, RD-083, RD-086)]   VA-193
  method:            [`python3 -I .claude/skills/shared/generators/method_stamp.py write <run folder> C[N]`: print its line — commit · on GitHub yes/no · uncommitted method files N. Then `check <run folder>` exit 0. A run with no stamp at open is refused (RD-087)]   VA-195
  closes:            [optional; information only; no reading needs a close (RD-121). If given — each close: later challenge · amount · arithmetic · input moved; margin recomputed with all applied at once]   VA-179
  range reading:     [chance of nil · chance of 50 per cent (FIT's margin target; RD-121) · difference volume makes · band ends: limit or one in ten, run default, exceptions named; or n/a with the reason]   VA-180
  customer return:   [low value ÷ offered price − 1 at worst · upfront or from proceeds · independence: NOT shown · shared input: price · restates an assumed share?; n/a at C1]   VA-181
  launch constraints:[none inside SR1–SRn and this block — or the offending line, which fails the logical limb]   VA-23
  spread count:      [the one count used for any fixed-cost spread, why it is the at-scale count; margin at the PCO's other counts]   VA-162
  shared input:      [none — or the input that drives both the margin and the binding gate; then independence reads NOT shown]   VA-160
  VERDICT:           [PASS / PROVISIONAL / FAIL]  — may not exceed `inherited` unless a repair is shown
```

- **PASS** — all three limbs pass, with no failed check outstanding.
- **PROVISIONAL** — no limb fails, and every failed check is a standing constraint or a build item, each fully specified. The challenge may route to the next requirement. **The architecture may not be called design-complete, and no later requirement may rely on a capability recorded as a build item.**
- **FAIL** — any limb fails. Prints as a warning carried forward; it does not stop R6 (FIT alignment, 24 Nov 2026). An all-worst reading below target prints beside the verdict and is not a limb (VA-179).
- **Staff test (FIT v14 5526)** — beside the verdict print: "needs collections or financing staff for each customer? [No / Yes — back to Derive]". This is the only line that sends R6 back.

### Step 5a — the verdict composes forward: you cannot fail one requirement and pass the next (VA-95)

> **RD-121, 26 November 2026: labels, not gates.** PASS, PROVISIONAL, WAIVED and FAIL in this part are labels that the sealed checking scripts read. A label, a cap or a disposition stops nothing, holds nothing and sends nothing back. Each prints, with a risk register row for a failed check. FIT's staff test, where this requirement has one, is the only send-back.

> **FIT alignment, 24 November 2026.** The composed verdict below is our own (no FIT source). It prints as a label carried forward. It does not stop or hold a later requirement.

*(Added 4 September 2026, on the principal's finding. VA-89 and VA-91 defined the verdict for a single challenge and said nothing about how verdicts compose. In a cumulative method that omission makes the verdict meaningless: the first independent verification run under those rules returned FAIL on one requirement and PROVISIONAL on the requirement built directly on top of it, and nothing in the method objected.)*

**The business form factor accumulates. C5 contains C4.** A requirement's verdict is therefore **a statement about the cumulative architecture at that point**, not about the requirement's own contribution in isolation. Four requirements verified as four independent objects is a category error.

Four clauses.

1. **A verdict is read on the cumulative state.** State which challenges the verdict covers — C1 to C[N], not R[N] alone.
2. **No requirement carries a verdict better than the worst verdict of any requirement it builds on.** A FAIL at C4 makes C5, C6 and C7 FAIL, unless clause 3 applies.
3. **A downstream requirement may repair an upstream failure.** Where it does it must: name the requirement it repairs and **the specific failed check it closes**; show the arithmetic on the cumulative state; and carry the verdict of the repaired state. **The upstream verdict is annotated, never overwritten** — forward-only (VA-52) preserves what was recorded at the time.
4. **Clause 3 is not an escape route.** A downstream requirement that makes an upstream failure *less visible* has not repaired it. **The test: would the failed check still fail if run against the cumulative state at the downstream point?** If yes, it is not repaired, and clause 2 governs. A repair that cannot be shown in arithmetic is not a repair.

**Only the verdict on the final cumulative state governs a function gate.** A function gate reads the cumulative verdict at its last challenge — not the average of its requirements, and not the verdict of the last requirement taken alone.

**Executable check on composition (sealed toolchain, 16 September 2026).** Before stating the cumulative verdict, run:

```
python3 .claude/skills/shared/generators/check_verdict_order.py <verdict file or run record>
```

A `REFUSED` result means a verdict exceeds the worst verdict it rests on; the cumulative verdict is then the script's, not the prose's. The regression walk of 16 September found eight such lifts in one run — the script exists because reading did not catch them.

**Registry close check — run before the verdict is stated (27 October 2026).** Every criteria-registry row that this challenge owes is marked in the record's `## Registry close` section: `applied — <where>` or `n/a — <reason>`. Print the block, fill it, then run the check:

```
python3 .scripts/check-registry-close.py --template 6
python3 .scripts/check-registry-close.py <run>/outputs/c6.md
```

A `FAIL` result prints as a diagnostic and does not stop the close (ours, no FIT source). Fill the missing rows before the verdict, not at verification. The 2 October run closed every challenge with registry rows unread and repaired twelve of them at verification; a paragraph did not prevent it.

### Step 6 — classify every item carried out of the challenge (VA-82)

Three kinds, and only two are legitimate.

| Kind | What it is | Requires | Legitimate |
|---|---|---|---|
| **Forward-referenced** | A later challenge owns the question. | The owning requirement, by number, and nothing about how it is solved (VA-80). | Yes |
| **Unmeasured input** | The design is complete and rests on a figure, a capability or a decision nobody holds yet. | An owner · a convergence event · a falsifiable pivot trigger stated with it. | Yes, and only with the trigger |
| **Unowned design defect** | No later challenge owns it, and continuing will not answer it. | A named closing mechanism, recorded in the risk register. | **Yes.** It prints as a warning carried forward (FIT v14 10760). |

An open-items table without kinds lets a failing architecture read as complete. The audit of 2 to 4 September 2026 found ten requirements in a row returned borderline-to-fail and each was recorded as "consciously accepted with conditions"; the same undifferentiated table then appeared in the next venture's own record.

### Step 7 — an independent verification artefact (VA-90; printed, not a cap — RD-121)

The gate above is computed by the run that produced the answer, so it cannot be the only check on it. Run `/ive-fit-verifier-custom` on this requirement and save the artefact to the venture folder. Where the failed check is the role-support check, the closing mechanism VA-87 names is structural separation: a second pass that re-derives from the inputs without reading the first pass's working and reports where it disagrees. State its limit as well — two runs of the same kind of machine over the same material share blind spots, so a published standard sits beside it, not after it. After F1 (R1 to R3), and again after R10, run `/ive-consistency-audit-custom` and `/verify-venture-custom`. **A requirement whose verification artefact does not exist prints "no verification artefact"** beside its readings; this caps nothing (FIT alignment, 24 Nov 2026).

**Forward-only (VA-52).** This rule applies to runs from 4 September 2026. It does not reopen a closed gate on any venture. Where a venture has closed challenges but has not yet opened its next requirement, the verification runs before that next requirement opens — that is not reopening a gate, it is running the check that should have preceded it.


### Section 9 — Status Output

State clearly:
- What was created or updated: CTM (which rows), AOM (which activities, which level), fin-sim (which cost lines, any working capital delta)
- Current FMOS and verdict
- Mark **R6 complete** on the status board once FIT's five steps are done and the staff test holds; print any warnings beside it
- Route to **Design Review 2** (`/ive-fit-verifier-custom`, not a gate), then **FIT R7** customer defection (`/balm-challenge-8-custom`)

### WS1 Feedback Capture *(mandatory — the mode depends on who is in the conversation)*

**Two modes. Decide which applies before routing.**

**Autonomous run — nobody is in the conversation.** This covers any run under the principal's "act without me" delegation, any dispatched background run, and any run inside a workflow. **Write the capture. Do not ask.** Answer the five questions from the run you have just completed and append them to `04-Projects/TMTH_Venture_Studio/Forge/WS1/ws1-feedback-log.md`. This is part of closing the challenge. A challenge closed without it is not closed.

**Interactive run — a person is in the conversation.** Ask first:

> "Quick WS1 capture? (y / skip)"

If **y**, ask the five questions in sequence and append the answers. If **skip**, route immediately — no friction.

**The format is the same in both modes:**

```
---
## R[N] · [venture name] · [date]

**1. Genuine mutations?** Did this challenge produce ≥2 genuine BFF mutations, or did it justify the existing design?

**2. Criteria signal:** Which registry criterion was most useful? Which should have fired but didn't?

**3. Correction needed?** Did the output require significant human correction? [yes/no — if yes, what]

**4. One change:** What would improve this challenge skill?

**5. Verdict:** On the fix this run tested, if any, and on the One change above: `untested` | `helped` | `hurt` | `no observed effect` | `confounded`, and the run that shows it. A One change proposed from this run alone is `untested`. Use `confounded` when one run is all the evidence, or when several changes moved together and no run separates them. Only `helped`, shown by a comparison run of the old and the changed skill on the same venture, marks a fix proven in the regression set (Harness² edit verdicts, adopted 27 October 2026).
```

**Why the autonomous mode is mandatory (added 4 September 2026).** The WS1 objective is defined on autonomous runs. Under the previous wording the step waited for a y/skip answer that nobody could give, so it dropped with no trace. Four runs across two ventures on 2 and 3 September produced no capture at all, and the entries had to be written from the records two days later. The runs that produce the primary data were the runs producing none.


---

## ⛔ VDR completeness contract (added 28 Aug 2026, Tom's ruling — logged VA-73)

The VDR section this challenge produces must contain **every sub-requirement of this skill, labelled SR by SR**, each either completed in full or explicitly marked **OPEN with an owner**. The reference standard for the field set is this skill's own sub-requirement list, in the order this file states it. `[evidence: VA-73]`

**A compressed section is not a completed challenge.** Diagnosis-plus-strategy prose that "covers the ground implicitly" fails this contract, whatever its quality: the sub-requirements are the method's decomposition, and an output that does not show them cannot be checked against them. The logged failure (28 Aug 2026): a full C4–C10 run delivered one diagnosis, one theory citation, one mutation gate and one strategy per challenge — and skipped every named sub-requirement in between. It read complete and was not.

**Rule:** sub-requirements not specified = the challenge is not done. Run `/verify-balm-custom` before declaring any multi-challenge run complete — completeness per sub-requirement is exactly what it checks.
