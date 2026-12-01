---
name: balm-pco-custom
description: IVE Prime Commercial Opportunity session — the upstream prerequisite to all BALM requirements. Determines the broadest credible use case before any segment or product choice is made. Prevents the beachhead trap. Outputs — PCO statement, investment parameters, use case shortlist, financial directionality verdict.
---

> **FIT alignment — 24 November 2026 (Tom: "Yes, fix them all"; "Fit for everything pls").** The PCO follows FIT Screen steps 2 to 4. FIT step 4 "not credible" is the only thing that removes a case. Our own ratios (loss-to-price, the one strike rule, levelling, Value Potential) print only and remove nothing. Source: `06-Resources/IVE/FIT_Startup_snapshot_2026-11-04/landing_page_v14.html`; item 30: `04-Projects/TMTH_Venture_Studio/Forge/WS1/run-verification-standard.md` (content v1.0).
>   1. The "three gates, all must pass before Step 3 opens" at Step 1 are now three printed checks. FIT has no gate there; a check not met prints a warning and the run goes on to Step 3. Confirming the Step 1 parameters before the Step 4 screen stays as a working order.

<!-- RD-111 FIT block -->
> **FIT Startup is the method (Tom, 24 November 2026: "Fit for everything pls"; RD-111).** Run this skill in FIT Startup's order and on FIT's criteria. Where this file and FIT differ, FIT wins: record the difference in the run and tell the Head of R&D.
> - This is FIT's Deconstruct and Screen (Steps 1 to 4). Screen Step 3 estimates the required price; Step 4 judges price credibility against what customers spend today on comparable problems, and selects the PCO with the most room for error. Never lower a number to make a price look credible.
> - **What this skill's price figure is (RD-120, 26 November 2026; `Forge/WS1/pricing-standard.md` section 1a).** The figure Step 3 works out is the **Screen required revenue per customer**. Wherever this skill says "required price" about the Screen, it means that figure. It comes from the investment requirement and an assumed market penetration. It is not a selling price, a willingness-to-pay estimate, a value ceiling or a limit on delivery cost or design. R1 to R9 never read it as one. FIT's modelled required price, solved later at the target return on the designed costs, is a different figure.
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


# BALM PCO — Prime Commercial Opportunity

> **Rule change — 16 September 2026, Head of R&D (RD-025, from MI-020). Object-after: ratifies 18 September 2026 unless Tom objects.** Two changes. (1) One strike rule: a case leaves the PCO when its loss-to-price ratio is below one at base parameters — the ratio bands the criteria registry already carries are the test; the old "own terms = no loss or no workaround" definition is deleted. The workaround limb of the strike was deleted on 24 November 2026 (Tom, 24 November 2026: "Delete this part of our method pls".) (2) Level, then screen: rows the market delivers the same way today are one use case; merge them before the screen and screen the merged case once, at the lowest low-end loss, on the union group. Capacities are never summed. See Step 4. Ruling: `04-Projects/TMTH_Venture_Studio/R_and_D/rd-025-pco-strike-and-levelled-case-2026-09-16.md`.

**Purpose:** Isolate the broadest use case that can most credibly generate the at-scale cash flows needed to pay back all required investment capital at a competitive rate of return — before any segment-specific, product-specific, or requirement-level choices are made.

**When to run:** At the very start of BALM design work — before R1, before R2, before any customer research. The PCO is the scope-setter. Every downstream decision is constrained by the PCO verdict. If the PCO is wrong, the requirements will be solved for the wrong opportunity.

**Output:** A PCO statement — who, the condition they face, and why it has the right financial shape — together with investment parameters, use case shortlist, and a directionality verdict on financial viability.

**Handoff to:** R1 (Circumvent At-scale Cost Bottleneck) — the CLO identification and Workaround Strategy are designed for the PCO, not for a beachhead segment.

---

## ⛔ Literal-execution discipline — no silent inference (read first)

This skill is a method, not a brief to be filled in by the runner. Execute it as written. Do not substitute your own judgement for inputs the user has not supplied. The following are hard rules — they override any instinct to "be helpful" by guessing.

- **Every required input is elicited, sourced, or proposed-and-confirmed — never silently invented.** Investment period, required IRR, at-scale geography, relevant industry, penetration rate, candidate breadth, and any threshold must be either stated by the user, taken verbatim from a cited source in this skill, or **proposed by the runner as an explicitly flagged assumption that the user confirms before it is used** (see Step 1). The runner must never silently infer, default, or invent any of them. "Global", "2.5%", "£100M" — none of these may appear as settled values unless the user said so, a cited source carries them, or the user confirmed the runner's flagged proposal.
- **Method defaults are stated and confirmed, never applied silently.** The defaults are FIT's (FIT Startup Screen, step 3): target IRR 25%, investment period 7 years, net margin 10%, 90% of the return from terminal value. Penetration has no default: FIT sets it per case. The runner states each as "FIT default" and gets confirmation before using it. A default is a proposal, not a fact. The old 2.5% penetration and 8% terminal discount defaults are deleted (Tom, 24 November 2026: "Fix all 8 first please"; "Fit for everything pls").
- **No invented screening thresholds.** The runner must not introduce a revenue, enterprise-value, or "Prime" bar of its own. The Screen required revenue per customer is *derived* from the user-confirmed investment parameters via the Step 4 calculation — it is not a number the runner makes up. The only test that applies is FIT's step 4 price credibility. The loss-to-price ratio and the market-creation margin are printed as diagnostics only (Tom, 24 November 2026: "Fix all 8 first please"; "Fit for everything pls"). The workaround-plausibility gate is deleted (Tom, 24 November 2026: "Delete this part of our method pls".) No other threshold may be introduced. A proposal still marked pending in the feedback log is not a gate; a worst-corner ratio or 1 ÷ S may order the list and never strikes (VA-186, RD-074, 9 November 2026). FIT's choice rule picks the PCO: the broadest case whose required price is most credibly exceeded by the value customers derive, with the most room for error. VA-204 (RD-109, 21 November 2026) only sets the order in which the cases still in the running are researched: key cost removed ÷ cost floor, screen figures cut by the studio's fall factor, sourced key costs first; the `SEARCH ORDER (VA-204)` block is in `/architect-custom`. It orders research. It never strikes and never picks the PCO (Tom, 24 November 2026: "Fix all 8 first please"; "Fit for everything pls").
- **A screen reads the bad end first, and a screen that says a candidate clears is a pass claim (VA-207, RD-114, 24 November 2026).** On 24 November a screen passed a candidate on an assumed 50% share that the source puts at 34–36%. Before a screen says a candidate clears, read the bad end, then central. Write the VA-205 sheet with its `cautious_reading` block (customer return against the group's own low carry today, which is the cheapest route the group itself uses, with cheaper routes it does not use printed as evidence only; margin of safety on cost at the stated at-scale volume, with 1% take-up as a sensitivity line only (RD-115 follow-on); payment cost per charge, one-sided figures as band ends, VAT, exclusions tested on kept sources, published figures current, and each input's flip value). Then run `python3 .claude/skills/architect-custom/scripts/check_reading_inputs.py <sheet>`. If an input inside its flip has no source, the screen reads "provisional: source [input] first". It does not read "clears". This strikes nothing and changes no bar.
- **The runner does not select the PCO.** It presents the completed Step 4 grid and the user selects in Step 5. The runner may recommend a use case with reasoning, but the selection is the user's. Do not declare "X is the PCO" on the user's behalf.
- **Every estimated or placeholder number is visibly flagged as unvalidated.** House rule: flag invented stats visibly. Mark any figure that is an estimate, assumption, or placeholder — for example with `⚠ UNVALIDATED` or red — so the user can systematically replace it. Never present an assumed number as if it were established.
- **If a required input is missing, propose it and stop for confirmation.** Do not proceed on an *unconfirmed* value. The runner drafts a best proposal with its basis, flags it `⚠ ASSUMED`, and waits. A missing investment parameter or penetration rate is a hard stop on *proceeding* — it is not a hard stop on *proposing*.

This discipline sits alongside — and does not replace — the **Path A / B / C routing** (Step 2) and the **Path B contamination guard** (Step 2). Those remain in force at every step. The contamination guard forbids importing a *solution*; this section forbids inventing an *input* or a *decision*. Both apply.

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

**→ This skill: PCO — Prime Commercial Opportunity** (entry point; runs before R1, R2, R3, and all downstream requirements)

**Design principle — architect for at-scale, not for launch.** Every requirement is designed for the venture operating at the scale required to pay back all investment capital at a competitive rate of return. Early-stage operational constraints (team size, regulatory budget, portfolio volume) are sequencing problems, not architecture problems. Do not let launch-phase limitations constrain the design. A cost that seems large at 50 units is often trivial against the same cost at 50,000 units.

---

## Why the PCO comes first — the beachhead trap

Most ventures begin with a beachhead market: a segment where the founder has existing contacts or domain familiarity. The logic is pragmatic — faster access, lower cost of early sales.

The problem is structural. Early adopters from a beachhead are rarely representative of the broader market. The venture optimises for them, embeds assumptions built for them, and finds itself unable to cross to the wider market it needs to sustain at-scale economics. This is Moore's chasm — not a distribution failure but an architectural one.

The PCO process is the antidote. It defines the broadest credible market before any segment-specific choices are made.

**The financial rationale:** by eliminating otherwise avoidable pivots, a rigorous PCO reduces the cash-out required and increases the probability of commercial success — both of which improve the venture's expected net present value.

**The discipline:** do not bound both sides of the equation simultaneously. Do not choose the type of problem you are solving and the type of solution you are offering before evaluating whether the combination can generate at-scale returns. The solution space stays open until the commercial logic of the problem space is established.

---

## IVE framework source

Simanis, E., Samani, S., Burnett, P., & Stuart, J. (2021). *Introduction to the Integrated Venture Engine.* IVE Programme Materials. Cornell SC Johnson College of Business.

Extended with: The Intrapreneur Lab, "From Social Problem to Market Opportunity," Intrapreneur Lab, November 2021. IVE Venture Training Studio, Half-Solved + Cornell MCL, July 2025.

**IVE's Design Principle 01:** "Isolate the Prime Commercial Opportunity — reduce venture search space to the broad use case that can most credibly generate at-scale revenues to pay back all required investment capital at a competitive rate of return. Scope before depth."

---

## PCO Definition

> "The broadest possible use case for a core functionality OR the broadest possible impact case for a pervasive societal problem that can most credibly generate the at-scale cash flows needed to pay back all required investment capital at a competitive rate of return."

---

## Choose the biggest PCO possible — breadth is the default

The PCO is a **scope-setter for field research, not a segment commitment.** Its job is to make sure infield research covers the widest credible set of use cases, so the *most likely* one is discovered on evidence rather than assumed up front. Narrowing to a single use case at this stage re-introduces the beachhead trap the PCO exists to prevent.

So the default is **maximum breadth**: select the broadest credible combination of use cases that survives the directionality screen — not the single highest-scoring one. **Combine compatible cases rather than choosing between them.** When in doubt, include.

**Keep the PCO wide (Tom, 26 November 2026: "No - need to keep PCO wider. You keep limiting and its leading to issues … Give feedback on this to the PCO skill").** He said it when the runner took a PCO of five cases (trade between strangers) and recommended running challenge one on one of them.
- Do not narrow a PCO to one of its cases: not in the PCO statement, not in a recommendation, not at challenge one's entry and not at its first sub-requirement.
- Where the cases share a condition and the way it is put right today, they are one broad case. Challenge one runs on all of it.
- Where the cases differ in some detail, print the difference and carry it into the design as a risk. The difference is not a reason to drop a case.
- A small group, a low price or weaker evidence for one case marks that case. It does not remove it. Under FIT only a price read as "not credible", with the reason, removes a case.
- Picking who pays first is challenge two's work, through the key monetizable cost.

**Which cases combine (RD-023 follow-on, 16 September 2026; levelling prints only since the FIT alignment of 24 November 2026).** Two cases clearly combine when the market delivers both the same way today. To check, broaden the case until the next-broader case would be delivered a different way today, and record that case and the difference. The record informs the user's choice. It cuts no case from the PCO.

**Why breadth here is not speculative — the KMC backstop.** Breadth at PCO does not commit the venture to serving everyone. R2 (Eliminate Customers' Value Bottleneck) isolates the **Key Monetizable Cost (KMC)** — and in doing so selects only the customers who actually carry a monetizable cost large enough to pay for. The real customer-qualification happens at R2, downstream and on evidence. A broad PCO simply guarantees R2 has the full population to qualify *from*; it pre-commits to none of them.

The directionality screen (Step 4) therefore does **one job only**: exclude the *obviously* unviable. Everything that clears that low bar stays in the PCO. Do not use the screen to rank-and-pick a winner; use it to drop the dead and keep the rest. (Canon anchor: mandatory criteria eliminate an option and do not rank it; a bounding estimate is fit for a screen and unfit for a ranking — NASA SE Handbook Rev 1 §6.8.1.2 p.199, §6.4.2.3 p.147.)

**The one strike rule (RD-025, 16 September 2026) — superseded as a gate by the FIT alignment in Step 4 (Tom, 24 November 2026). It is now a diagnostic. Under FIT a case leaves only when its price is "not credible", with the reason.** A use case is excluded from the PCO **only on its own terms**, and its own terms are the Step 4 test: at base parameters its loss-to-price ratio is below one. Nothing else strikes a case — never that another case looks bigger, cleaner, or better-fitted to the architect's channel. Channel fit and relative attractiveness are R2-and-later judgements, made on evidence; they are not PCO-stage exclusions. A case with no monetizable loss has a ratio of zero and is struck by the same rule; do not treat "no loss" as a separate or a narrower definition of failure.

---

## Step-by-step process

### Step 1 — Define investment parameters

Before evaluating any use case, set the financial parameters that define what "credibly generates at-scale cash flows" means for this venture. These parameters bound the search.

**Propose-and-confirm is the standing mode (Tom's instruction, 27 Aug 2026).** The runner does **not** ask for these four cold. It drafts all four as explicit proposals — each with its basis and each flagged `⚠ ASSUMED` — and presents them as one confirm-or-override block. The user confirms, edits, or replaces. Only confirmed values may be used in the Step 4 screen.

**Why the mode changed:** the failure this rule guards against is a runner *silently* inventing parameters, so the required-price line rests on numbers the user never saw. Proposal-with-confirmation removes that risk while removing the friction of a cold interrogation. It is the same pattern FIT applies to its own defaults: a default is a proposal, not a fact.

Draft and present all four:

- **Investment period:** start date to target scale date (the window in which the venture must demonstrate viability) — runner proposes from the venture's context, user confirms
- **Required IRR:** the rate of return the venture must clear. **It is a requirement imposed by whoever allocates the capital — the CFO, the CEO, the investment committee, or the fund's LPs — not a target the venture sets for itself.** The runner proposes a figure; the authoritative number comes from the capital allocator. Record who set it, or record that the figure is the runner's proposal standing in for them. Runner proposes with the **basis named** — see the note below — and the user confirms.

  **Naming the basis is mandatory, because the two common bases differ by roughly a factor of two and neither is the default.**
  - *Venture-fund basis (often 25–40%).* This is **portfolio-loss-adjusted**, not a judgement about the risk of the venture in front of you. A fund returning ~20–25% net to LPs, where most investments return close to nothing and fees plus carry drag gross to net by a third or more, must underwrite each deal at a rate that carries the failures beside it. Applying this to a single corporate project double-counts a loss rate that is not present.
  - *Corporate-parent basis (often lower).* One project does not have to pay for nine dead ones. The capital is cheaper at source — retained earnings, no illiquidity premium, no carry layer. And part of the risk the fund basis prices is already retired: existing distribution, brand, customer base and permissions.

  **⚠ Do not conclude from the above that the corporate rate is low. Capital rationing usually pushes it back up, and often to venture-fund levels.** The cheap-capital argument holds only where capital is freely deployable. Where capital is **scarce** — a regulated balance sheet, a fixed investment envelope, a competing project queue — the correct hurdle is not the cost of capital but the **return on the marginal displaced alternative**. Three forms of it, in rising order of bite:
  - *The core business.* Capital into the venture is capital not deployed into an existing book that already earns a known return at materially lower risk. The venture must beat it **plus** a premium for the risk difference.
  - *Distribution to shareholders.* Dividends and buybacks are always available at near-zero execution risk.
  - *Buyback below book (the sharpest case).* Where the parent trades below tangible book value, a buyback retires book value for less than its worth and is immediately accretive — an alternative with a very high implied return and almost no delivery risk. A venture must clear that. Record this as a mechanism; do not assert any specific company's trading multiple without a source.

  **The two bases therefore often converge on similar numbers for opposite reasons** — the fund's rate pricing portfolio failure, the constrained corporate's rate pricing scarce capital. **Treat "corporate therefore lower" as a defect, not a default.** The runner's obligation is to name which force dominates for *this* allocator — cheap capital and retired risk pulling down, capital rationing and foregone alternatives pushing up — and to say which way the balance falls and why.

  **Always carry a sensitivity.** Where the plausible range spans materially different rates, run the screen at the base rate and at least one higher rate, and report **which verdicts move**. A single rate presented as settled is a FAIL. Where the capital allocator's actual internal hurdle is known but confidential, do not record it — note that a confidential figure governs and run the screen on the proposed rate.
- **At-scale geography:** the market where at-scale operations are defined — not the pilot geography, the full scale. Runner proposes from the venture's context; it must never reach for "Global" as a reflex — user confirms
- **Relevant industry:** the industry classification this venture lands in (determines comparables and cost structure analogies) — runner proposes, user confirms

These are not aspirational — they are the screening criteria against which use cases are evaluated in Step 4.

**How to present the proposals (required form):**

| # | Parameter | Proposed value | Basis for the proposal | Status |
|---|---|---|---|---|
| 1 | Investment period | [value] `⚠ ASSUMED` | [why this, in one line] | confirm / override |
| 2 | Required IRR | [value] `⚠ ASSUMED` | [which hurdle basis, named — venture-fund or corporate-parent; state the counter-argument] | confirm / override · **who sets it:** [CFO / CEO / IC / LPs / runner proposal standing in] |
| 3 | At-scale geography | [value] `⚠ ASSUMED` | [why this scope] | confirm / override |
| 4 | Relevant industry | [value] `⚠ ASSUMED` | [why this classification] | confirm / override |

State plainly which of the four most changes the Step 4 verdict, so the user knows where to spend their attention. A user reply of "confirmed" or "yes" against the block confirms all four as drafted.

**Quality gate:** All four parameters must be **confirmed by the user** before the Step 4 screen runs. Proposing is not confirming. If the user has not responded to the proposal block, stop — do not run the screen on unconfirmed values, and never present a computed required-price line derived from them as if it were settled.

---

### Step 2 — Path routing (critical)

**Before proceeding, determine which path applies:**

| Path | Starting point | Sequence |
|------|---------------|----------|
| **Path A — Technology venture** | A novel technology or capability to commercialise | 2a (core functionality) → 2b (optional) → 2c (architect's lens) → 3 (use cases) → 4 (evaluate) → PCO → R1 |
| **Path B — Social problem venture** | A societal problem or SDG with no existing commercial solution | 2b (right-size problem) → 2c (architect's lens) → 3 (impact cases) → 4 (evaluate) → PCO → **conventional model mapping → CLO identification → then** 2a (core functionality) |
| **Path C — Incumbent venture** (RD-023, canon 16 Sep 2026; not a FIT route — runs as FIT's use case route, 24 Nov 2026) | One line of one company, named by an insider who knows what it sells, to whom, at what price, and who cannot buy | 2d (level the line) → 2c (the insider's lens) → 4 (two presence lines) → PCO → **conventional model mapping → CLO identification → then** 2a (core functionality) → R1 |

**Why the paths differ:**

For Path A, the core functionality is the known starting point. Use cases are applications of it. Core functionality is described first because it is what you have.

For Path B, the core functionality does not yet exist — it will be *derived* from the workaround that circumvents the CLO. Describing it before the CLO is identified is the contamination error: it imports a known solution from somewhere else (another venture, an existing industry) and retrofits it onto the problem. The core functionality for a Path B venture can only be stated after you know what Critical Limiting Operation you are working around.

**Path B contamination guard — enforce at every step until CLO is identified:**

> At no point before the CLO is identified should you describe, name, or reference:
> — what the venture's product will do
> — how the venture will solve the problem
> — any analogy to an existing venture, whether a published case or a venture this studio has already designed
> — any technology or mechanism you have in mind
>
> Analogues are permitted — and encouraged — during workaround design in R1. They are not permitted at PCO stage. A critical limiting operation identified by analogy — "it is like the one on that other venture" — rather than by first-principles analysis of the conventional model is a contaminated one.

If you notice yourself describing a solution at PCO stage during a Path B session: stop, discard the solution framing, and return to the problem.

**Path C — Incumbent venture (RD-023, ruled 14 Sep 2026, canon 16 Sep 2026).**

**FIT alignment (Tom, 24 November 2026: "Fix all 8 first please"; "Fit for everything pls").** FIT has two routes: use case and impact case. Path C is not a third route. Run it as FIT's use case route. The job the line does is the core functionality. The line's price, volume and buyers are evidence for FIT step 4 (what the group spends today), not a pass. FIT's step 2 brainstorm, step 3 required price and step 4 grid all run.

**Why Path C differs.** The line is a product in a market. It bounds both sides. The method's response to a bounded arrival is to strip it back to the job it does (Simanis, Manuel et al. 2024, p.12). Path C is that stripping-back with the line as the input. The core functionality is derived after the CLO, as on Path B. The conventional business form factor is how the market delivers the job today, of which the insider's line is the instance.

**Named-business entry ("I want to disrupt X", Tom, 22 September 2026).** When the user names the business to disrupt, this skill is not run as a conversation. The run writes the Path C frame itself from public sources — the line, Step 2d, the two presence lines, the mode (default 3) — each figure red until sourced, records it in the VDR's PCO block as "derived from the named business", and hands the business to challenge one as Sub-requirement 1. See `architect-custom` Step 0.

**Step 2d — Level the line (Path C only).** State the job the line does for the buyer, in the buyer's terms. Broaden it. Stop at the point where the next broader case would be delivered a different way today. Record three things: the job as the insider states it · the levelled case · the next-broader case and the difference in delivery that excludes it. A record with no next-broader case named has not levelled. One conventional form has one CLO; the levelling stops where the form would change.

**Typicality check.** State whether the company delivers the line the way the market does. Where it differs, the market's default is the conventional form and the difference is recorded. A company that is itself an innovator on the line does not supply the conventional form.

**Cost-target mode (RD-024, 16 Sep 2026).** The cost target has three modes: **1 · reach a group** · **2 · cut by a number** · **3 · just show me**. Name the mode at the frame. The excluded population is required in mode 1 only; in modes 2 and 3 it is reported as a by-product of the new floor, flagged `⚠ UNVALIDATED`. In mode 2 the output carries the line "the target is the user's; it is not a market claim". In mode 3 the scale is the incumbent's current volume. In mode 2 the incumbent's volume is the floor of the scale: judge the target there, and report the volume at which it clears at every corner (RD-024 (c), amended 16 Sep 2026). **Mode 3 carries two more fields at the frame (VA-159, RD-039 (Head of R&D, 21 Sep 2026, object-after 23 Sep 12:30)):** *the incumbent's roadmap form* — what the incumbent has announced, piloted or built toward on this line, with source, red until sourced. R1's verdict then prints a *same-shape comparison line*: the new form's negative corner against the conventional form's, in one unit, which is worse and by how much. The binding-gate margin is the headline; the financial margin of safety sits beside it. In mode 3 the same-shape line is the finding. All-worst margins print beside it and do not decide, so RD-024's "reported, not gating" holds for that reading (VA-179, amended 6 Nov 2026 by the TMTH Chief of Staff under Tom's "U decide"; Head of R&D, RD-061).

**Population, in two parts.** Current buyers: a fact, with the count and the source. The population the conventional form excludes: researched, flagged `⚠ UNVALIDATED`, with the reason for exclusion stated — price, eligibility, access, or another named reason. In mode 1, R1's question is defined for the excluded population, and a run whose population is current buyers alone has not named its target and returns to the frame.

**Evidence on willingness to pay, by population.** The incumbent's price is a fact about current buyers and is a lower bound on what they will pay. Where the excluded population is excluded by price, it is an upper bound on what they pay for that offer. It limits nothing about a new design. Where they are excluded for another reason, it is not a bound. Label every such figure with the population it belongs to. Never carry the incumbent's price across to the excluded population.

**Scale target.** The incumbent's scale is the floor of the scale target, never the target. The target is the levelled population at a confirmed penetration rate.

**Step 4 on Path C.** Run FIT's step 3 and step 4 as on any use case. The line is paid for at scale: record its price, volume and source as comparable spend for FIT step 4. That evidence does not replace the required price (24 November 2026). FIT's six-lens brainstorm runs on the levelled job. Where several lines are researched, each is a separate Path C entry; two lines that level to the same case are one case.

**Research firewall on Path C.** The incumbent's delivery is the diagnosis object and may be described in full. The firewall forbids, before the CLO: any statement of the venture as a variant of the incumbent's line — cheaper, digital, automated, or otherwise. "More efficient than the incumbent" is not a solution to R1. The incumbent is the baseline, never an analogue.

**Entry object.** One line of one company. An industry is a category and R1 refuses it. A company is a set of lines. **Where the user names a company and not a line, default to the company's core business and record that you did (RD-026, ruled by Tom 16 September 2026).** The test, in order: (1) the line that earns the largest share of the company's revenue on its latest public record — record the share and the source; (2) where the split is not public, the line the company names first when it describes itself on its own public record — record the wording and the source; (3) where neither settles it, stop and ask; do not guess. The record carries the line chosen · the rule that chose it with the source · the other lines identified and declined · the sentence "the default is the user's to override; the run has not judged the other lines." The typicality check then runs on the chosen line as RD-023 rules. Ruling: `04-Projects/TMTH_Venture_Studio/R_and_D/rd-026-core-business-default-2026-09-16.md`.

Ruling and reasoning: `04-Projects/TMTH_Venture_Studio/R_and_D/rd-023-incumbent-entry-path-2026-09-14.md`.

---

### Step 2a — Abstract the core functionality (Path A only — or Path B after CLO is identified)

**For Path A ventures:** complete this step now, before Step 2b and Step 3.

**For Path B ventures:** skip this step entirely until after the PCO is selected, the conventional model is mapped, and the CLO is identified. Return here at that point and state the core functionality as a description of what the workaround does at the most abstract level — derived from the CLO analysis, not imported from elsewhere.

Describe what the venture's technology or capability does and how it does it at the most abstract level — stripped of any specific application or customer context.

**Format:** What it does (output) + How it does it (mechanism), at the most basic level.

**The heuristic — it is the product's core competence.** Source deck, slide 22: *"Core Functionality is what your product does and how it does it at the most abstract level. It's like the 'core competence' of your product."* If the sentence does not read as a competence the venture holds, it is not a core functionality yet.

#### Abstract means customer-free, NOT vague — the most common failure

"Most abstract level" strips the **customer and the application**. It does **not** strip magnitude or physical mechanism. The canonical teaching example keeps both, and the short form below lost them:

| | Kite Mill — as taught (source deck, slide 23) |
|---|---|
| **What it does** | Generates **70 kilowatts** of consistent energy — about **70 homes'** worth |
| **How it does it** | By capturing high-altitude wind currents with a mobile airborne kite **the size of a truck** |

**Concreteness test, apply before the quality gate below:** could a reader draw the thing, and say how much of what it produces? A statement with no unit, no quantity and no physical mechanism has not been abstracted — it has been emptied. Rewrite until both halves carry something a reader could check.

A statement that fails this test will still pass the customer-free gate, which is why the gate alone is not sufficient. Run both.

#### The test the abstraction exists for — the Product Opportunity Map

The core functionality is defined *on* a map (source deck, slide 7), and the map is the reason for abstracting at all.

- **Quantity axis — global social strata:** Global Elite → Global Mainstream → Global Masses
- **Quality axis — customer alternatives:** High Competing → Poor Substitute → None
- **Three zones:** Served Markets (value impact) · Underserved Markets (leapfrog impact) · Unimagined Markets (transformative impact)

**Map test:** read the drafted core functionality and ask which zones it could credibly serve. If it can only land in Served Markets against high competing alternatives, it has not been abstracted. It is a description of a product in a market that already exists. Every use case generated from it will then be an application of that constraint. Strip further and re-run.

An abstraction is finished when it reopens the whole map, not when it sounds general.

#### Bound one side of the equation, never both

Source deck, slides 18–19. The venture bounds one side only. **Either** the kind of solution — a core functionality to commercialise. **Or** the kind of problem — a pervasive societal issue. The other side stays free to search. Bounding both leaves no search space, and is the same defect the Path A / Path B routing above exists to prevent.

**Examples — all three are published cases. No studio venture appears here, by rule (`[evidence: VA-BS1]`).**

| Venture | Core Functionality | Path |
|---------|-------------------|------|
| Grameen Bank | Growth capital through debt — via peer-group accountability rather than individual credit assessment | B — derived from CLO workaround |
| Kite Mill | Generates 70 kilowatts of consistent energy, about 70 homes' worth — by capturing high-altitude wind currents with a mobile airborne kite the size of a truck | A — technology first |
| Ford Model T | Personal mechanical transport — via assembly-line manufacture at mass-market cost | A — technology first |

**Quality gate:** The core functionality description must be usable without knowing anything about the customer. If it contains words like "for landlord disputes" or "for SMEs," it has already been constrained. Strip all customer context — the functionality stands alone.

**Three checks, printed before Step 3 (FIT alignment, 24 November 2026 — checks, not gates):** customer-free (above) · concrete (unit, quantity, physical mechanism) · map-reopening (not confined to Served Markets). FIT Screen step 1 asks for the core functionality as a mechanism, free of the product and the customer (FIT v14 ~1856, ~13435). FIT sets no gate here, and the TIL source above is not FIT. So the runner prints each check as met or not met, fixes what it can in the draft, and goes on to Step 3. A check not met prints as `WARNING — carried to Step 3` and stays visible on the use cases it generates. Working order only: confirm the Step 1 parameters before the Step 4 screen runs.

**Source for this section:** The Intrapreneur Lab, "From Social Problem to Market Opportunity", November 2021 — TIL Ventures. Slides 7 (the map), 18–19 (bound one side), 22 (the analogy), 23 (Kite Mill in full).

---

### Step 2b — Right-size the pervasive societal problem

Identify the persistent negative social or environmental condition that the venture could plausibly address. Then deliberately broaden it.

**Format:** Conditions → Effect

**The right-sizing move:** most founders start with a narrowly defined problem ("landlord disputes in England"). The PCO exercise requires deliberately broadening the category of person and/or problem to increase the scope of the opportunity — before evaluating which sub-problem has the right commercial shape.

**Examples of right-sizing:**

| Starting point (too narrow) | Right-sized version |
|-----------------------------|---------------------|
| "People in landlord deposit disputes" | "People facing civil disputes where the cost of resolution exceeds the value of the problem" |
| "Farmers who can't afford fertilizer" | "Agricultural producers unable to convert productive capacity into revenue due to financing constraints" |
| "Unbanked people who need small loans" | "People in informal economies who lack access to formal financial instruments" |

**Why this matters:** the right-sized problem is the correct starting point for use case generation. Use cases that only fit the narrow version will produce a venture optimised for the beachhead. Use cases generated from the broader problem may reveal higher-value entry points that the narrow definition would have excluded.

**Quality gate:** the right-sized problem must still be specific enough to generate observable market conditions — not "inequality" or "poverty." If it cannot be used to generate concrete use cases in Step 3, broaden or refocus.

---

### Step 2c — Establish the architect's lens (industry / expertise) — REQUIRED INPUT

The **industry-relevant causes and consequences** in Step 3 cannot be generated generically — they are generated through the lens of *who is doing the architecting*. This is a Simanis requirement: the industry-relevant impact cases come from the **intersection of the societal problem (2b) and the architect's industry or expertise**. Without this lens, Step 3's industry-related rows are guesswork.

Capture the lens according to who is architecting (**required — elicit from the user, do not infer**):

- **If a business is architecting** → the nature of the business: its industry/sector, core capabilities, assets, distribution, and where it already operates. The industry-relevant causes/consequences are generated from *this industry's* model.
- **If an individual entrepreneur is architecting** → their **knowledge, interests, and "genius"**: the domains they understand deeply, where their unfair advantage / zone of genius lies, and what they are drawn to. The industry-relevant cases are generated from *this person's* expertise.

**Why it matters:** two architects facing the same societal problem will (correctly) surface different viable impact cases, because their industry/expertise makes different causes and consequences tractable. The PCO is not the best impact case in the abstract — it is the best one *this architect can credibly create a market for*.

**Quality gate:** the lens must be specific enough to generate industry-relevant causes/consequences in Step 3. "I want to help people" is not a lens; "20 years in mobile-payments infrastructure" or "deep expertise in early-childhood pedagogy" is.

**Propose-and-confirm applies here too (27 Aug 2026), for the same reason as Step 1.** Where the architect is a known business or a person the runner has context on, the runner **drafts the lens** — assets, capabilities, distribution, permissions, and the credibility constraints that come with them — flags it `⚠ ASSUMED`, and presents it for confirmation alongside the Step 1 block. Do not interrogate the user for a lens the runner can already draft. But do not generate industry-relevant cases on an unconfirmed lens either: a wrong lens produces a wrong shortlist, and the error is invisible downstream because the cases will look plausible. Draft it, flag it, get the nod, then generate. Path A's core functionality already encodes a lens, so this step is lighter there; it is most load-bearing for Path B. Capture it on both paths.

---

### Step 3 — Define and research use cases

Use cases are broad applications of the core functionality (from 2a), or industry-relevant causes/consequences of the societal problem (from 2b, **lensed through the architect's industry/expertise from 2c**), common to a group of people or organisations.

**Critical distinction:** use cases are not customer segments. Two people in the same demographic segment may have different use cases; two people in different segments may share one. Use case thinking keeps the analysis at the level of the job to be done, not the identity of the customer.

**Each use case provides:** either different core value for the user, or different enabling context (institutional, geographic, regulatory) that affects viability.

Generate use cases from both 2a and 2b:

**From Core Functionality (2a) — Use Cases:**

| Question | Format |
|----------|--------|
| Who else needs this functionality? | Group + their version of the job |
| What contexts make this functionality most valuable? | Context + why it amplifies value |
| What enabling conditions (regulation, infrastructure, institutions) create a window? | Condition + opportunity it creates |

**From Societal Problem (2b) — Impact Opportunities:**

| Type | What to generate |
|------|-----------------|
| Societal causes | Conditions directly producing the issue |
| Societal consequences | Harm that results from the issue not being resolved |
| Industry-related causes | Features of **the architect's industry/expertise (2c)** whose model produces or intersects the issue |
| Industry-related consequences | Market failures in **the architect's industry/expertise (2c)** that result — the impact cases *this* architect can credibly address |

**Generate cases by FIT's step 2, in two moves (Tom, 24 November 2026: "Fix all 8 first please"; "Fit for everything pls").** Source: FIT Startup Screen, step 2.

1. **Brainstorm granular instances, one lens at a time.** Six lenses: B2C, B2B and B2G, and low, middle and high income. For a use case, ask for each key attribute who relies on it and where the consequences of not having it run high. For an impact case, ask which specific groups bear a knock-on effect of one of the key consequences, and what it means at the other levels (B2B, B2G). Nothing is too small. The tables above are prompts for this move.
2. **Synthesise in the grid.** Join instances that are the same activity with the same core value, bringing customer type and income together. State each case as [group of actors] + [activity]. Check each: does it name a group and an activity? Is it free of "needing", "wanting" and comparisons? Could two entries become one? If one industry's count would size it, it names an industry, not a use case.

There is no minimum count. Merging by delivery route ("levelling") is not FIT's synthesis and is a diagnostic only.

#### Assess number and importance as you generate

Source deck, slides 16, 17 and 29. The taught sequence is: define the core functionality or the societal issue → brainstorm use cases → **assess number and importance** → choose. The assessment belongs at generation, not after it. A use case recorded without its size and its importance cannot be screened in Step 4 without going back to the field.

Two questions promote a use case toward Prime:

| Question | What "high" looks like |
|---|---|
| **How many?** | A big number of people or organisations share this job |
| **How important?** | The job is mission-critical to them, not a mild inconvenience |

Where both are high, four things rise. These four are what the Step 4 screen is actually measuring:

| Driver | What it means |
|---|---|
| Unit sale potential | What one customer will buy |
| Number of people impacted | The reach available to the venture |
| Willingness to pay, and the price point available | Evidence for the price credibility check on the Screen figure |
| Change in the current customer experience | How far the outcome sits from what they live with today |

**Capture both answers against every use case as you generate it.** Mark each `⚠ UNVALIDATED` unless a source is named.

**These size a use case. They never exclude one.** The source deck's fourth step reads "choose the one with the best profile". This method departs from that on purpose — see the breadth default above. Number and importance set how big a case is, and the order in which cases get researched. A case leaves the PCO only when FIT step 4 reads its price as not credible, with the reason written.

**Draw each row at the level of a use case, not a segment.** IVE's definition: a use case is the broadest application of the core functionality that shares the same core value; a segment is a subset of people within it. FIT's synthesis joins instances that are the same activity with the same core value. Drawing them as separate rows and screening each alone is the beachhead trap arriving through the arithmetic: each segment is asked to carry the whole venture by itself.

---

### Step 4 — Estimate and evaluate

Convert the investment parameters from Step 1 into a financial screen. Test each use case against it.

> **FIT Startup alignment — governs this step (Tom, 24 November 2026: "can you make sure the PCO process matches the fit start-up process pls?"; "Fit for everything pls").** Source: FIT Startup Screen, steps 3 and 4 (`06-Resources/IVE/FIT_Startup_snapshot_2026-11-04/landing_page_v14.html`). Where this step and FIT differ, FIT wins.
>
> - **FIT step 3 — Screen required revenue per customer (FIT calls it the required price).** Shared inputs: target IRR (FIT default 25%), investment period (7 years), net margin (10%), % of IRR from terminal value (90%), and the relevant geography. Per case: investment (low and high), at-scale customer base and net penetration. FIT: "Required revenue = (Investment × (1+IRR)^period) × terminal value % × discount rate ÷ net profit margin. Required price = required revenue ÷ at-scale customer base." That quoted figure is the Screen figure; it screens cases and does nothing else. Penetration is set per case, not as one default. "Never lower a number to make a price look credible."
> - **FIT step 4 — evaluate and select.** For each case record: urgency (mission critical, moderately important or nice to have), what the group spends today on issues of comparable urgency, price credibility (credible, possible stretch or not credible), notes, and which key attributes or consequences it uses. If urgency cannot be judged, the case names actors without an activity: restate it.
> - **FIT's PCO:** "the broadest use or impact case whose required annual price is most credibly exceeded by the value customers derive — with the most room for error". It is "a weathervane", not precision.
> - **Not FIT, so not a gate at Screen:** the loss-to-price ratio, the one strike rule, levelling and the Value Potential formula. The ratio may be printed beside a case as a diagnostic. It does not strike. A case leaves only when its price credibility is "not credible" with the reason written. The vault's workaround question is deleted (Tom, 24 November 2026: "Delete this part of our method pls".) The workaround is FIT's R1 job, where it must be "structural in the product itself".
> - **The group is sized for the profit goal first.** A screen that prices a narrow candidate at today's price, or sets a unit cost or share of its own, is not this step (Tom, 23 November 2026). Six of eight KR 4.10 designs skipped this step; see `Operations/plan-90/kr410-root-cause-2026-11-24.md`.

**The required-price line is computed from the Step 1 parameters — it is not a number the runner invents, and there is no separate "Prime" or revenue/EV bar.** Do not introduce any threshold beyond FIT's step 4 grid.

**The conversion — FIT step 3 only (Tom, 24 November 2026: "Fix all 8 first please"; "Fit for everything pls").** This is the only required-price formula at Screen.

- Required revenue = (Investment × (1 + IRR)^period) × terminal value % × discount rate ÷ net profit margin.
- Screen required revenue per customer = required revenue ÷ at-scale customer base (the case's group at its own net penetration).
- Investment is what it takes to get the venture off the ground (FIT), low and high, per case. A ruling of £0 external cash does not make investment zero: investment is what it costs to get off the ground, whoever pays.
- Then FIT step 4: is that price credible? Judge urgency and what the group spends today on issues of comparable urgency. The customer's loss is evidence for this judgement. It is not the test.

**Retired at Screen (Tom, 24 November 2026: "Fix all 8 first please"; "Fit for everything pls").** The old four-line conversion is not FIT's step 3 and is deleted from this step: VA-166 (objective cash flow in place of capital) and VA-167 (required revenue from cost lines, with no margin default and no terminal value). VA-167's cost-line build belongs at R1 and Simulate, where cost lines exist. The old line 4, "compare against the monetizable size of customer loss", is replaced by FIT step 4 above. VA-168 below is about cash forms from C6 and is unchanged.

*VA-168 (Head of R&D, 21 September 2026, object-after 23 September 17:00 BST): where the principal has ruled required capital at £0 of external cash, the base form from C6 onward is the one where the customer funds the operating cost at the point of commitment. The capital-consuming form is kept beside it as a comparison form. Every record from R6 onward, and the VDR, carries one cash table per form: earliest month cash enters the venture, earliest month cash can lawfully reach the principal, required capital at peak, who supplies it. The run chooses neither form. That choice is the principal's.*

**Every ratio or figure used here is either user-supplied, taken verbatim from a cited source, or flagged as unvalidated.** Penetration rate, importance multiplier, group size, customer loss — if any is an estimate, mark it `⚠ UNVALIDATED` so the user can replace it. If a needed input is missing, propose it flagged `⚠ ASSUMED` and stop for confirmation rather than proceed on it unconfirmed.

**This is a directionality test, not a precision exercise.** The question is: does this use case have the right shape? Is the Screen required revenue per customer credible, given urgency and what the group spends today (FIT step 4)? The answer is directional — it screens out use cases that are obviously too small and identifies those worth detailed design work. It does **not** select the winner — that is the user's call in Step 5.

**Value Potential formula (from IVE):**

`Value Potential = [ Group Size × Penetration Rate ] × Importance Multiplier`

The bracket is in the source (slide 30). Penetration is applied to the group first; importance multiplies the result.

Where Importance Multiplier answers: how mission-critical is this to the customer? A problem that, if unsolved, has severe consequences scores high. A problem that produces mild inconvenience scores low.

**What the multiplier is standing for.** Importance is not a taste judgement. It is the four drivers named in Step 3. Unit sale potential. People impacted. Willingness to pay and the price point available. The change from the customer's current experience. Score the multiplier by asking which of those four move, and by how much. State the reasoning in one line beside the number, or the figure is unauditable.

Penetration Rate here follows the same rule as in the conversion above — user-supplied or a clearly-labelled, user-confirmed method default. Group Size and Importance Multiplier are estimates: flag them `⚠ UNVALIDATED` unless drawn from a cited source.

**Level, then screen (RD-025, 16 September 2026).** Before any ratio is computed, merge the rows the market delivers the same way today into one levelled case (the test is the levelling stopping rule above: broaden until the next-broader case would be delivered a different way, and record the case excluded and the delivery difference). Membership is decided on delivery evidence, and it is decided before the arithmetic. Then screen each levelled case once, as one case:

- **Group** = the union of the merged rows' groups. A row whose group is a subset of another's adds nothing. Where the overlap between two rows cannot be established, do not add the smaller row; record the omission with a `⚠ UNVALIDATED` flag.
- **Loss** = the lowest low-end displaced cost among the merged rows. An asserted band has no interior a verdict can rest on; the screen uses the edge that cannot flatter. For a levelled case that edge is the lowest of its rows' low ends.
- **Screen required revenue per customer** = required revenue ÷ (group × penetration rate), on the merged group.
- **Ratio and verdict** = the strike rule below, applied to the case.
- **Per-row ratios at the levelled price** are reported for diagnosis only. A segment inside a levelled case is not struck on its own ratio.
- **Spread** = highest ÷ lowest low-end displaced cost among the merged rows, reported beside the case. A wide spread is a signal that the levelling may be wrong: state the delivery evidence that keeps the rows in one form, or partition on a delivery difference.

**What this forbids.** Do not sum revenue or "capacity" across rows: a sum assumes each row is charged its own price, which is a pricing decision this stage may not take, and a quantity that carries its own pass mark cannot be tested against a band. After membership is fixed, no row is added to raise the group, no row is dropped to raise the lowest loss, and no partition is made on the number. A partition is made on a difference in delivery and is recorded with the next-broader case excluded. Cutting a band where it passes and calling the cut a case is the failure this rule exists to stop. (Canon anchor: fix the selection rule before the measurement, to stop the matrix being gamed — NASA SE Handbook Rev 1 §6.8.1.2 p.200, §6.8.2.2 p.206.)

*The text from here to the output block is the earlier vault rule. Under the FIT alignment above it is a diagnostic only: run FIT's step 4 grid for the verdict, and print the ratio and the two questions beside it if useful. Nothing below strikes a case.*

**Evaluate each levelled case against two questions (diagnostic, not FIT):**

1. **Is the group large enough?** At the Screen figure and penetration rate, can this case generate the revenue needed to deliver the required IRR?
2. **Is the loss large enough?** Is the customer loss (money, fear, stress) big enough that paying the Screen figure could be rational for them?

**The one strike rule.** Questions 1 and 2 are tested together by the loss-to-price ratio, because the ratio is their product (loss × penetration × group ÷ required revenue). A case is **struck** when, at base parameters, the ratio is below one. The tier of the base inputs does not change this: a case struck on Tier 4 figures is struck, and its reopening measurement is named below. Item 30's rule that desk margins decide nothing governs the verdict on a designed venture, not this screen (Head of R&D, 11 November 2026, ruling on form ledger row 77). Between one and two the case stays **in the PCO, marked marginal**, with the input whose measurement would move it across a band edge named. Two and above is a viable direction. For every struck case, state which factor failed — group or loss — and the measurement that would reopen it. Sensitivities report which verdicts move; they do not change the verdict at base. The runner does not rescue a case by lowering a parameter. Parameters are set before the screen. A later change by the party who holds it is recorded with who set it, and every case reruns. A measurement of a case's own group or loss, or a VA-167 re-read, is recorded with its source and that case reruns (RD-063; text by the Head of Verification, 6 Nov 2026). A case is never struck relative to another case.

**Output per levelled case:**

```
Use Case: [Name]
Rows merged: [none | the rows, with the shared conventional delivery form named; overlaps counted once; any unestablished overlap recorded]
Next-broader case excluded: [the case, and the delivery difference that excludes it]
Group: [Who]
Group size estimate: [Number + source — mark ⚠ UNVALIDATED if estimated]
Customer loss magnitude: [lowest low-end £/time/stress at scale across the merged rows — mark ⚠ UNVALIDATED if estimated]
Spread of losses across merged rows: [highest ÷ lowest, or n/a]
Screen required revenue per customer (computed from Step 1 parameters, on the merged group; screening only): [£ — show the calculation; not an invented figure]
Penetration rate used: [user-supplied | method default per [source], user-confirmed]
Loss-to-price ratio: [≥2 viable direction · 1–2 marginal · <1 struck]
Per-row ratios at the levelled price (diagnostic only): [row: ratio, …]
FIT urgency: [mission critical / moderately important / nice to have]
FIT comparable spend: [what the group spends today on issues of comparable urgency, with source]
FIT price credibility: [credible / possible stretch / not credible — one line of reason]
FIT leverages: [which key attributes or consequences]
Verdict (FIT): [In the running / Not credible, with reason. The user selects the broadest case most credibly exceeding its Screen required revenue per customer, with the most room for error]
Old vault verdict (diagnostic only): [In-PCO / In-PCO, marginal / Struck — directional screen only. Struck applies ONLY under the one strike rule: ratio below one at base. State which factor failed and what measurement reopens it. A case is never struck for being smaller or worse-fitted than another. Use the optional priority note to flag which In-PCO case to research first. The user selects the PCO in Step 5.]
```

---

### Step 5 — State the Prime Commercial Opportunity

**The user selects the PCO from the completed Step 4 grid. The runner does not decide.** Present the grid with all use-case verdicts, then ask the user to select. The runner's recommendation **defaults to the broadest credible combination** of all surviving use cases — not the single highest-scoring one (see "Choose the biggest PCO possible"). Recommend by FIT's rule: the broadest case whose Screen required revenue per customer is most credibly exceeded, with the most room for error, and say plainly that narrowing is R2's job via the KMC. The runner frames this as a recommendation, not a declaration, and waits for the user's choice. Do not write "X is the PCO" until the user has chosen it.

Once the user has selected, state the chosen PCO as a single sentence. Where the PCO spans several use cases, the sentence names the broad population and condition they share — not one case — and notes that R2 will isolate the KMC-bearing customers within it.

**Format:** who + the condition they face + why it has the right financial shape.

**Example:**
> *Tenants in England and Wales who are legally owed a deposit return by a landlord who refuses to pay — approximately 1.3m disputes per year — bear a loss they have no cost-effective mechanism to recover, with an average claim value of £1,200 and a monetizable loss that is large against the Screen required revenue per customer.*

**Quality gate:** The PCO statement must:
- Name a specific, observable condition (not a segment description)
- State the size of the group, with its source. "Imply" was removed on 11 Nov 2026 (VA-194, RD-084): the the reference venture run 2 PCO implied a group and gave no size
- Reference the scale of the customer loss
- Show the financial shape is viable: FIT price credibility "credible" or "possible stretch" against the Screen required revenue per customer (FIT alignment, 24 November 2026)

---

## Output format

After all steps — and after the user has selected the PCO in Step 5 — produce a structured PCO brief. Every figure that is an estimate, assumption, or placeholder is flagged `⚠ UNVALIDATED`; every method default is labelled with its source and noted as user-confirmed.

```
PCO BRIEF
---
Investment parameters (runner-proposed, user-confirmed — record any the user overrode):
  Period: [Start → Scale date]
  Required IRR: [%] — basis: [venture-fund | corporate-parent] — set by: [CFO / CEO / IC / LPs / runner proposal]
    Sensitivity carried: [higher rate tested, and which verdicts moved]
  Geography: [Market]
  Industry: [Classification]

Core Functionality: [One sentence — what + how, no customer context]

Societal Problem (right-sized): [Condition → Effect]

Use cases evaluated:
  1. [Name] — [Verdict] — [One-line rationale]
  2. [Name] — [Verdict] — [One-line rationale]
  3. [Name] — [Verdict] — [One-line rationale]
  [Continue for all evaluated]

Screen as lines (VA-194, RD-084/085, 11 Nov 2026) — checked by scripts/check_pco_grid.py; C1 does not open without exit 0:
  PCO PARAMS · required £[R] · penetration [p]% [· fee £[f], if the venture has a price yet]
  PCO CASE [id] · rows [A, B] · group [n] · group source: [source] · row losses £[a], £[b] · loss £[lowest] · loss source: [source] · cost basis: [class] · volume basis: [class] · price £[R ÷ (n × p)] · ratio [loss ÷ price] · verdict viable | marginal | struck
  PCO RECOMMENDED · [every case not struck] [· left out: [id] — [the delivery difference that makes it a separate PCO]]

Prime Commercial Opportunity (selected by user): [One sentence — who, condition, financial shape]

Directionality verdict: [Viable / Marginal / Unviable — with key reasoning. In a search, Unviable closes this opportunity and not the search: record it and take the next candidate (VA-184)]

Confidence assessment:
  Biggest assumption in the PCO: [Name it]
  What would most change the verdict: [One sentence]
```

---

## Common failure patterns at the PCO stage

| Failure | What it looks like | What it means |
|---------|-------------------|---------------|
| Beachhead anchoring | "Our target is early-adopter SMEs in London" | PCO not defined — the venture is optimised for a beachhead before the broader opportunity is evaluated |
| Both sides bounded | "We're solving deposit disputes with an AI negotiation tool" | Solution space closed before problem space is sized — architecture may be right but for wrong market |
| Use case = segment | "People aged 25–45 in private rental" | Demographic segment, not a use case. What is the specific condition? What job are they trying to do? |
| Loss too small | Screen required revenue per customer is £200; average customer loss is £150 | Directionality test fails — the case screens as too small on these inputs |
| Premature narrowing | "We picked the landlord case over the others" | A single case chosen at PCO when several cleared the screen — re-introduces the beachhead trap. Carry all surviving cases into the PCO; let R2's KMC qualify customers on evidence |
| Narrowed after the PCO | "The PCO covers five cases, so run challenge one on used cars" | The runner cut a wide PCO to one case. Run challenge one on the whole PCO; challenge two picks who pays through the key monetizable cost (Tom, 26 November 2026) |
| Segments screened as cases | Three rows the market delivers the same way, each asked to carry the whole revenue alone; two "fail" | Rows drawn at segment level. Merge them into the levelled case first, then screen once (Step 4, "Level, then screen") |
| Summed capacity | "Rows 2, 3 and 6 add to £18m against £8.9m required" | A pricing structure assumed at PCO and a threshold written into a quantity. Screen the merged case at one Screen figure on the union group, at the lowest low-end loss |
| Cut where it passes | A row added, dropped, or a band split so that the ratio clears | Membership is fixed on delivery evidence before the arithmetic. A partition is made on a delivery difference, never on the number |

---

## Relationship to BALM requirements

```
PCO → R1 (Circumvent At-scale Cost Bottleneck)
    → R2 (Eliminate Customers' Value Bottleneck)
    → R3 (Circumvent Scaling Cost Bottleneck)
    → R4–R7 (Function 2: Normalize Customer Routines)
    → R8–R10 (Function 3: Dictate Competitive Landscape)
```

The PCO sets the scope for all requirements. R1's CLO identification and Workaround Strategy are designed for the PCO, not for a narrower beachhead. R2's customer research is conducted within the PCO's customer population. Solving requirements for the wrong PCO is the most common and least visible cause of architectural drift.

---

## Generative discipline — keep the PCO open (VA-3 / VA-2)

Reference: `04-Projects/Family_High_Performance/context/va-design-discipline.md`

The PCO sets scope, not design. Specify only what the PCO genuinely requires — the broadest credible use case and the investment parameters. Do **not** pin down product features, segments, pricing, mechanisms, or a Business Form Factor here. Those are earned by the BALM challenges (R1–R10), and a PCO that pre-specifies them anchors every later challenge into justification mode — defending an early design instead of generating a better one. Anything specified here that a later challenge will earn is premature design (VA-2): hold it open as a question, not a decision. The test before recording any detail: "does the PCO itself require this, or am I designing the venture early?"

---

## Output language — ASD-STE100 (Tom's standing preference, 17 Aug 2026)

Write every rendered output document this skill produces — the PCO brief, the VDR PCO section, HTML records, and any prose deliverable — in **ASD-STE100 Simplified Technical English**:

- One instruction or one statement per sentence. Descriptive sentences ≤ 25 words; procedural sentences ≤ 20 words.
- Active voice. Present tense unless the past is necessary.
- One meaning per word, one word per meaning — add a "Defined terms" table to rendered documents and use those terms consistently.
- No idioms, no gerund-led clauses, no empty hedging, no metaphor in load-bearing statements.
- Prefer approved-word constructions: "make sure" not "ensure"; "use" not "utilise"; "start" not "commence".
- Warnings and open items as commands ("Check X before Y. Do not assume it."), not observations.

This governs the *rendered document*, not the method: step definitions quoted from this skill stay verbatim, and the `⚠ UNVALIDATED` flagging discipline is unchanged. Reference example: `04-Projects/TMTH_Venture_Studio/Education/education-venture-design-record-2026-08-17.html`.

---

## Notes

- This is a custom skill, protected from Dex updates
- Edit `.claude/skills/balm-pco-custom/SKILL.md` to modify
- Related skills: `/balm-challenge-1-custom` (R1 — Workaround), `/balm-challenge-2-custom` (R2 — Efficacy)
- IVE source: Simanis et al. (2021); VTS Pilot materials, Half-Solved + Cornell MCL (2025)
- Design Principle 01: scope before depth — the PCO is the scope-setting step
