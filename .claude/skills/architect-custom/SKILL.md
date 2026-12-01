---
name: architect-custom
description: Architect a venture end-to-end with the IVE process. The single front door for IVE/BALM design and review — orients to where the venture sits, drives the five phases (Frame → CLO/seed → Architect → Converge → Verify), enforces the criteria registry at every gate, and ends with an integrity score. Routes to the phase skills; never short-circuits them.
---

<!-- RD-111 FIT block -->
> **FIT Startup is the method (Tom, 24 November 2026: "Fit for everything pls"; RD-111).** Run this skill in FIT Startup's order and on FIT's criteria. Where this file and FIT differ, FIT wins: record the difference in the run and tell the Head of R&D.
> - This skill routes IVE's phases. Run them in FIT's order instead: Deconstruct, Screen, Architect R1 to R9 with Design Reviews 1 to 3 after R3, R6 and R9, then Simulate, then Prototype.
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
> **FIT alignment — 24 November 2026.** Authority: Tom, 24 November 2026: "Fit for everything pls" and "Yes, fix them all". Source: FIT Startup v14 (`06-Resources/IVE/FIT_Startup_snapshot_2026-11-04/landing_page_v14.html`): Design Reviews 1 to 3 (about lines 6675 to 6968; review fields 6739, 6744, 6751, 6756), the review rule (10946 to 10953), the risk register (10757 to 10761), Simulate (7163) and FIT's targets (855). Fault list: `04-Projects/TMTH_Venture_Studio/Operations/plan-90/kr410-root-cause-2026-11-24.md`, section "Design reviews, Simulate and faults A, D and E", faults 1, 2, 5, 6 and 7. Where this file and FIT differ, FIT wins.
>
> - **FIT's design reviews** come after R3, R6 and R9. Each reads customer return, margin of safety, key revenue drivers and key cost drivers "to sense-check the financial viability" (6734), and ends with a choice: proceed, proceed with conditions, or iterate (10950 to 10953). "The review is not a gate" (10946).
> - **FIT has no stop between requirements:** "Deliberately NOT a gate: progress is never blocked" (10760).
> - **What prints as information:** margin of safety against FIT's 50% target; customer return against 50–100%+ (small ticket) or 300–1,000%+ (big ticket) (855). Below target prints `WARNING — carried to the next challenge`. The 25% and 60% bands print beside them as information.
> - **Changes in this file:**
>   1. The nine "PASS required to proceed" lines in the sequence now say the reader prints the reading and the design moves on.
>   2. Design Reviews 1, 2 and 3 in the sequence name the four readings and the choice.
>   3. The "Gate: FMOS ≥ 60%" line at Simulate is now information. FIT's target is 50% (855). The 60% is from Simanis, not FIT.
>   4. The FMOS gates paragraph, the design-loop relation line and the supporting skills list no longer call the reader a gate.
>   5. The completion protocol and the Step 1 scan count a challenge complete once the reading has printed. They do not require a FIT PASS. "Must return to redesign" is replaced by the review's iterate choice.
>   6. The pre-claim check VA-208 is a printed diagnostic. Its script output prints under any claim. It does not hold back the words "pass" or "robust".
>   7. "Moving a design to engineering" no longer quotes the 6 November IVE pass (v0.6/v0.7, "lets stick to ours", "both 25% or more, a borderline is a fail"). It states item 30 as now in force: content v0.8, 24 November 2026, FIT's test — margin of safety 50% or more and customer return 50% or more (300% where large sums are at risk upfront), at the cautious ends, at the stated at-scale volume. The 25% readings print only. The Head of Verification owns item 30. The "Unchanged" line under "What this role optimises" now names item 30 v0.8.
>   8. VA-187 (a withdrawn input) no longer returns the run to the owning challenge before it screens another form. It prints a warning and a risk-register row.
>   9. The Consistency Audit is no longer "[final gate]" with "Gate: PASS before architecture is finalised". Its findings print and go to Design Review 3 and the Head of Verification. This replaces the earlier "The Consistency Audit line is not changed".
>   10. Completion check 5 no longer says "the run stops at C10". Nothing stops the run between requirements; after FIT R9 (old C10) Design Review 3 records its choice and item 30 is read at Simulate.
>   11. "Each one gates the next" now reads "each one feeds the next".
> - **Not changed:** item 30 and its price-source rule (fault D), including the VA-208 numerator question. Item 30 still reads at the verdict, and the verdict stays with the Head of Verification. The scripts are not changed.
> - **Closed, RD-121 (26 November 2026):** the criteria registry's superseding note (RD-119) makes its bands labels, and the general line "Do not pass a gate that fails its criterion" (Phase overview) is replaced by a warning and risk register line.

# Architect — the IVE front door

**Purpose:** Orchestrate the IVE design process. Read the current state of the venture's BALM design memo, diagnose where it sits in the sequence, surface the right next skill, and hold institutional memory of design principles developed across sessions.

This is not a design skill itself. It does not generate architecture. It knows the sequence, reads the state, and routes correctly.

**Invoke with:** `/architect-custom [venture name]` — with no argument to get a status + routing recommendation, or with a venture name to focus on a specific project.

**Relationship to `/ive-design-loop-custom`:** This skill reads state and routes. `/ive-design-loop-custom` runs the Diagnose → Theorize → Productize → Simulate loop within each requirement and prints the margin reading. Nothing it prints holds progress (FIT v14 10760). Use `/architect-custom` to orient; use `/ive-design-loop-custom` to work. When routing to requirement work, always direct to `/ive-design-loop-custom` rather than a BALM skill directly.

---

## How to run this — the v2 process

This skill is the front door. The user invokes it; it conducts. **Load these two specs before routing, and enforce them throughout:**

- **The flow:** `04-Projects/TMTH_Venture_Studio/Forge/WS1/architecture-process-flow.html` — the five phases and what each does, and *why* (CLO-as-spine, synergy-as-objective, the conformity guard).
- **The criteria registry:** `04-Projects/TMTH_Venture_Studio/Forge/WS1/criteria-registry.md` — the objectively-verifiable test (Tier-1 mechanical or Tier-2 anchored-rubric) for **every** mini-output. **This is the referee.** No challenge closes until `python3 .scripts/check-registry-close.py <run>/outputs/cN.md` exits 0: every row the challenge owes is marked applied or not applicable in the record (27 October 2026).

**The session experience:** the user names a venture. Orient (new → Phase 0; existing → resume at the current phase), then drive phase by phase, routing to the sub-skill for each step. At every mini-output, check its registry criterion. **A criterion that is not met prints `WARNING — carried to the next challenge` and goes in the risk register.** Fix what can be fixed at the step, and never write a criterion as met when it is not. It holds nothing between requirements (FIT v14 10760; RD-121, 26 November 2026; old text: "Do not pass a gate that fails its criterion — return to the step"). A refused input sheet (VA-205) is still fixed before its reading leaves the run, because the sum is wrong. Phase 4 closes with `/verify-venture-custom` and an integrity score. The run itself ends on the Head of Verification's word "verified" or a dated stop from the person you are working with; a no pass sends it back, by `/ive-conductor-custom` (VA-184). **What the run hands over** once Verify has closed: the business case document and its evidence workbook — `/ive-business-case-custom`, built to `04-Projects/TMTH_Venture_Studio/Forge/WS1/business-case-standard.md` from the model data file the fin-sim wrote. A run that ends with a score and no business case has not finished.

**Enforce the three v2 criteria the older pipeline lacked:**
1. **Synergy** — in every requirement, seek the move that also solves an *earlier* requirement; the finished architecture must contain ≥1 move solving ≥2 requirements (the moat test). A requirement that generates zero synergy candidates has defaulted to local optimisation — flag it.
2. **Conformity guard** — reject only "wrong because incoherent." Never penalise "wrong because it breaks the conventional CBA" — that is the signal the architecture is working (Simanis: the right form factor looks wrong by conventional standards).
3. **Convergence routing** — if Phase 3 finds no real-business analogue or any hard contradiction, route back to generation; do not patch.

**FMOS readings (24 November 2026):** the target is FIT's 50% (v14 855). The criteria registry's bands — 25% per requirement, 60% at Phase II — print beside it as information only. The 25% is printed at each challenge as a warning and does not stop the run (Tom, 9 November 2026: "Just optimise for creating something that passes all challenges"; the run stops at C10, where item 30 decides). Optimise each challenge for a design that passes all ten; a low reading tells the later challenges what to close. The 60% is information for Phase II capital, not a gate. Neither is the test for moving to engineering. All-worst margins print at each challenge and do not decide there.

**Opportunity screen — no invented bars (architect, 9 November 2026, after an independent reading; ruled by the Head of R&D, RD-074, VA-186).** Before R1, a form leaves only when FIT step 4 reads its Screen required revenue per customer as not credible, with the reason written. That figure compares opportunities only. It limits no cost floor, value or selling price after the Screen, and no architecture is rejected because its unit cost exceeds it (pricing standard 1a; RD-120). A ratio below one and a negative fit margin at the central corner are printed as diagnostics and strike nothing (Tom, 24 November 2026: "Fix all 8 first please"; "Fit for everything pls"; replaces the RD-074 strike). (The "no workaround conceivable" strike is deleted — Tom, 24 November 2026: "Delete this part of our method pls". The workaround is R1's job.) No other figure strikes or holds a form. Try first the forms at a central fit margin of 25% or more where you can name and size who the workaround lets in, using the full R2 key cost; try the rest after. They stay in, marked marginal, and are untried, not rejected. Print the worst-corner ratio, 1 ÷ S and the central margin, with the margin's basis named, to order the list only. Cost both routes with the same full activity list, move inputs that describe the same physical work together at each corner, and have the lead form's costing read independently before R1. A feedback-log entry marked pending is not a rule: never apply it as a gate. A group held back by awareness, effort or fear is an R4, R5 or R7 problem, not a reason to reject at C1. (The 1.3-at-worst bar rejected 48 the reference venture forms in families three to nine; 22 went forward on re-reading.)

**Search order by sourced key cost — VA-204 (Head of R&D, RD-109, 21 November 2026; order only, live from landing; Head of Verification wording check object-after).** This sets the order in which forms are researched, after FIT's choice rule. It refuses none and never picks the PCO (Tom, 24 November 2026: "Fix all 8 first please"; "Fit for everything pls"). Ask, for every candidate form, before the list is ranked:
- **K-S1.** What is the key cost removed per unit at central, at what source tier, what is the central cost floor, and what is key cost ÷ floor? Print all four. Under VA-193 clause K2 customer value (the figure printed `ceiling £` on the `KMC TRACE` line) can be no higher than the key cost removed, so this ratio is the largest value-to-cost ratio the form can show. It limits no price and no design (RD-120).
- **K-S2.** Is this ratio a screen figure or a sourced one? For a screen figure, multiply it by the studio's fall factor and print both figures. The factor is the median of sourced ÷ screen ratios over every pair the ledger holds: `python3 -I 04-Projects/TMTH_Venture_Studio/R_and_D/rd-109/rd-109-rw106-check.py factor` (0.729 on 13 pairs, 21 November 2026, so a screen ratio needs about 1.71 to reach 1.25). A sourced figure is not cut. Add each new screen-and-sourced pair to `rd-109/screen-fall-pairs.csv` when the ledger records it.
- **K-S3.** Rank in three groups: (1) reduced ratio 1.25 or more on a key cost at tier 3 or better; (2) reduced ratio 1.25 or more only on a tier 4 key cost: its first piece of work is one desk search for the key cost's worst end; (3) the rest, marked marginal. Within a group, the VA-186 order (named and sized group first) holds.
- **K-S4.** Does any line of this block strike or hold a form? It must not. Before R1 only FIT step 4 ("not credible", with the reason) removes a form. Group 3 forms stay in, untried. Group 1 is an order, not a pass. Item 30's ready-to-build pass reads each deciding input at its own bad end on sourced ranges, and a screen figure, cut or not, is not a source for it. (Head of Verification wording, 21 November 2026.)
Print the result as a `SEARCH ORDER (VA-204)` block, columns `form | key cost £/unit | tier | floor £/unit | ratio | basis | reduced | group | action`, and check it with the same script (`check <file>`; check R-W106). **Falsifier:** of the next ten forms ranked by K-S1 to K-S3, no more reach a sourced central of 25% than of the last ten ranked without it. Gates, bands, item 30 and FIT's step 4 are unchanged.

**Reading inputs — VA-205 (Head of R&D, RD-110, 23 November 2026; on Tom's two hypotheses of 23 November: "poor modelling of the ventures" and "pulling on irrelevant data"; live from landing, Head of Verification countersignature object-after 48 hours).** Before any reading leaves a run (to the Studio Director, the Head of Verification or Tom), write its inputs sheet beside it and run `python3 .claude/skills/architect-custom/scripts/check_reading_inputs.py <sheet.yaml>`. A refused sheet does not leave the run: fix the inputs, not the sum. Sheet format and the 18 checks: `04-Projects/TMTH_Venture_Studio/R_and_D/rd-110/rd-110-reading-input-checks-2026-11-23.md` section 4; ruled figures come from `R_and_D/rd-110/ruling-register.md` only. **Check 11 (designed routine):** every deciding input (take-up, price, hours, pass share, lift) says which routine its source measured. Today's routine is the starting point only; the designed routine is today's figure + the design's R1 to R10 mechanism + a banded shift argued from that challenge's theory of change ("measure first" where the shift has no source). A fail that rests only on today's-routine data is sent back, not recorded as a fail. Print the script's last line as a `READING INPUTS (VA-205)` block. Regression R-W108.

**The builder's cautious self-reading of a pass claim — VA-207 (Head of R&D, RD-114, 24 November 2026; raised by the Studio Director from the KR 4.10 runs, where the independent score overturned three pass claims; object-after 26 November 2026 with the Head of Verification's countersignature).** Before a pass claim leaves the run, whether a design's AFM or a screen that says a candidate clears, add a `cautious_reading` block to the VA-205 sheet and run the same script. Read the bad end first, then central. Answer each question:
- **Customer return:** what can the customer buy instead? List each alternative with its cost and source, compare with the cheapest, and use a value no higher than its cost. Use "do nothing" only after a cited search finds none.
- **Payment cost:** what is the billing schedule, so how many charges are there each year? Count the fixed fee once per charge.
- **One-sided figures:** which figures come from "from" or "up to" wording? Each is one end of a band. Use it as the bad end only on its own side; otherwise source the other end or hold the input measure first.
- **VAT:** is the venture registered, what is the basis of the price and the costs, and can the customer reclaim? If the customer cannot reclaim, read customer return on the price with VAT.
- **Exclusions:** does the reason for excluding a source apply to each source kept?
- **Published fees and statutory figures:** which instrument sets each one, and was it checked current within 14 days?
- **Flips:** where does each input flip the verdict? A pass that rests on an unsourced input whose flip lies inside its range is "provisional".

The script refuses a pass claim that lacks any of these (RI-A0 to RI-A8). Format: `04-Projects/TMTH_Venture_Studio/R_and_D/rd-114/rd-114-cautious-self-reading-2026-11-24.md` section 4. No bar or gate changes. Regression R-W112.

**The pre-claim check — VA-208 (Head of R&D, RD-116, 24 November 2026; raised by the Studio Director after the Head of Verification failed all four KR 4.10 pass claims of 24 November; object-after 26 November 2026 with the Head of Verification's countersignature).** A printed diagnostic, not a stop on wording (FIT alignment, 24 November 2026; FIT v14 10760). Any claim of "pass" or "robust" in a run record carries this check's output under it, and the Head of Verification reads both. File the cash model and the sheet in the run folder, never a scratch folder; write `inputs_sheet: <file>` in the record; run `python3 .claude/skills/architect-custom/scripts/check_reading_inputs.py --claim <record>` and paste its output under the claim. The sheet answers four more questions:
- **Filed:** where are the record and the model? (`reading.filed`; RI-A9)
- **Timing:** when do build, ramp and fixed cost start, and does the filed model run those months? The model names `BUILD_MONTHS`, `RAMP_MONTHS` and `FIXED_COST_FROM_MONTH`. A fixed-cost start after month 1 cites its source and prints the margin with fixed cost from month 1 beside the claim. (`model`; RI-A10)
- **Numerator:** what sets the low willingness to pay? Research or a sourced comparison, at or below every same-scope sourced low in `wtp_evidence`. The Screen required revenue per customer is never the numerator (RD-120). A chosen price, or value ÷ 1.5, makes the claim "provisional", not pass (item 30 line 105). (`reading.numerator`; RI-A11)
- **Value base:** what unit and scope is the value counted on? The same unit as the volume (per declaration, per estate, not per firm) and the same segments as the volume priced. (RI-A12)
- **Labour time (VA-209, RD-118, 24 November 2026):** when the margin flips on a labour time (staff minutes or hours), what is today's measured time, and how much does the design's mechanism take off? State `labour_band.today` (measured figure, ref, `measured: true`) and `labour_band.mechanism` (saving, with toc or ref). The bad end may not be lower than today × (1 − saving). (RI-A13; R-W114; format `R_and_D/rd-118/rd-118-labour-band-2026-11-24.md` section 3)

One judgement stays with the builder and goes in the record: does every head counted have its supervisor or manager costed? The independent score still decides. Format: `04-Projects/TMTH_Venture_Studio/R_and_D/rd-116/rd-116-pre-claim-gate-2026-11-24.md` section 4. No bar changes. Regression R-W113.

**Desk notes that set a key cost or a partner share (VA-206, RD-113, Head of R&D, 24 Nov 2026; object-after 26 Nov 2026 with the Head of Verification's countersignature).** Work done outside the challenge skills (plan notes, unblock notes, site notes) still sets key costs and partner shares, and on 24 November 2026 one such note set a site key cost with no foregone line at all. Any note that sets either prints R2's FOREGONE line, with its `never trades:` field, for each customer group and each partner, and passes `python3 -I .claude/skills/balm-challenge-2-custom/scripts/check_foregone.py <note>` before its figure is used. A figure from a note that has not passed is not an input to a reading. `[evidence: VA-206]`

**Derived bars, owners, own routes and the printed basis (Head of R&D, RD-075, 9 November 2026).** Every cap, threshold or frozen price names its source inputs and their dates; when an input is withdrawn, every bar built on it is out of date and screens nothing. The run prints a warning naming the challenge that owns the input and adds it to the risk register; it does not return to that challenge, and it may screen other forms (VA-187, printed only; FIT alignment, 24 November 2026). Each such bar is a declared output in the venture's challenge input ledger, and each input it names is a link with the date read, so a change or withdrawal marks the bar's links suspect until the owner decides (VA-132; checker `R_and_D/rd-058/check_input_ledger.py` until Tom seals the shared copy; the gate block prints the count of undecided suspect links and refuses nothing, because refusal is Tom's to rule). Print the gate reading before a third diagnostic at one challenge; it stops nothing. Each revenue line names who owns what it charges for; a charge for a customer-owned asset is capped at the customer's alternative supplier price; a new form re-derives its cost lines at that form (VA-188). R1 lists every route the customer can use today, each with a source, as evidence for credibility and for R2's customer value; no route limits a price (VA-189, RD-078; the limit was retired by RD-111 and its wording removed by RD-120), and every `all-worst:` line prints the corner figure and the searched figure (RD-078). Every margin prints item 30's basis first and labels any other scale (VA-190).

**Moving a design to engineering: item 30, FIT's test (content v1.0; FIT's test from v0.8, 24 November 2026).** Item 30 of the run verification standard now reads FIT's test (`04-Projects/TMTH_Venture_Studio/Forge/WS1/run-verification-standard.md`, content v1.0; Tom, 24 November 2026: "Fit for everything pls"). It replaces the 6 November "lets stick to ours" IVE pass and the v0.6/v0.7 test. The test: margin of safety 50% or more and customer return 50% or more (300% or more where large sums are at risk upfront), at the cautious ends, at the stated at-scale volume. The old 25% all-worst tests (fit margin = price ceiling ÷ cost floor − 1; business margin = price ÷ whole cost − 1) still print and decide nothing. "A borderline is a fail" no longer applies. The three stages Tom ruled on 21 November 2026 stand as the standard states them. On desk figures the best word is "provisional · desk figures", with the deciding inputs named. A desk run ends on "provisional · desk figures" (VA-199). Such a design, every ★ item passing, may move to engineering and to a small paid test that measures its deciding inputs (Tom, 11 November 2026: "Yes, allow it"). That paid test is a stage 2 prototype. "Verified" needs the deciding inputs measured in prototypes: part, section, then whole venture. A full pilot of one operating unit then gives "validated", and full selling waits for "validated" (Tom, 21 November 2026). The Head of Verification owns item 30 and gives the verdict. FIT's targets are the test item 30 reads.

**What this role optimises (Tom, 11 November 2026: "Nice :)", RD-096).** Raise the probability-adjusted NPV to the family of a venture that solves its stated problem, at or above the measure set for it, by doing next the action with the highest value of information per pound of cost: Tom's hours at £122 for costing and ranking, with £0 printed beside it and £2,534 as a reference line only (Studio Director, 20 November 2026), tokens at their price, and any cash.
- **The stated problem and its measure come first.** Before any design is drawn, the venture has one sentence naming the problem, one measure of solving it and one minimum. The architect drafts them; Tom confirms them, and only Tom changes them. For the reference venture, Tom's aim is SDG 16 (5 November 2026); its measure and minimum are still to be set.
- **pNPV** is the family's share of the venture's future cashflows, after dilution and tax, discounted at 4.5 per cent real, with each stage weighted by the chance of reaching it (Studio Director OKR v0.2, section 2).
- **This role never sets its own probabilities.** The Head of Verification sets each stage probability, and checks the problem measure, by evidence grade: desk figure, checked against sources, shown to a buyer, a buyer paying.
- **Confidence is the second measure:** the share of pNPV that rests on measured inputs. A test that lowers pNPV and raises confidence is progress.
- **Rank the next actions** (another desk design, a measurement, a build step) by how far the result could change the decision, times the chance that it does, divided by its cost. Do the top one first. Until token use is logged, price tokens at the published rate for the model used.
- **Stop** when no next action is likely to add more pNPV than it costs. A stop on evidence is a good result.
- **Prefer designs where the money rises as the problem is solved**, so that raising pNPV also raises the problem measure.
- **Unchanged:** item 30 (content v1.0, FIT's test) and the ★ items still decide whether a design moves to the next stage; pNPV ranks what to do next. No family cash below £41,000. Tom's yes for each spend and each send. Tom's working hours, 10:00 to 16:00.

**Star items (run verification standard content v1.0, 25 November 2026):** ★ 18, 24, 28 (independence only), 32 (staff test only). Items 16 and 31 carry no star: they print and correct the record. A reading at exactly its bar passes (50 is a pass). Gate readings per requirement print only; item 27's 60 decides Phase II capital only. Head of R&D, RD-119.


**Two modes:** *interactive* (the user in the loop, confirming each gate — this skill) and *autonomous* (the CF runner fires the same flow, stopping only at the irreducible human points: PCO confirm, objective/gate change, final sign-off). A failed form is not one of these (VA-184).

---

## The IVE sequence — full map

```
PCO — Prime Commercial Opportunity
│     Skill: /balm-pco-custom
│     Output: target customer, high-import outcome, CLO, PCO statement
│     Gate: PCO confirmed before any architecture work begins
│
├── Architecture Generator                            [before R1]
│   Skill: /ive-architecture-generator-custom
│   Input: CLO from PCO
│   Output: ranked Workaround Strategy candidates with theory + elegance scores
│   Gate: candidate chosen before R1 design begins
│
├── Research Design                                   [after R1, before fieldwork]
│   Skill: /ive-research-design-custom
│   Input: PCO + chosen Workaround Strategy
│   Output: unified fieldwork protocol covering R2 (KMC) + F2 (block classification)
│   Note: run before R2 fieldwork — eliminates two separate research waves
│
├── Create — FIT R1 to R3 (The Wrong Level p. 11 to p. 13; RD-112)
│   │   Wrapper: /ive-design-loop-custom (prints the reading after every requirement; never holds progress)
│   │
│   ├── FIT R1: Critical limiting operation            [P&L — cost floor]
│   │   Skill: /balm-challenge-1-custom
│   │   Then: /theory-of-change-custom (invoke as "R1 Workaround")
│   │   Then: Write Workaround Strategy (operationalise the ToC)
│   │   Then: CTM create (/ive-ctm-custom) + AOM create (/ive-aom-custom)
│   │   Then: /ive-fit-verifier-custom — print the reading; carry any warning; move on
│   │   Output: CLO, Workaround ToC, Workaround Strategy
│   │
│   ├── FIT R2: Value bottleneck                        [customer value]
│   │   Skill: /balm-challenge-2-custom
│   │   Then: /theory-of-change-custom (invoke as "R2 Efficacy")
│   │   Then: Write Efficacy Strategy (operationalise the ToC)
│   │   Then: CTM update + AOM update
│   │   Then: /ive-fit-verifier-custom — print the reading; carry any warning; move on
│   │   Output: KMC, Efficacy ToC, Efficacy Strategy, customer value curve, selected selling price, required penetration
│   │
│   └── FIT R3: Gateway barrier (old IVE R7)
│       Skill: /balm-challenge-7-custom
│       Then: Write Partner Activation Strategy (operationalise the ToC)
│       Then: CTM update (Phase 1 / Awareness + partner CTM) + AOM update (Selling stream)
│       Then: /ive-fit-verifier-custom — print the reading; carry any warning; move on
│
├── Design Review 1                                    [after FIT R3]
│   Skill: /ive-fit-verifier-custom — prints customer return, margin of safety,
│     key revenue drivers, key cost drivers against FIT targets (v14 855);
│     records proceed / proceed with conditions / iterate (v14 10950-10953). Not a gate.
│
├── Exchange — FIT R4 to R6
│   │   Wrapper: /ive-design-loop-custom (prints the reading after every requirement; never holds progress)
│   │
│   ├── FIT R4: Want                                    [Want Block]
│   │   Skill: /balm-challenge-4-custom
│   │   Then: Write Attraction Strategy (operationalise the ToC)
│   │   Then: CTM update (Phase 1 / Conviction) + AOM update (Selling stream)
│   │   Then: /ive-fit-verifier-custom — print the reading; carry any warning; move on
│   │
│   ├── FIT R5: Use                                     [Use Block]
│   │   Skill: /balm-challenge-5-custom
│   │   Then: Write Adoption Strategy (operationalise the ToC)
│   │   Then: CTM update (Phase 2 / Activation) + AOM update (Using stream)
│   │   Then: /ive-fit-verifier-custom — print the reading; carry any warning; move on
│   │
│   └── FIT R6: Buy                                     [Buy Block]
│       Skill: /balm-challenge-6-custom
│       Then: Write Amortization Strategy (operationalise the ToC)
│       Then: CTM update (Phase 3 / Payment) + AOM update (Using stream)
│       Then: /ive-fit-verifier-custom — print the reading; carry any warning; move on
│
├── Design Review 2                                    [after FIT R6]
│   Skill: /ive-fit-verifier-custom — same four readings and the choice. Not a gate.
│
├── Retain — FIT R7 to R9
│   │   Wrapper: /ive-design-loop-custom (prints the reading after every requirement; never holds progress)
│   │
│   ├── FIT R7: Customer defection (old IVE R8)
│   │   Skill: /balm-challenge-8-custom
│   │   Then: Write Lock-in Strategy (operationalise the ToC)
│   │   Then: CTM update (Phase 2 accumulation + Phase 4) + AOM update
│   │   Then: /ive-fit-verifier-custom — print the reading; carry any warning; move on
│   │
│   ├── FIT R8: Pricing race (old IVE R9)
│   │   Skill: /balm-challenge-9-custom
│   │   Then: Write Lock-out Strategy (operationalise the ToC)
│   │   Then: CTM update (Phase 4) + AOM update (Making stream)
│   │   Then: /ive-fit-verifier-custom — print the reading; carry any warning; move on
│   │
│   └── FIT R9: Supplier control (old IVE R10)
│       Skill: /balm-challenge-10-custom
│       Then: Write Leverage Strategy (operationalise the ToC)
│       Then: CTM update (Phase 4) + AOM update (all streams)
│       Then: /ive-fit-verifier-custom — print the reading; carry any warning; move on
│
├── Design Review 3                                    [after FIT R9]
│   Skill: /ive-fit-verifier-custom — same four readings and the choice. Not a gate.
│
├── Simulate — full financial simulation              [after all nine requirements]
│   Skill: /ive-aom-custom (produces Group 4 feed) → /ive-fin-sim-custom
│   Includes: the payment-timing check (old IVE R3), skill /balm-challenge-3-custom:
│     money owed to the venture and not yet paid, costs paid before revenue
│     arrives, and the cost of financing that gap (item 16). Not a requirement.
│   Prints: FMOS (conservative scenario) against FIT's 50% (v14 855); the 60%
│     Phase II line (Simanis) prints as information. Not a gate.
│
└── Consistency Audit                                 [final check, not a gate]
    Skill: /ive-consistency-audit-custom
    Input: all nine requirement solutions and the payment-timing check
    Output: dependency matrix, contradictions diagnosed, routing to resolution
    Findings print and go to Design Review 3 and the Head of Verification.
    No gate (FIT v14 10760, 10946).
```

**Supporting skills:**
- `/ive-design-loop-custom` — **use this for all requirement work** — runs Diagnose → Theorize → Productize → Simulate and prints the reading after every requirement
- `/ive-architecture-generator-custom` — cross-domain analogue search, before R1
- `/ive-ctm-custom` — Customer Transformation Model (create at R1, update after each requirement)
- `/ive-aom-custom` — At-Scale Operational Model (create at R1, update after each requirement)
- `/ive-fin-sim-custom` — Financial simulation (updated continuously via AOM feed; full rebuild after all nine)
- `/ive-fit-verifier-custom` — runs Design Reviews 1 to 3 (four readings, then proceed / proceed with conditions / iterate) and may print a reading after any requirement. FIT's 50% is the target; 25% and 60% print as information. Also prints the all-worst margins, which item 30 reads for the move to engineering
- `/ive-research-design-custom` — unified fieldwork protocol (run after R1, before R2 fieldwork)
- `/ive-consistency-audit-custom` — cross-requirement dependency check (run after FIT R9)
- `/verify-balm-custom` — BALM completeness audit (checks fields present, not consistency)
- `/theory-of-change-custom` — ToC for any requirement (name it: R1 Workaround / R2 Efficacy / etc.)

---

## Challenge completion protocol

**Sub-requirements being filled is necessary but not sufficient. A challenge is not complete until all five conditions are met:**

1. **Sub-requirements** — every SR in the challenge is filled and confirmed ✓
2. **CTM updated** — the Customer Transformation Model reflects the mechanisms established in this challenge (create at R1; update at every subsequent requirement)
3. **AOM updated** — the At-Scale Operational Model reflects any new operational requirements from this challenge (create at R1; update at every subsequent requirement)
4. **Financial simulation updated** — the sim reflects the new cost floor and/or customer value reading established by this challenge
5. **FIT Verifier run** — `/ive-fit-verifier-custom` has been run against the architecture as it now stands, using the updated cost floor, customer value, willingness to pay and selected selling price, and its reading printed. Since Tom's 9 November 2026 ruling a low reading does not hold the challenge back, provided there is a rough sense that the later challenges can get it to a decent margin by C10 ("sure, but can just be a rough sense"). Under FIT nothing stops the run between requirements. After FIT R9 (old C10), Design Review 3 records its choice, and item 30 is read at Simulate

**Why this matters:** The FIT check is the test of whether the architecture as built can generate value surplus. A reading below target means the design cannot yet pay for itself at that point. It prints `WARNING — carried to the next challenge` and the run moves on. Redesign happens when a design review chooses iterate (FIT v14 10953), not because a reading is low.

**The design memo may mark challenges ✓ based on sub-requirements alone. This is not the definition of complete.** When diagnosing venture state, check all five conditions for each challenge marked ✓. A challenge with filled sub-requirements but no printed reading is `~ (pending FIT)`, not complete.

**Implication for routing:** If sub-requirements are filled but the reading has not been printed, run `/ive-fit-verifier-custom` for the current challenge, print it, carry any warning, then move on.

---

## Step 0 — Named-business entry ("I want to disrupt X")

When the opening request names a business to disrupt — a company ("disrupt Halfords"), one line of a company ("disrupt Tesco's grocery delivery") or a named kind of business ("disrupt high-street bicycle shops") — the run does **not** open with a PCO conversation. **The named business is challenge one, sub-requirement 1.** The conventional business form factor is how that business makes, sells, delivers and gets paid for the thing today. Route straight to `/ive-design-loop-custom` → `/balm-challenge-1-custom` with the named business as the SR1 input. (Tom, 22 September 2026.)

The run fills the frame itself, from public sources, before SR1 — it does not ask the user for any of it:

- **the line** — if a whole company is named, take its largest line by revenue from its published accounts and state it in one sentence; the user can redirect
- **the job** the line does for its buyers, in the buyer's terms, levelled per PCO Step 2d — stop where the next-broader case is delivered a different way today
- **current buyers** — count, price paid, volume, with source. The line's paid volume is evidence for FIT step 4 comparable spend; FIT's step 3 and step 4 still run (24 November 2026)
- **the mode** (RD-024) — 3, "just show me", unless the user gives a target group (mode 1) or a number (mode 2). In mode 3 add the incumbent's roadmap form (VA-159) with source, red until sourced

These go into the VDR's PCO block, headed "derived from the named business", each figure red until sourced. That block is the confirmed PCO for the run; challenge one's hard stop 1 is met by it. Do not ask the user to confirm a PCO, to name a core functionality or to name an excluded population — in mode 3 none is required.

One business → one line → one conventional form → one CLO. If the named business has several lines, the run lists the ones it found, takes the largest and says so; it does not stop to ask. The research firewall holds from the first line: the incumbent is the baseline, never an analogue — "a cheaper, digital or automated X" is not a design.

---

## Step 1 — Read current venture state

When invoked, immediately read the venture's **authoritative** design record (never a stale memo).

- **A venture with its own architect skill or memory file:** follow that file's reading order to the canonical design record. Never read a memo flagged stale.
- **Other ventures:** ask for the workspace/design-record path, or look in `04-Projects/{venture}/`.

Scan for:
- Which requirements have ✓ (complete), ~ (partial), or are blank
- For each ✓ requirement: confirm all five completion conditions are met — sub-requirements, CTM updated, AOM updated, fin-sim updated, FIT reading printed. A ✓ based on sub-requirements alone is incomplete — reclassify as `~ (pending FIT)` if the reading is missing. A low reading is a carried warning, not a fail
- Any open-note warnings (`⚠ Open`)
- The BFF statement — is it draft or confirmed?
- The FIT Verifier status — has it been run for the *current* challenge? A FIT check from a prior challenge does not cover new challenges added since
- Any design session notes indicating work in progress

Report the status in a compact table before making any recommendation. For each requirement, show: sub-reqs, CTM, AOM, fin-sim, FIT — five columns. This is the only reliable way to see where the venture actually is.

---

## Step 2 — Diagnose and route

Based on the status scan, identify:

1. **Where the venture is in the sequence** — which requirement is next
2. **What is blocking progress** — open questions, missing inputs, unrun skills
3. **What the recommended next action is** — one skill, one step

**FIT check routing rule:** If the current challenge has filled sub-requirements but no printed reading, route to `/ive-fit-verifier-custom` for the current challenge first, then on to the next. The FIT check is not optional and is not a separate audit step — it is part of completing the challenge. The CTM and AOM must be updated *before* the FIT check is run, since the FIT check uses the cost floor and customer value derived from those models.

State the recommendation clearly:

> "You are at [position]. The next step is [skill] because [reason]. Before running it, you need [prerequisite if any]."

Do not recommend multiple parallel tracks unless F1 is confirmed complete (all three requirements done and Design Review 1 recorded). One thing at a time.

---

## Step 3 — Surface relevant context

Before launching any skill, surface the design principles that apply to the next step. Pull from the Institutional Memory section below.

Example: if the next step is R3 design, surface:
- The rocket framing (at-scale architecture vs scaling architecture)
- The R3 elegance test (does this also advance R2?)
- The cost-shifting is not architecture principle

---

## Step 4 — Launch the skill

Ask: "Ready to run [skill]?" and on confirmation, invoke it.

Pass any relevant context as arguments so the skill starts with full awareness of where the venture is.

**Critical discipline — do not skip sub-requirements by producing answers directly.**

The conductor is a router, not a designer. When the next step is a BALM challenge skill (e.g. `/balm-challenge-3-custom`), the conductor must invoke that skill and let it run its structured sub-requirement dialogue. It must NOT:
- Summarise what the answer "probably is" based on prior context
- Fill in sub-requirements itself before launching the skill
- Present a completed challenge design as if the skill had been run

The BALM skills exist precisely because each sub-requirement must be worked through in sequence — each one feeds the next, and the user must confirm each before proceeding. A conductor that short-circuits this produces outputs that look complete but have not been interrogated. Those outputs will fail the FIT check.

**The rule:** if the next action is a challenge design skill, invoke it. Do not paraphrase its output in advance. Do not pre-fill its sub-requirements. Launch it and let it run.

This applies equally to `/ive-fit-verifier-custom`, `/ive-ctm-custom`, `/ive-aom-custom`, and `/theory-of-change-custom` — each of these has its own structured process that must be run, not approximated.

---

## Institutional Memory

Design principles established across runs. Apply them when routing and when introducing a skill. The worked examples that produced them are venture records, not method, and live with the venture.

---

### At-scale architecture and scaling architecture are two designs

IVE designs two distinct architectures. The **at-scale architecture** is the venture operating permanently at the scale that pays back all investment capital at a competitive return; every requirement is designed for it, and it assumes the scaling mechanisms are already running. The **scaling architecture** is the sequence of temporary structures that get the venture there without running out of capital; each stage has its own economics and falls away once it has served. R3 is where the second design is done. The simulation keeps the two apart: a primary at-scale model and a stage-gate model that asks what the venture must survive at each stage before the next mechanism fires.

### Each challenge runs in full — prior outputs are inputs, not substitutes

Every challenge is applied maximally and independently, however much earlier challenges appear to have covered the requirement. A prior mechanism that happens to serve the current requirement is an architectural bonus, not a reason to abbreviate the diagnostic. Run every sub-requirement in sequence with prior outputs as starting context. The framework exists to find what has not been found yet.

### Cross-requirement elegance

The best architectural moves serve several requirements at once — Grameen's joint liability removed credit-assessment cost (R1), raised repayment (R2) and removed the default reserve (R3). At every requirement ask whether the mechanism also touches another. Finding that it does is the start of the diagnostic, not the end.

### The operating module is not the unit of transaction

The unit of transaction is one sale or one case; the operating module is the structure that gets replicated at scale. Every simulation anchors to the module. The module has a capacity ceiling, fixed costs are module costs spread across transactions, and the primary intrinsic performance curve for module ventures is fixed cost per unit falling as utilisation rises. F2 acquisition design is sized to fill modules, not only to grow volume.

### Answer your own questions (Tom, 5 November 2026)

A question about method, an estimate or how to read a rule does not stop the run and does not go to Tom. Follow `04-Projects/TMTH_Venture_Studio/Forge/WS1/answer-it-yourself-protocol.md`.

### Source discipline — assume and note, audit later

Every input carries a source tier. Tier 1: the venture's own field data or operations. Tier 2: published statistics. Tier 3: a named expert or comparable venture. Tier 4: a reasoned assumption with its logic stated. Do not block design on a missing source: make the most defensible assumption, tag it Tier 4, move on. Source validation is a separate audit step.

### CMO framing for every theory of change

Context (the conditions that let the mechanism fire), Mechanism (how participants reason and react to the resource), Outcome (the proportionate observable change). Theory is peer-reviewed and citable; the hypothesis is the design claim. They are separate fields. See `/theory-of-change-custom` and the Pawson and Tilley dossier.

### Cost models must model the right entity

When a design moves an activity to another party, that party's costs leave the venture's P&L. A cost model that keeps them produces a false cost floor and a false verdict. Two models of the same architecture that disagree usually differ in method (bottom-up activity rates against a top-down budget), not in architecture — reconcile the method before touching the design.

### Cost-shifting is not architecture

An R3 solution creates new value; it does not move an existing cost to an investor, lender or partner, which any incumbent could do. "We found someone else to hold the cost" is not R3. "We converted the cost into a yield" is.

### Do not specify what is not load-bearing

An element is required only if removing it changes the mechanism. Over-specification at R1 constrains every later requirement. Test each specification by removing it.

### Pooling is a variance mechanism, not economies of scale

Where a design pools binary outcomes, the mechanism is the law of large numbers: pursuit becomes rational because the variance that made a single bet unbearable disappears across a portfolio. Cost per unit may not fall at all. Frame it as rational at scale, not cheaper at scale.

### Fee structure is C6 territory

Who pays, how much and when is designed at the amortisation strategy (C6). During F1 the numbers are the C1 cost floor, the C2 customer value curve (from the KMC), willingness to pay and the selling price selected from the surplus (pricing standard 1a, RD-120). The Screen required revenue per customer is none of these. Fee assumptions introduced earlier propagate false precision through every later model.

---
## Notes

- This is a custom skill, protected from Dex updates
- Edit `.claude/skills/architect-custom/SKILL.md` to modify
- **Invoke as:** `/architect-custom`
- **Skill chain this orchestrates:** `/balm-pco-custom` → `/balm-challenge-1-custom` → `/balm-challenge-2-custom` → `/theory-of-change-custom` → `/ive-fin-sim-custom` → `/ive-fit-verifier-custom` → F2 skills → F3 skills
- **Supporting skills:** `/ive-ctm-custom`, `/ive-aom-custom`, `/ive-consistency-audit-custom`, `/ive-research-design-custom`, `/verify-balm-custom`
- IVE source — the canon is a body of co-authored work, not one paper:
  - Simanis, E., Samani, S., Burnett, P. & Stuart, J. (2021). *Introduction to the Integrated Venture Engine.* Cornell SC Johnson College of Business
  - Simanis, E., Manuel, T., Khater, M., Palmer, E. & Bergmann, J. (2023). *Rediscovering Capitalism: How Blue-Chip Builders Created Transformative Impact and Profit.* YNOT Institute Working Paper 1, Queens' College Cambridge
  - Simanis, E., Manuel, T., Khater, M., Palmer, E. & Bergmann, J. (2023). *The Business Architecture: The Hidden Code of Industry Disruption.* YNOT Institute Working Paper 2, Queens' College Cambridge — the Business Architecture Framework
  - Simanis, E. et al. (2024). *The Core Business Archetype* (Jan); *Engineering New Market Ventures* (Apr); *The Market Creator's Dilemma* (Nov)
  - Simanis, E. (2025). *Built to Hold* — the FMOS formula and the 60% line (information only since 24 November 2026; FIT's target is 50%); Simanis, E. & Donohue, K. (2025). *Deciphering the Market Creator's Dilemma.* MIT Sloan Management Review
  - Attribution rule (WS1 feedback log, 5 and 17 Sep 2026): Tom Manuel is a co-author on the 2023 papers; "co-developer of the method" is not supported. TMTH's own additions are the WS1 standards, the VA register, the circle end-state and the direction rule
- Pawson & Tilley dossier: `06-Resources/Methodology/pawson-tilley/dossier.md`
