---
name: ive-writeup-custom
description: Produce the venture's public-facing explainer — a write-up of what the venture is and does, in the style of The Economist. Complex architecture made simple and lucid, with ranged quantitative evidence woven into the prose. Runs at any stage: a raw concept, the PCO, after any single challenge, or over the full CDR — claiming only what that stage's record holds (VA-201).
---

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


# IVE Write-up — The Economist Brief

**Model routing (mandatory default):** per `.claude/skills/shared/ive-model-routing.md` — scope and judge in-session; dispatch the drafting/production step to an Agent-tool subagent with `model: "opus"` and a self-contained prompt (architecture sources by absolute path, output path, this skill's craft rules). Verify the draft in-session. Skip only if Tom says "run inline".

**Purpose:** Produce the thing you hand someone to make them *understand the business in five minutes*. Not a pitch deck, not a model, not a requirements list — an essay in the register of The Economist that takes the venture's architecture and renders it as a clear, honest, lightly wry argument: here is the puzzle, here is the insight that solves it, here is how it makes money, here is what is still a bet.

**When to run:** At any stage. Before R1 (a raw concept or a PCO), write only the short stage write-up in "Stage formats" below. From R1, also the brief. At the END of the architecting process, over the full CDR (R1–R10). But it MUST also be runnable after ANY single challenge — adapting its depth to whatever architecture exists so far. After R1 it explains the cost-floor insight; after R7 it can tell the whole demand-and-access story; after R10 it is the complete venture explainer.

**Output:** A single-file HTML brief in the house design system — headline + italic standfirst + 4–6 short sections of flowing argument, ranged quant woven inline, an understated honest close. Saved to the venture folder, opened in the browser.

---

## IVE framework — where this skill fits

**Integrated Venture Engine (IVE)** is a structured process for building new Core Business Architectures. Source: the IVE canon — Simanis, E. et al. (2021), Cornell SC Johnson College of Business, and the co-authored papers 2023–2025 (Simanis, Manuel et al. 2023; Simanis et al. 2024; Simanis 2025). Full list at the foot of this skill or in `architect-custom`.

**Three nested levels of commercial architecture:**

| Level | What it is |
|-------|-----------|
| **Core Business Architecture (CBA)** | The logic that sets both the cost curve and value curve for an industry. No single company owns it. |
| **Business Form Factor (BFF)** | The essential shape product and operations take given a CBA. The default way the product is made, sold, delivered, and paid for. |
| **Business Model** | A company's unique strategy for outcompeting others within a shared BFF. |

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

**→ This skill: IVE Write-up** — runs after the CDR is complete (or after any single challenge), downstream of all design and verification. It does not design anything. It reads the finished (or partial) architecture and explains it. Its sibling is `/ive-valuation-custom` (which prices the same architecture); together they are the two outward-facing artefacts the architecture produces.

**Design principle — explain at the level the reader needs, not the level you built at.** The architecture was built at-scale and in technical IVE language (CLO, FMOS, BFF, ARM). The write-up translates. The reader does not need the vocabulary — they need the *idea*. A good write-up could be read by an intelligent person with no exposure to IVE and leave them able to explain the business to someone else.

---

## The Economist register — reproduce this precisely on every run

The voice is the point of this skill. Any run must reproduce it. The rules:

1. **Lead with a puzzle or tension, not a description.** Open on the thing that makes this venture interesting — usually a paradox, a market that should exist and doesn't, or a cost that should be impossible to remove. Not "X is a company that does Y." Example shape: *"Every founder is told to write a business plan. Almost none can tell whether the plan is any good. That, it turns out, is a market."*

2. **Authoritative, lucid, lightly wry.** Confident but never breathless. The reader should feel they are in the hands of someone who understands the business completely and finds it quietly interesting. No hype words — banned: *revolutionary, game-changing, disruptive, cutting-edge, world-class, unprecedented*. No exclamation marks.

3. **Mechanism through analogy.** Explain how the thing works by comparing it to something the reader already understands. The venture's own real-business analogues are gifts here — if the architecture has a VA-1 synthesis ("this looks like FICO / Zillow / an insurance float / a clearing house"), use it as the spine of the explanation. The analogy carries the mechanism so the prose does not have to grind through it.

4. **Numbers as evidence, inline.** A figure appears mid-sentence to settle a point, never bolted on as a standalone table. One or two well-chosen pull-figures maximum across the whole brief. Per VA-32 below, every figure is a *range* with its reason. Example shape: *"perhaps £10,000–50,000 a head — a tenth of what the consultants charge, a fraction of the exit value at stake."*

5. **Short declarative sentences. Plain words.** "Use" not "utilise". "Help" not "facilitate". Active voice — the subject acts. UK spelling throughout. Alternate sentence length deliberately: short for the truth, longer to unpack it.

6. **Structure is an essay, not a template.** A headline. An italic standfirst — the one-line summary directly under it. Then an argument that flows across 4–6 short sections, each opening with an *assertion* sub-head (a claim, not a label — "The cost was never the lawyers" beats "Cost structure"). It reads as one continuous argument, not a filled-in form.

7. **A restrained, understated ending.** Close on a quiet observation, not a crescendo. The strongest endings note what is still uncertain, or land a single dry line, and stop. No summary paragraph that restates everything. No call to action.

---

## Two standards baked in (from Forge WS1 backlog)

These are non-negotiable. They are what make the brief persuasive *and* honest — it earns belief by clarity, not by overclaiming.

**VA-32 — ranges, not points.** Every quantitative figure in the write-up is a *range* with a one-clause credibility reason: the anchor, why those endpoints, and what would break it. The Economist voice makes this elegant rather than clumsy — a range with its reason reads as authority, not hedging. *"perhaps £10,000–50,000 a head — a tenth of what the consultants charge"* tells the reader the number, its spread, and why it is plausible in nine words. Never a bare false-precision point ("£27,400 per customer"). A point estimate in this kind of brief signals either naivety or salesmanship; a reasoned range signals command of the uncertainty.

**VA-31 — honesty about what's proven.** The write-up must not present assumed behaviour as established fact. Where a number is something the architecture *predicts* rather than has *observed*, the prose signals it honestly — "should", "the model implies", "if the design holds", "on the architecture's own logic" — without collapsing into a hedge-fest. There is a register between false confidence and timidity: state the prediction plainly, mark it as a prediction once, and move on. The reader trusts a writer who tells them which ground is firm and which is still a bet. A brief that overclaims is found out; a brief that is honest about its bets is the more persuasive document, because the reader stops looking for the catch.

The two standards work together: VA-32 keeps the numbers honest about their precision, VA-31 keeps the claims honest about their status. Apply both on every figure and every causal claim.

---

## Field-hardened rules (v1.1 — from the first two studio runs, 6 Jun 2026)

Apply these before and during drafting. Each fixed a real stumble on a live venture.

1. **Identify the operative architecture before drafting — write only to it.** A venture often carries superseded lineage: an earlier CDR, a unit change mid-architecture (e.g. per-claim → per-transaction), or a same-week structural decision that supersedes earlier framing. First, name the *operative* model vs the superseded lineage. When figures conflict across files, **the latest gate wins, and the SC-inclusive figure overrides the SC-excluded one.** Write to the operative model; mention lineage only as a footnote if useful.
2. **Name and neutralise flattering artefact figures — do not quote them for effect.** Excluding a cost layer (SC, or a guarantee/loss payout) produces an enormous, false-impressive margin. Surface it *as an artefact and debunk it* (this reads as authority), then quote the honest pair instead. Never let the flattering number travel alone.
3. **Red-flag rendering in long-form prose = colour only, not colour+bold** — a bold red number mid-sentence studs the prose. If a figure is *both* a range and a prediction, colour the whole token (range + units). Add one reader-orientation byline before the first red figure explaining the convention.
4. **Figure budget flexes for margin-driven ventures.** The "one or two pull-figures" rule holds everywhere *except* the single section where the margin spread *is* the thesis — there, use as many inline figures as the artefact-neutralisation (rule 2) requires. Keep the rest of the piece spare.
5. **When a venture has two strong puzzles, lead with the R1 one and use the F3 reframe as the second-act turn.** The "the customer was never who you thought" F3 reframe usually makes a stronger mid-piece pivot than a competing opener.

---

## Stage formats — what a write-up may say at each stage (VA-201, RD-103, 18 November 2026)

Tom, 18 November 2026: "Yes, send to R&D", on the question of a standard write-up for a new venture concept. This section is that standard. It covers every stage, from a raw idea to the full design record.

**The question at every stage:** what has the record at this stage shown, and what is still a guess? A write-up claims only what its stage's record holds. A later stage adds parts; it never removes the earlier ones, except that gate 3 and the full stage have their own shapes (VA-201 amendments 3 and 4).

**One opening for every stage** (Tom's template, RD-101, 11 November 2026):

> Today, [the paying customer, counted] try to get [outcome] by [routine].

The second sentence changes with the stage, as the table says.

| Stage | Record it reads | Second sentence | Parts it must have, in this order | It must not claim |
|---|---|---|---|---|
| **concept** (before the PCO) | the note that names the idea | "We think there may be a better way: [the idea in one sentence]. Nothing has been designed yet." | the opening · **The trouble:** one cause, and the loss to the customer, in pounds where a source gives it, red where not · **The idea** · **What we do not know yet:** at least the group size and the loss, if either is unsourced · **Next step:** the PCO session | a price, a fee, a margin, a cost floor, revenue, "we've invented" |
| **pco** | the PCO brief | as concept | the concept parts, plus · **How many:** the group size with its source · **What it costs them:** the loss per member, with its source, and how many times the loss exceeds the price needed to pay back the investment · **Left out:** the next-broader case, and the delivery difference that left it out | as concept |
| **r1** | the R1 record | "We've invented an alternative: [the new routine and the cost it removes]." | the pco parts, plus · **The cost floor:** as a range, with the cost that binds · **Does it pass:** the gate that decides it, and if it fails, by how much, in words | a customer gain larger than the PCO's loss, anything about why the advantage lasts |
| **f1** (R1 to R3) | the record through R3 | as r1 | the r1 parts, plus · **One transaction:** who pays whom, how much, where the money goes · **How big:** market count × price = the most it could earn · **What decides it:** the one figure and the value at which it stops working | anything about why the advantage lasts |
| **gate3** (gate 3, after architecting) | the full design record | as r1, in the situation | a decision memo: see **Gate 3** below | nothing beyond the record |
| **full** (gate 4, into build: R1 to R10, after C10) | the full design record and its verification | as r1, inside the answer, after the question | a pyramid: see **The full stage** below | nothing beyond the record |

**Gate 3, after architecting — a decision memo (VA-201 amendment 4, 18 November 2026).** Tom, 18 November 2026: "we need something for after architecting, where all ventures are stuck now. question is: is it worth gathering more data". The design record is complete, but its result rests on figures nobody has measured. The reader is Tom as investor, and he has one question: what should we do with this venture now? The memo answers it with one of four recommendations: **build**, **gather evidence** on one named unknown ("find out" is the plain form), **redesign**, or **stop**. Stop is a proper answer. The memo recommends; Tom decides (theory: Minto, *The Pyramid Principle*, 1987; value of information, Howard, 1966; decision gates, ISO/IEC/IEEE 15288, decision management). The proof stays in the design record. The shape, in this order:

1. **Headline.** One `# ` line, 25 words or fewer: the recommendation and the reason for it.
2. **Situation.** The opening "Today, …" with today's routine and its cost, with a source. Then the design: "We've invented an alternative: …" with its result in numbers.
3. **Complication.** What the result rests on that we do not know yet.
4. **Question.** "What should we do with [venture] now, given its aim of [the aim's figure] (source: PCO brief, [date])?"
5. **Answer.** Opens with the recommendation, the same one as the headline ("Gather evidence on …", "Build …", "Redesign …", "Stop …"), and repeats the aim's figure.
6. **Two to four key lines.** Each is a `## ` heading that gives a reason for the recommendation in one sentence of 6 to 25 words. A reason, never a step of the work: "Take-up decides the case, because the form needs about 65 in 100 hires", not "Assess take-up". Under them, these parts, each under the key line it supports:
   - **decides:** the one unknown that decides the case, and the value at which the answer changes
   - **others:** why the other unknowns do not change what we do next, in numbers
   - **test:** the cheapest test that would settle the deciding unknown, with its cost in hours, days, weeks or pounds; mark an estimate as an estimate
   - **changes:** what each result would make us do, as "If …, we … . If …, we …"
7. **`## What we do not know yet`,** then the next step, which says "Tom decides".

Each paragraph carries a hidden marker, `<!-- part: name -->`. The names: routine-today, design, complication, question, answer; decides, others, test, changes; unknown, next. The memo is 500 words or fewer; the markers are not counted. The plain-writing rules below apply. Worked example: `04-Projects/TMTH_Venture_Studio/R_and_D/rd-103/probes/base-gate3-reference.md`.

**The full stage, gate 4 into build — a pyramid (VA-201 amendment 3, 18 November 2026).** Tom, 18 November 2026: "want discontinuous change to venture concept write up - using pyramid principle vs essentially just working out way through the requirements, something which Minto warns against", and "the question is: can this venture achieve its investment case". This replaces amendment 1's order, which took the reader through R1 to R10 in turn. That order followed the work, not the reader. Minto puts the answer first, then the few points that support it, each group one kind of idea, in a logical order (theory: Minto, *The Pyramid Principle*, 1987). The parts are the same as before; their place changes. The shape, in this order:

1. **Headline.** One `# ` line: the answer to the question, 25 words or fewer, with the aim's figure and a verdict word ("reaches", "falls short", "clears" or "only if").
2. **Situation.** What the reader already accepts. The opening "Today, …" with today's routine, step by step, with numbers · how many, with its source · what it costs them, with its source · what is left out.
3. **Trouble.** Why the cost stays: what in today's routine stops anyone inside it from removing the cost.
4. **Question.** "Can [venture] achieve its investment case: [the aim's figure, by when, at what return] (source: PCO brief, [date])?"
5. **Answer.** Opens "Yes", "No" or "Only if". Then "We've invented an alternative: …". Then the form's figure beside the aim's figure, with "reaches", "falls short" or "clears", and the one figure that decides it, with the value at which the form stops working.
6. **Three key lines.** Each is a `## ` heading that states a point in one sentence of 6 to 25 words, never a label. Each answers the question the answer raises in the reader. In this order:
   - **Customers switch** (why will they change?): the new routine · one analogy, a business or setting the reader already knows · the cost it removes: name the key monetisable cost from R2 and the step in today's routine that causes it, say that step no longer happens (in the words "no longer"), and give the cost before and what is left · why they want to try it (R4) · why nothing stops them using it (R5) · how they pay: who pays whom, how much and when, and why that leaves no buy block (R6).
   - **It earns enough at enough volume** (does the money work?): the cost floor as a range, with the cost that sets it · whether it passes its gate, and by how much if not · how big: count × price = the most it could earn · what decides it.
   - **The position holds for the investment period** (will it last?): who controls access to the customer and why they join (R7) · how the key supplier input stays replaceable (R10) · the key resource and how it is protected (R9) · what a customer gives up by leaving, in numbers (R8).
   Write the point the record supports, not the topic. If the record shows the form earns enough only at high take-up, the key line says that.
7. **`## What we do not know yet`,** then the next step.

Each paragraph carries a hidden marker on the line above it, `<!-- part: name -->`. The names: routine-today, how-many, costs-them, left-out, trouble, question, answer; new-routine, analogy, cost-removed, want, use, pay; cost-floor, pass, how-big, decides; partners, suppliers, resource, switching; unknown, next. The markers let the check find each part, so the prose needs no labels. Worked example: `04-Projects/TMTH_Venture_Studio/R_and_D/rd-103/probes/base-full-pyramid.md`.

**Write it plainly (Matt Lerner's style guide; Tom, 18 November 2026: "use the Matt Lerner process to make writing less AI").** The check fails gate 3 and the full stage on any of these:
- a label at the start of a paragraph ("How many:", "**Want:**"): start with the point
- an em or en dash: use a full stop or a comma
- an AI tell from `.scripts/check-voice.py`, such as "rather than", "not just X but Y", "in short:", a hedge such as "arguably", or a noun where a verb would do ("make a decision")

A person also reads for the rules a check cannot test: a named actor as the subject, with the verb close behind it; the key information at the end of the sentence; each pronoun pointing to one named thing; no sentence that announces what the next one will say. Checklist: `06-Resources/Dex_System/AI_Tells_Checklist.md`.

**The aim comes from the PCO (Tom, 18 November 2026: "aim comes at PCO").** The PCO brief sets the problem and the investment parameters, and from them the required cash flow a year (or, where Tom has set it, the venture's objective cash flow). Every full write-up therefore has an aim: copy it, do not set a new one. The write-up is judged on whether a cold reader can tell from it if this form reaches this aim, and what that depends on. Canon: need and goal come before concept and form (Crawley, *System Architecture*, 2015; ISO/IEC/IEEE 29148, stakeholder needs before solution).

Quantify wherever the record gives a number: these parts must hold one — routine-today, how-many, costs-them, question, answer, cost-removed, pay, how-big, decides, switching. Where a claim is not self-evident, cite the theory behind it as "(theory: Name, year)"; the parts under each key line must cite at least one. A theory explains why the mechanism should work; it is not evidence that it does.

**Rules for every stage:**
- The first line is `STAGE: [concept | pco | r1 | f1 | gate3 | full] · record: [file] · [date]`.
- The opening counts the paying customer with a source. Before the PCO, an unsourced count is red and appears again under **What we do not know yet**.
- RD-101's rules 1 to 12 apply where their parts exist: one subject, the customer who pays; a sourced count, never a planning figure; one cause in **The trouble**; no method labels in the text.
- If the record failed its gate, the write-up says so before **What decides it**, in plain words.
- Length: concept up to 200 words, pco up to 300, r1, f1 and gate3 up to 500. The full stage may add the Economist brief (the workflow below) and, once there is an ask, a pitch deck (`/venture-pitch-deck-custom`).
- Save as `{venture-slug}-writeup-{stage}-YYYY-MM-DD.md` in the venture's folder. Run the stage check, exit 0 required:

```bash
python3 .claude/skills/ive-writeup-custom/scripts/check_writeup_stage.py <file>
```

**Which tool at which stage.** concept and pco: this section only; the Economist brief needs a mechanism to explain, and none exists before R1. r1 onwards: this section, and the Economist brief scoped by Section 1. A pitch deck needs an ask, so not before f1.

**Canon anchor.** Each technical review expects each document at a set level of maturity, and a document is judged against the level its review expects (IEEE 15288.2, technical reviews; ISO/IEC/IEEE 15288 §6.3.6, information management). The stage table is that rule for the write-up. The opening sentence has no SE analogue: it is venture-specific.

---

## Workflow — numbered sections

Work through these in order. Sections 1–2 are reading and diagnosis; 3–6 are the draft; 7 renders it.

### Section 1 — Inputs and scope

Read the venture's design record before writing a word.

- Read the **VDR / CDR** (the requirements record) — e.g. `04-Projects/{venture-slug}/...-cdr-package-{date}.html` or the VDR markdown.
- Read the **fin-sim** if one exists (`...-fin-sim-at-C[N].html`) — this is where the ranged economics come from.
- Read the **CTM / AOM** if present — for how the venture actually delivers and who does what.
- Identify **what architecture exists** — which requirements are solved (✓). This sets the scope of the write-up:
  - **After R1 only:** explain the puzzle and the cost-floor insight (the CLO and its workaround). No moat claims, no demand story.
  - **After F1 (R1–R3):** the full economics story — cost floor, customer value, selling price, working capital. The brief can now say what it costs, what it earns, and why the margin exists.
  - **After F2 (R4–R7):** add the demand-and-access story — why customers come, how they are reached.
  - **Gate 3, after architecting, before any build decision:** write the decision memo — the recommendation (build, gather evidence, redesign or stop); the design and what it rests on; the question what to do now; the answer; two to four reasons. See **Gate 3** above.
  - **After F3 / full CDR (after C10), going into build:** write it as a pyramid — the headline answer; today's routine and the trouble with it; the question whether the venture can achieve its investment case, set at the PCO; the answer; then three key lines (customers switch, it earns enough, the position holds). See **The full stage** above.

State the scope explicitly to yourself before drafting: *"This brief covers the architecture through R[N]. It can honestly claim X; it must not yet claim Y."*

### Section 2 — Find the puzzle

The brief opens on one tension — the thing that makes this venture interesting. Find it before writing.

The richest source is almost always **R1**: the broken boundary condition, the CLO, the cost that the conventional architecture cannot remove. That is usually a genuine puzzle — *why does this obviously valuable thing not already exist at scale?* The answer ("because the conventional way to do it costs more than anyone will pay") is the tension the whole brief resolves.

Other sources, depending on what's built:
- A market that exists on one side but not the other (a value the customer clearly wants but cannot buy affordably).
- A cost everyone treats as fixed that the workaround makes variable, or removes.
- An analogue from another industry that the reader will recognise as having solved exactly this.

Write the puzzle as a single sentence. If it does not contain a tension — something that *should* be true but isn't, or *shouldn't* be possible but is — keep looking. A description is not a puzzle.

### Section 3 — Draft the standfirst and headline

- **Headline:** short, concrete, slightly oblique. Names the venture's *idea*, not the venture. It can carry the tension.
- **Standfirst:** one italic sentence directly beneath, summarising the argument the brief will make. The reader should be able to read only the headline and standfirst and come away with the thesis. This is the brief's BLUF — it goes in the navy panel treatment if it is the single most important sentence (see Output).

Draft these now, even roughly — they discipline the argument that follows. Refine them last.

### Section 4 — Build the argument

Across 4–6 sections, in roughly this order (drop any the architecture doesn't yet support):

1. **What the venture is.** Resolve the puzzle from Section 2 by naming what the venture actually does — plainly, in one or two sentences, before any mechanism.
2. **The insight that makes it work.** The workaround / BFF — the structural move that removes the bottleneck. Explain it through the analogue (Section 3 register, rule 3). This is the heart of the brief: the reader should finish this section thinking *"oh — that's clever, and obvious in hindsight."*
3. **How it makes money.** The ranged economics, woven in (VA-32). Cost floor, the price the value supports, the margin between them. Inline, never tabled.
4. **Why it defends itself.** Only if F3 exists — the moat (R9), switching cost (R8), supplier replaceability (R10). If F3 isn't built, say nothing about defensibility, or note in one honest line that it is not yet designed.

Each section opens with an assertion sub-head. The sections connect — each picks up where the last left off. No section stands alone as a labelled box.

### Section 5 — Integrate the quant (VA-32)

Pass back over the draft. For every number:
- Is it a **range** with a one-clause reason? If it's a point, convert it.
- Is it **inline**, settling a point mid-sentence — not sitting in a table? If tabled, dissolve it into prose.
- Are there **too many**? Cut to one or two pull-figures. A brief with a number in every sentence reads like a spreadsheet with delusions; the Economist uses figures sparingly, for impact.
- Does each range's reason name the **anchor and what would break it**? (e.g. "anchored to the consultants' day-rate; breaks if the AI can't carry the analysis unsupervised.")

### Section 6 — The honest close (VA-31)

Two moves, in the understated register:
- **What's true:** what the architecture has actually established — the firm ground.
- **What's still a bet:** the load-bearing assumption the venture has not yet observed, stated plainly as a prediction the design *makes* rather than a fact it *has*. Often this is the single number from the fin-sim's pivot trigger, or the behavioural assumption the workaround depends on.

End on a quiet observation. Not a crescendo, not a call to action. The strongest close names the open question and stops — it leaves the reader thinking, which is more persuasive than leaving them cheering.

### Section 7 — Render as HTML

Produce the single-file HTML brief in the house design system (tokens below). Save it, open it, report.

---

## Output

A single-file HTML brief: **headline + italic standfirst + 4–6 sections (assertion sub-heads) + ranged quant inline + honest close.** Long-form Economist prose set in **Lora**; UI, headline, and sub-heads in **DM Sans**.

### House design system — key tokens (apply exactly)

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=Lora:wght@400;600&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #f5f4f1; --surface: #ffffff; --text: #0f1923;
      --text-secondary: #4a5568; --text-muted: #718096;
      --border: #dde1e7; --accent: #1f4fa8; --accent-light: #e8eef8;
      --panel-bg: #0f2744; --panel-text: #ffffff;
      --red: #c0392b;
      --font-ui: 'DM Sans', system-ui, sans-serif;
      --font-body: 'Lora', Georgia, serif;
      --width: 960px;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { background: var(--bg); color: var(--text); font-family: var(--font-ui); font-size: 17px; line-height: 1.6; }
    .container { max-width: var(--width); margin: 0 auto; padding: 48px 32px 100px; background: var(--surface); }
    .red { color: var(--red); font-weight: 600; }
  </style>
</head>
```

**Layout rules:**
- Container max-width **960px**, base font **17px**, line-height **1.6**.
- No government styling. Custom CSS only. Google Fonts via CDN (DM Sans + Lora).
- **Headline** in DM Sans 600, ~30px. **Standfirst** in Lora italic, ~18px, `--text-secondary`, directly beneath.
- **Body prose** in Lora (this skill is long-form — use Lora for paragraphs, not DM Sans). Sub-heads in DM Sans 600.
- **The single most important sentence** (usually the standfirst's thesis, or the one line that captures the whole business) gets the **navy panel** treatment: `background: var(--panel-bg)`, white text, no border-radius. One panel maximum.
- Sharp corners throughout. No tables for the quant — the numbers live in the prose.
- **Flag any assumed/placeholder figure in red** (`#c0392b`) so it is visibly distinct from grounded numbers — consistent with VA-31. A red number is a number the architecture predicts but has not observed, or a stand-in awaiting real data.

**File location:** save as `{venture-slug}-brief-YYYY-MM-DD.html` in the venture's folder (e.g. `04-Projects/{venture-slug}/`). Open in the browser after saving.

---

## Quality checks before closing

- **Puzzle test:** does the brief open on a tension, not a description?
- **Five-minute test:** could an intelligent reader with no IVE exposure finish it and explain the business to someone else?
- **VA-32:** is every figure a range with a reason, inline, and are there no more than ~two pull-figures?
- **VA-31:** is every predicted behaviour marked as a prediction once, and is no assumption dressed as a fact?
- **Register:** zero hype words, zero exclamation marks, UK spelling, active voice, short sentences?
- **Close:** does it end quietly on the open question — not a crescendo or a call to action?
- **Scope honesty:** does the brief claim only what the built requirements support? (No moat story if F3 isn't designed.)
- **Decision memo (gate 3):** read only the headline and the key lines. Could Tom decide from them alone? Is each key line a reason, not a step of the work? Would the recommended evidence change the decision either way? (VA-201 amendment 4.)
- **Pyramid (full stage):** read only the headline and the three key lines. Do they answer the investment-case question on their own? Does each paragraph under a key line support that key line and no other? (VA-201 amendment 3.)

---

## Notes

- This is a custom skill, protected from Dex updates
- Edit `.claude/skills/ive-writeup-custom/SKILL.md` to modify
- Invoke as: `/ive-writeup-custom`
- Related: `/ive-valuation-custom` (prices the same architecture) · `/architect-custom` (the design front door that produces the CDR this reads) · `/verify-venture-custom` (integrity scoring of the architecture)
- Reference for the house HTML system and an example CDR to write up: `04-Projects/TMTH_Venture_Studio/Forge/forge-cdr-package-2026-06-06.html`
- Standards source: Forge WS1 backlog (VA-31, VA-32) — `04-Projects/TMTH_Venture_Studio/Forge/WS1/`
- IVE source — the canon is a body of co-authored work, not one paper:
  - Simanis, E., Samani, S., Burnett, P. & Stuart, J. (2021). *Introduction to the Integrated Venture Engine.* Cornell SC Johnson College of Business
  - Simanis, E., Manuel, T., Khater, M., Palmer, E. & Bergmann, J. (2023). *Rediscovering Capitalism: How Blue-Chip Builders Created Transformative Impact and Profit.* YNOT Institute Working Paper 1, Queens' College Cambridge
  - Simanis, E., Manuel, T., Khater, M., Palmer, E. & Bergmann, J. (2023). *The Business Architecture: The Hidden Code of Industry Disruption.* YNOT Institute Working Paper 2, Queens' College Cambridge — the Business Architecture Framework
  - Simanis, E. et al. (2024). *The Core Business Archetype* (Jan); *Engineering New Market Ventures* (Apr); *The Market Creator's Dilemma* (Nov)
  - Simanis, E. (2025). *Built to Hold* — the FMOS gates; Simanis, E. & Donohue, K. (2025). *Deciphering the Market Creator's Dilemma.* MIT Sloan Management Review
  - Attribution rule (WS1 feedback log, 5 and 17 Sep 2026): Tom Manuel is a co-author on the 2023 papers; "co-developer of the method" is not supported. TMTH's own additions are the WS1 standards, the VA register, the circle end-state and the direction rule
