# Run verification standard — v0.7 draft

**Version: content v1.0** (D3, ruled by Tom, 30 November 2026: "I decide it. 1.0 is right."). Cite this standard as v1.0. The title stays "v0.7 draft" only so the R-W104 check still reads it. Citations of v0.8 elsewhere mean the date FIT's test entered item 30, not the version in force.

**In force from 24 November 2026: item 30 reads FIT Startup's test.** Tom, 24 November 2026: "Fit for everything pls", then "Happy to adopt recommendations above too". Item 30 now passes on FIT's two measures: margin of safety 50 per cent or more and customer return 50 per cent or more (300 per cent or more where large sums are at risk upfront), on the FIT reading at the design's stated at-scale volume. Our 25 per cent all-worst tests, test (b) at 10 per cent and the RB5 bar at 25 now print and decide nothing. FIT's words robust, compromised and flawed print with every reading. The bolt-on test is item 32. The title stays "v0.7" so the R-W104 check still reads it; the content is v0.9. Change record rows of 24 and 25 November 2026.

**Content v0.9, 25 November 2026: a chosen price may count, as in FIT.** Tom, 25 November 2026: "What does FIT start-up say on this? We want to align Head of Verification with that methodology", then "Yes, rule now". Item 30 may now read a price the design chooses, under five conditions in "The price a design charges". Value rests on a source or benchmark with its grade, customer return and margin of safety meet FIT's bars at the cautious ends, comparable spending is named, and the price is in the risk register for Simulate to test. Each requirement's gate reading now prints only. No bar moves.

**Content v1.0, 25 November 2026: nothing fails a design where FIT goes on.** Tom, 25 November 2026: "Can you also now scan head of verification for any other ways it deviates from FIT and is causing unnecessary failures?" A fresh agent found 17 places. The Head of Verification checked each one against FIT v14 (the saved copy, `06-Resources/IVE/FIT_Startup_snapshot_2026-11-04/landing_page_v14.html`) and fixed 13. FIT's risk register is "Deliberately NOT a gate: progress is never blocked" (FIT v14, line 10760). So from v1.0:
- only the staff test sends a requirement back (item 32, narrowed)
- items 16 and 31 lose their stars and print as evidence checks
- "a borderline is a fail" is deleted, so exactly 50 per cent passes, as FIT's "≥50%" says
- "robust" prints and is no longer a separate condition
- RB4 lets Simulate research fill an input with no data, and RB6 becomes part of the item 28 scoring
- an open flag goes in the risk register and no longer stops a pass
No bar moves: 50, 50 and 300 stand, and so does the £1.4 million profit bar for KR 4.10. Tom may object, and the change then comes out.

**Date:** 25 November 2026 (v1.0 content: the FIT scan, on Tom's question of 25 November 2026; v0.9 content: a chosen price may count in item 30, and gate readings print only, on Tom's ruling of 25 November 2026). Earlier: 24 November 2026 (v0.8 content: FIT's test in item 30, on Tom's ruling of 24 November 2026); 21 November 2026 (v0.7 amended the same day: a "ready to build" pass, earned on sourced ranges at a 25 per cent margin, ahead of "verified", on Tom's ruling of 21 November 2026; v0.7: three stages, "verified" after prototypes and "validated" after a full pilot, on Tom's ruling of 21 November 2026; v0.6: 11 November 2026, item 30 on Tom's ruling on RD-095; v0.5: 6 November 2026; v0.4 and v0.3: 6 November 2026; v0.2: 5 November 2026; v0.1: 2 November 2026) · **Owner:** Head of Verification (studio) · **Asked by:** Tom ("we need to build a verification checklist for these runs … for the whole IVE / FIT start-up process. Need to have a logic model completed too") · **Status:** draft. Item 25 amended 6 November 2026 (rulings on RD-069 below). v0.5 returns item 30 to the IVE test. Tom, 6 November 2026: "lets stick to ours"; on the plan that FIT Startup "isn't used for verdicts": "Nice - go for it"; and "Yes, IVE pass". Tom may object to any other change in the change record, and the change then comes out.

**Why it exists (fact):** the design check (`verify-venture-custom`) tests completeness, consistency, discipline and synthesis. The margin check tests units, periods and band order, and says of itself: "This verdict is arithmetic on declared inputs. It is not evidence that any input is true of the world." Nothing tested the inputs, and nothing required the logic model as one output. the client venture pass 2 passed every check with a cost of goods of £350 that had no breakdown.

**How to use it:** run after the consistency audit and before the integrity score. Record every item as PASS, FAIL or NOT APPLICABLE, with the file and line it refers to. Items marked ★ stop a run being called "verified" if they fail. From v1.0 (25 November 2026) four items carry a star: 18 and 24, which test FIT's own readings and their inputs; 28, the scorer's independence; and 32, the staff test. Every other item prints and corrects the record; it does not fail the design.

## Stage 0 — Intake

1. The entry is stated: named business (enters at C1, sub-requirement 1) or founder idea (starts from the opportunity statement).
2. The customer, the outcome they need and how they get it today are each named with a source.
3. Investment limits are stated, each marked as given or assumed.

## Stage 1 — Opportunity and starting design

4. The broadest credible use case is tested before narrowing.
   - Founder idea: the use-case shortlist (`balm-pco-custom`).
   - Named business, or any other Path C entry: the levelled form only (`balm-pco-custom` Step 2d, `architect-custom` Step 0). No shortlist, and no question to the user.
   - The levelled record states the line taken, the job in the buyer's terms and the levelled case. It also states the next-broader case and the delivery difference that excludes it.
   - Where a whole company is named, the line is the largest by revenue, or the record gives the reason for departing from that default.
   - A record with no next-broader case fails. A later pass that narrows further carries the record forward and states the narrowing.
5. The conventional business it competes with is described with its real costs.
6. At least two alternative designs were generated and ranked before C1, with the reason for the choice.
7. A research plan names the fieldwork that would confirm the key cost and the key value input. A desk-only run states what that fieldwork would be, who it is with and what it costs.

## Stage 2 — Each challenge, C1 to C10

8. The block is identified with evidence, not asserted.
9. A named theory (author, year) says why the fix works: how, for whom, under what conditions.
10. The strategy follows from the theory — not chosen first and justified after.
11. The design choice is the smallest one that solves the block.
12. The customer model and operating model are updated, and the change is visible.
13. The cost or value line the challenge removes or adds is named, with its amount in £.
14. The margin test is re-run on the updated models, reporting central and worst case.
15. The challenge names which earlier challenges its move also serves, and how.
16. Every cost added is built from the bottom up: item, driver, volume, unit price. One figure for several items fails. Every item named in a description has its own price. Both ends of every band have a basis: a published source or, where a recorded search finds none, a labelled assumption that states how the figure was reached. Such a line stays at the lowest evidence grade and shows red. If the scorer finds a published price with a short search, the item fails.
    **From v1.0 (25 November 2026) this item has no star.** FIT asks for an estimate or a benchmark (FIT v14, line 4274), and its risk register blocks nothing (line 10760). A fail here is a correction to the record, not a fail of the design. The scorer puts in the published price it found and reads item 30 again on the corrected figure. A missing cost line leaves FIT's full unit cost incomplete, so the word is "provisional · desk figures · missing cost line: [name]" until the line is in. Only a corrected figure that takes a FIT measure under its bar changes the word.
    **Acquisition lines (VA-203, 21 November 2026).** Every customer group the design record names, each payer and each user, has its own acquisition cost line (VA-203, the `ACQUISITION LINES` block from C4). The line gives reach and channel, close rate, sales cycle and £ per approach. The scorer makes the list of groups from the design record, not from the block, and names each group with no line. A missing line fails the item; before C4 closes it reads "owed at C4". A line that raises the venture's own capital is not the line of an investor customer group.
    **Cost moved onto the venture (21 November 2026).** Where a design lets the customer pay later, pay on success or pass a risk to the venture, the record has a line for each cost that moves. One line is the working capital to fund the gap, with its period and its cost of money. Another is the losses from customers who do not pay or jobs that fail, with a rate and its basis. A sentence saying the venture carries the cost, with no line, fails the item. This applies the pay-on-success ruling of 6 November 2026 to every design.
17. The deciding input for this challenge is named, with its evidence grade.

31. R1 form space (VA-185). **No star from v1.0 (25 November 2026).** FIT asks R1 for a workaround strategy, not for a record of the search (FIT v14, R1 from line 3791). A missing or incomplete block is a correction to the record. A form the block leaves out prints and goes to the form ledger. The design is not failed for it. R1's record carries a `FORM SPACE` block and `balm-challenge-1-custom/scripts/check_form_space.py` exits 0 on it. Exit 0 is needed and is not enough. The scorer also reads the record by hand and prints this block. Any "no", "missing" or "over" fails the item and names the row.
    ```
    FORM SPACE READ — item 31
      check_exit: 0
      earlier_records_read: [the scorer's own list under the search scope below, parts (a) to (d), and the forms it found] → matches the block's earlier_records, yes or no
      earlier_forms: [each risk or ownership form they hold → its row, or "missing"]
      attempts_per_map: [map → number of tested rows; "over" if four or more while a row with another map is open]
      screening_reasons: [each screened-out row → reason holds, yes or no]
      loop_count_matches_record: yes | no
      actors_distinct: yes | no
      widest_rejection: "[the widest sentence of rejection in the record, quoted]" → within rejects and rejects_family, yes or no
    | form | map_matches_record | fits_theory | reason |
    ```
    The block is filled row by row, before any reading of whether the form is good. `earlier_records_read` comes from the scorer's own search, not from the record's field, and names where it searched. `earlier_records: none` passes only if that search finds nothing. `fits_theory` is read against the `allows` part of the block's `theory` line. A row that fits the words of `allows` but not the theory it names reads "no".

    **Search scope (RD-104, as amended by the Head of Verification, 19 November 2026).** The search reads `.md` and `.html` files under `04-Projects/TMTH_Venture_Studio/` and `07-Archives/`. A file names the venture when its first heading holds a name of the venture. The builder prints the names it used. The reader adds any other name the records give the venture. The search covers four places and no fewer:
    (a) every row in tables A, B and C of `Operations/form-ledger.md` whose "form and stream" cell names the venture, and each file such a row cites, one step only. A cited path that cannot be found is printed as "cited, not found";
    (b) every file that names the venture, whatever its file name, kind or date. This takes in opportunity statements, R1 to R10 and C1 to C10 records, design records, pivot and loop-back records, money models and fit readings, back to the venture's first record;
    (c) within (b), each file that holds a FORM SPACE block, marked as such;
    (d) every ledger row for another venture whose customer cell matches this record's customer. The builder prints the words of this record's customer line it matched on, and each matched row with the matching words quoted.
    No date limit. Out of the search: the folder that holds the record under test; method files, which are `Forge/WS1/` except `Forge/WS1/runs/`, and `R_and_D/`; copies under `Gathered/`; files whose name holds `aom`, `ctm` or `.bak`; files of any other type, such as diagrams, model files and PDF copies.
    The builder prints the full list under `earlier_records`, each entry with its part letter. The reader makes the list again on their own and compares. A file or ledger row on the reader's list and missing from the builder's fails the item. A row the reader matches under (d), with the words quoted, that the builder did not match also fails the item.
    A form the reader finds anywhere, inside or outside these places, that the block does not account for fails the item. If the reader found it outside the places, the reader also sends the place to the Head of R&D as a gap in this scope.
    The listing aid `R_and_D/rd-104/list_item31_scope.py` is not sealed. On 19 November 2026 its part 2 keeps only files whose names carry certain marks, which is narrower than (b): for Forge v10 it lists 37 files where (b) gives 280. Until the Head of R&D changes it to (b), a list made with it alone does not meet this item.

## Stage 3 — The logic model (required output)

18. ★ One table, one row per requirement: ten rows on an IVE record (C1 to C10), nine on a FIT record (FIT's nine profit bottlenecks, R1 to R9; FIT calls the table the market architecture logic model). Columns: block → theory → strategy → design choice → effect on cost or value (£ per unit) → margin after → deciding input and evidence grade → links to other challenges. Saved as `outputs/logic-model.md`.
19. Read top to bottom, the cost and value columns add up to the final cost floor and price ceiling. Any gap is named and sized.
20. Every claim in the business case traces to a row. Every feature of the design record also traces to a row (21 November 2026). The scorer lists the features from the design record, not from the logic model, and names each feature with no row. A feature with no row fails the item, because it adds cost that no strategy explains.
21. The assumptions that would break the chain are listed separately, each with the test that would settle it. The list names every single partner, gateway, supplier or person that the design cannot operate without (21 November 2026). Each one has the test that would settle whether it holds, and what the design does if it goes. A single point of failure that the scorer finds in the design record and the list leaves out fails the item.

## Stage 4 — The whole design

22. The consistency audit passes; every soft finding is resolved or carried as an open item with an owner.
23. The financial simulation is rebuilt after C10, and its figures match the challenge files.
24. ★ Deciding inputs: the three inputs that move the margin most (one at a time) are listed. Each has a published source, or the run names the measurement that would replace the assumption, who would do it and what it costs. An assumed input that sets both price and ceiling is flagged.
25. The worst case is a real scenario: every input at its worst end in one table; for each pair, whether they move together, apart or are unrelated; where unrelated, a likely-bad case is reported beside the all-worst case; the single input that comes closest to fixing it is named. The worst end of each input is found for this reading (form, basis, test) by search, with one-fact and computed inputs held together, and is not carried from another form or basis. The search states its method and what it can miss. Where the ends differ by test, the one table has a column of ends for each test.
26. Sources fit their use: each is checked for what it measures and for whom ("source OF what, current FOR what"), dated, graded, and every assumed figure shows in red in the business case.
27. Phase II: the margin at the conservative case is 60 per cent or more. (Source: Simanis and the IVE criteria registry, for Phase II capital only. It is not a FIT figure, and it has no star.) If not, the run states which input would have to move, and by how much.

## Stage 5 — Independence and output

28. ★ Scoring and this checklist are run by a different helper from the builder, without its notes. It re-computes the central and worst-case margins from the inputs, without reading the run's results. It also re-computes the FIT reading that item 30 decides on: the required price solved at the target return, the margin of safety and the customer return at the cautious ends, at the stated at-scale volume (24 November 2026). Where the scorer cannot reproduce the builder's FIT reading from the inputs, the scorer's own figures stand and item 30 reads them; the gap prints. The scorer's own figures are those it computes on the record's stated conventions, by the first bullet below (30 November 2026). The star holds for independence only: a score made by the builder, or by a helper that read the builder's results or notes, fails this item (v1.0, 25 November 2026). From v1.0 the scorer also runs the RB6 check as part of this scoring.
    - **The record's stated conventions come first** (30 November 2026). Before assuming any model convention (ramp, tax, processing deduction, terminal value, discounting, churn, floors on shared cost), the scorer searches the record's inputs and stated conventions for it. The search does not open the builder's results or notes, so the star on independence holds. A convention the record states gives the main reading. The scorer's own convention may print beside it as a sensitivity. Where the search finds nothing, the scorer uses its own convention for the main reading and prints the files it searched. The scorer still re-computes every figure itself.
    - **A claim about the record is checked at file and line before it prints.** A claim that the record lacks something, or that a figure does not match, is searched across every record file, not only the file in hand. This applies to the scorer and to this seat.
    - **A gap over 5% is reconciled.** Where the scorer's required price differs from the record's engine by more than 5%, this seat reruns the record's engine. It then changes one convention at a time towards the scorer's, and prints the effect of each before issuing the verdict. Item 30 then reads the scorer's figures on the record's conventions; the record's engine figure and any gap left unexplained print beside them. Example: Forge provisional D, `runs/2026-11-30_forge-provisional-d/verdict.md`.

32. ★ The staff test, and other bolt-ons (FIT, adopted 24 November 2026; narrowed in v1.0, 25 November 2026). For each requirement's strategy, the scorer asks FIT's question: what about the product itself changed? (FIT v14, line 4604.)
    - **The staff test (★).** At R3, R4, R7, R8 and R9, a strategy that works only by adding staff or a team for each unit sold is sent back to Derive. The record reads "not verified · unfinished, Rn" until it comes back. This is the only send-back in the checklist.
    - **Read FIT's key question for the requirement before reading the short form above** (30 November 2026). The scorer and this seat quote the question and answer it from the record, at file and line:
      - R3: "Does the product concept make the Gateway's participation rational and self-reinforcing by design — without operational agreements or relationship management?" (FIT v14, line 4608)
      - R4: "How does the product concept make the Key Efficacy Doubt visible and addressable in the act of product introduction — without requiring dedicated sales or marketing operations?" (line 4916)
      - R7: "How does the product concept make the Key Store of Value accumulate automatically through correct use — and make switching irrational without operational intervention?" (line 5838)
      - R8: "How does the product concept require and reinforce accumulation of the Key Resource through normal operation …? Does scale in this design produce a compounding advantage that a new entrant cannot replicate by simply hiring more staff or investing more capital?" (line 6145)
      - R9: "How does the product concept's design create the scale or performance record needed to activate the Leverage Strategy …?" (line 6451)
    - **Hours that grow with volume are not a bolt-on by themselves.** Ask what changed in the product. If the record names a product change that the strategy depends on, the staff test passes. The hours are then read under R1 (at-scale cost) and under capacity, and print there. The staff test fails only where the honest answer to FIT's question about what changed in the product is "nothing, we added a team" (line 4604).
    - **Where the key question is not answered but no team is added per unit**, for example a gateway's own case left undesigned, or participation that rests on account management or agreements, the gap prints as a finding and goes in the risk register. Its open figure is ranked under item 24's own test with the other inputs, and is a deciding input only if it is among the three that move the margin most. It is not a send-back.
    - **Example: Forge provisional D (30 November 2026).** The partner consultancy's delivery team does 71.8% of the hours per portfolio. The record names product changes: a shared engineering cell, reusable infrastructure, a managed mandate and corporate resource access. The staff test passes at R3. Expert supervision and independent verification are designed properties of the product, priced in the model, so it passes at R4 too. The partner's own case is undesigned ("candidate gateway"; partner pay unresolved), so R3's key question prints as a finding and partner earnings per portfolio go into the item 24 ranking. The first issue of that verdict failed the staff test on the volume of hours, and was withdrawn.
    - **Other bolt-ons print.** A single channel partner, a campaign or a demonstration table added with nothing changed in the product prints, naming the requirement. It goes in the risk register with its cost per customer as a cost line. It does not fail the item.
    - **Payment built into the product is not a bolt-on.** FIT lists "installments, pay-as-you-go, income-contingent payments, or input financing" as R6 strategies (line 5490), with the payment structure in the product, "not managed as a collections or financing operation" (line 5526). A discount or subsidy built into the price reads the same way. A separate financing or collections operation prints as a risk, with its cost lines under item 16.
    Before v1.0 every bolt-on failed this item, and instalments, discounts and subsidies were on the list. FIT does not support that.
29. The business case passes `python3 .scripts/check-house-style.py`; invented figures are red; every number traces to the model (no new numbers in the write-up).
30. The verdict wording matches the result. The Head of Verification gives the verdict. The run's record states one verdict and claims nothing better than this wording. There are five wordings, one for each point in the three stages below (v0.7; "ready to build" added 21 November 2026):
   - "Not verified": a ★ item fails. A read of a record that has not reached R10 prints "unfinished" beside the word and names the last requirement reached, for example "not verified · unfinished, R1".
   - "Provisional": every ★ item passes, and either the deciding inputs are not yet measured or the FIT test below fails. The word prints its kind: "provisional · desk figures · deciding inputs: [names]" or "provisional · measured · FIT test fails: [measure]". On desk figures it is the best word a design can earn unless it meets the ready-to-build pass (RD-095; Tom, 21 November 2026).
   - "Ready to build": the end of stage 1 on sourced ranges. Every ★ item passes, every deciding input rests on a sourced range, and the FIT test passes with each input at its cautious end. The full pass is set out under "Ready to build" below. The word prints: "ready to build · sourced ranges · margin of safety [x]% · customer return [y]% (bar [50 | 300]) · robust · at-scale volume [v] · validation-maturity: pre-operational". Engineering and the representative pilot may start on it.
   - "Verified": the end of stage 2. Every ★ item passes. Each deciding input is measured in a stage 2 prototype, with the range it was measured over. A whole-venture prototype has read the deciding inputs together. The FIT test passes on those figures, or Tom accepts the failed test in writing. The word always carries the validation reading beside it: "verified · validation-maturity: pre-operational" until a full pilot has run. It also prints the count of forms tried, from the run's ledger, failed and set aside included. Where the ledger holds more than one form, the word is not given until a helper who has not seen the search sources again the inputs item 24 lists and the input that comes closest to turning a margin test to a fail. A source outside the band widens the band, and item 30 is read again.
   - "Validated": the end of stage 3. The design reads "verified". A full pilot has run one operating unit, and the pilot meets the size, length and conditions rule below. The FIT test passes on the pilot's own figures, with each input's cautious end set to the end of the range the pilot measured. The word prints the pilot's size, length and conditions beside it, for example "validated · 60 jobs · 2 payment cycles · conditions: winter, summer". **Full selling waits for "validated"** (Tom, 21 November 2026).
   - Beside a "Not verified" or "provisional" verdict, the record prints one shortfall line (RD-072). It is printed only and decides nothing:
     `shortfall: gate [name] · bar [x] · deciding reading [y] at all-worst · gap (bar − y) ÷ bar = [z] · basis item 30 · other gates below the bar: [name, gap] · total gap [sum]`
     Margins only; no ★ judgement item is scored in it. A record with no all-worst reading on the item 30 basis prints "no deciding reading". The line may order which family of forms to widen next. It never makes a change of number alone a new candidate (VA-185), and it never moves a verdict.

   **The FIT test (in force 24 November 2026; Tom: "Fit for everything pls" and "Happy to adopt recommendations above too").** Read at source on 24 November 2026: FIT Startup site, Studio Home, "What is FIT Startup?" (targets) and the Simulate figure (which ends each measure reads); FIT financial model guide (required price). From v1.0 the saved copy is cited: the targets at FIT v14 line 855, and the Simulate figure at lines 9862 to 9885. That figure reads customer return from value at its low end to willingness to pay at its high end, and margin of safety from willingness to pay at its low end to unit cost at its high end. These are the cautious ends below, read one measure at a time. The test has two measures, and both must pass. Each passes at its bar or above: exactly 50 per cent passes (FIT: "≥50%").
   - **Margin of safety** = (low willingness to pay − high full unit cost) ÷ high full unit cost. The bar is 50 per cent or more. FIT: "margin of safety ≥50%".
   - **Customer return** = (low value − high willingness to pay) ÷ high willingness to pay. The bar is 50 per cent or more where the customer has little money at risk before value arrives, and 300 per cent or more where the customer puts large sums at risk upfront. FIT: "≥50–100% (small ticket) or ≥300–1,000% (big ticket)". Ticket is read by money at risk before value, not by size of price (Book and Playbook, as read in the 6 November reading). The record states the money at risk and which bar it uses.
   - **Full unit cost** is FIT's required price: the price at which the net present value of the scaling and terminal cash flows is zero at the target return, solved with every cost input at its high end. The target return is set once per venture, with who set it; the default is 25 per cent, the bottom of the guide's "25–40%" range, and the 40 per cent reading prints beside. A flat charge on the cost floor (floor × 1.25) is not a FIT reading and decides nothing.
   - **Willingness to pay** is FIT's credible price. It is set by research or a sourced comparison, or it is the price the design chooses under "The price a design charges" below (v0.9, 25 November 2026). It is never above value. The key cost does not set it.
   - **Volume** is the design's stated at-scale volume (FIT's at-scale financial model). The cautious ends move every price, value and cost input to the end of its stated range; volume does not move. The high end of unit cost is set by the bands the item 16 and item 25 search gives each cost input. That band rule is the studio's own (labelled), and it sets only where the band ends, not the bar. An all-worst reading that stacks the bad end of one measure's inputs against the other measure prints as risk exposure and decides nothing (v1.0).
   - **Form:** the percentage is on cost, so that 50 per cent means full unit cost can rise 50 per cent before the margin is gone (Playbook, as read in `fit-criteria-reading-2026-11-06.html`, section 1). The guide's money gap, credible price less required price, prints beside.
   - **Printed beside, deciding nothing:** the two 25 per cent all-worst margins (fit margin at each challenge and business margin), the 10 per cent business margin of v0.6, the lowest-volume reading, the zero-margin volume and the shortfall line. (v1.0 deletes "a borderline is a fail": a reading at its bar passes.)
   - **FIT's three states print with every reading** (FIT site, "The Three States of an Architecture", read at source 24 November 2026). FIT describes them by where the value curve sits against the cost curve across every business model. FIT sets no figure for them, so the studio reads them this way (inference, labelled):
     - "robust": both measures clear their bars at the cautious ends. (From v1.0 the state word prints only. The two bars are the test, and "robust" adds no condition.)
     - "compromised": a measure misses its bar at the cautious ends, but willingness to pay sits above full unit cost at central inputs
     - "flawed": full unit cost sits above willingness to pay even with price and value at their high ends and every cost at its low end
   - **The price a design charges (v0.9, 25 November 2026).** Tom, 25 November 2026: "What does FIT start-up say on this? We want to align Head of Verification with that methodology", then "Yes, rule now". FIT judges a price by the value it leaves the customer, not by today's market. It asks for "the minimum price per customer needed to generate a competitive return" (FIT v14, line 1805). It then picks the case that "most credibly commands the required price" (1808), judged by urgency and comparable spending (2985, 3116). It reads customer return as "Estimated monetizable value customers receive relative to price" (6740). Research to "test and validate key assumptions" comes at Simulate (7475). So from v0.9 the willingness to pay that item 30 reads may be a price the design chooses. A chosen price counts when all five conditions hold:
     - **P1. Value.** The cautious end of value rests on an estimate with a named source, or on a named benchmark of comparables (FIT 4274; FIT benchmarks fear and stress losses against comparables, 4259 and 4263). The record prints the kind of loss (money, fear or stress) and its monetizability grade. Money costs carry the lowest risk, and stress with no change in outcome the highest (FIT 4279). The grade prints and excludes nothing.
     - **P2. Customer return.** Customer return, read at the high end of the chosen price against the low end of value, meets its bar: 50 per cent, or 300 where large sums are at risk upfront. A reading at the bar passes (v1.0).
     - **P3. Margin of safety.** Margin of safety, read at the low end of the chosen price against full unit cost (FIT's required price) at its high end, is 50 per cent or more. The chosen price is never the required price itself, because at that price the margin is nil.
     - **P4. Comparable spending.** The record names what these customers spend today on problems of like urgency, with its source (FIT 2985, 3116). This is evidence for the price, not a limit on it. Today's price is the floor, not the market (Tom, 9 November 2026). Where customers can already buy the same outcome, value is read against that routine. A cheaper substitute so lowers value and, through value, the price.
     - **P5. Risk register.** The price is an entry in the record's risk register. The entry states the assumption so it could be false, what fails if it is false, and what would tell you (FIT 10809 to 10850). The same entry states the at-scale volume at that price. Simulate research tests the entry, and a sale prototype then measures the price.
     - **The band of a chosen price.** The design states a high end (the list price) and a low end (what it expects to receive after discounts and mix). With no stated band, the one figure is both ends. A price worked back from value, such as value ÷ 1.5, is a chosen price and reads under P1 to P5.
     - **What does not change.** A sourced price still counts as before. On desk figures the best word is still "ready to build". There RB3 reads the value and cost inputs, and a chosen price meets RB3 when P1 to P5 hold. "Verified" still needs the price measured in a sale or whole-venture prototype. No bar moves: 50, 50 and 300 stand. The £1.4 million profit bar for KR 4.10 is not lowered. This rule changes how a price is evidenced, and it can raise readings. Tom may object, and the change then comes out.
   - **Item 30 reads FIT's test from 24 November 2026.** On desk figures it still decides only the ready-to-build pass; otherwise the word is "provisional · desk figures". Once the deciding inputs are measured, it decides "verified".

   **Deciding inputs (v0.6, RD-095; Tom, 11 November 2026: "Yes, adopt it"; read against FIT from 24 November 2026).** For each FIT measure, move each input alone to its cautious end and note how far the measure falls. The deciding inputs are the two that make it fall furthest in each measure, and the price in the margin of safety. The record names them. FIT's guide asks the same question: which levers move the required price.

   **Measured** means the design's own figure from a real event: a price a customer paid for this offer, a cost the design incurred in delivering it, a volume it reached. A figure from another business, a survey or a model is a desk figure, however good its source. A supplier's written offer counts for a cost once the design has bought on it. (Inference: RD-095 separated good from failed businesses only on each business's own accounts.) From v0.7 the real event is a stage 2 prototype. A price is measured only by a sale prototype or a whole-venture prototype that states the full price. A discount or a test with no customer measures a cost, a process or a volume, never the price (Tom, 21 November 2026).

   **On desk figures** the FIT test is read and printed, at the cautious ends and at central inputs. It decides one thing only: whether the design meets the ready-to-build pass below, which reads it on sourced ranges. Otherwise the word is "provisional · desk figures" with the deciding inputs named. Item 30 does not fail a design on desk figures.

   **Once the deciding inputs are measured,** read the FIT test at the cautious ends. A measured input's range is the range it was measured over. Volume is the at-scale volume, or the volume reached where volume is measured. The cash needed to reach at-scale volume prints beside it as a funding need and decides nothing here. The two old tests below print beside and decide nothing (24 November 2026):
   - (a) fit margin at each challenge (price ceiling ÷ cost floor − 1), bar 25 per cent, volume at its worst end
   - (b) business margin of the whole design (price ÷ whole cost − 1), bar 10 per cent

   A reading at the bar passes (v1.0, 25 November 2026; before that date "a borderline is a fail"). A likely-bad case does not replace these tests. A desk run is not held back by absent fieldwork: it ends on "provisional · desk figures" (VA-199), or on "ready to build" where its sourced ranges meet the pass below. The word "verified" waits for the stage 2 prototypes that make the measurement.

   The zero net present value price on a simulation page is not a test. It moves no item.

   **The three stages (v0.7; Tom, 21 November 2026).** Tom's words: "Process is then design > component / subsytem / whole system (venture) prototyping > full pilot test (an opearting unit built and run for stat significant time / period / conditions". He then said "Yes" to the words for each stage and to "full selling waits for validated".

   | Stage | What is built | What it measures | Word at the end |
   |---|---|---|---|
   | 1. Design | the design record, on desk figures | whether it can work on paper, and whether it passes FIT's test on sourced ranges | "provisional · desk figures", or "ready to build" |
   | 2. Prototypes: part, then section, then whole venture | one part alone; then one stream from end to end; then one customer through the full cycle | each deciding input, alone and then together, with its range | "verified" |
   | 3. Full pilot | one operating unit, run under the pilot rule below | whether the unit passes FIT's test in real use | "validated" |

   - **How the 11 November rulings connect.** Tom, 11 November 2026: "Yes, adopt it" (the deciding inputs and "measured") and "Yes, allow it" (a design on "provisional · desk figures", every ★ item passing, may move to engineering and a small paid test). Both stand. The small paid test is now a stage 2 prototype. "Measured" now means measured in a stage 2 prototype.
   - **Each prototype names the one input it measures.** Tom, 21 November 2026: "Depends what we're prototying. may be a back-end process?" A prototype is set up to protect that input. A discount, or a test with no customer, is fine for a back-end process or a delivery prototype. Only a sale prototype or a whole-venture prototype must state the full price, because price is the input it measures. The record of each prototype states the input, its range and the stage 2 level: part, section or whole venture.
   - **Order (inference from Tom's order of words).** A section prototype comes after the part prototypes of its parts, and the whole-venture prototype comes after its sections. A part that a section prototype measures directly needs no separate part prototype. The record states why.
   - **Pilot on "ready to build" (Tom, 21 November 2026).** A "ready to build" design may start engineering and the representative pilot. Its pilot measures the deciding inputs. Those figures can earn "verified", and "validated" where the pilot meets the pilot rule. The prototypes the pilot depends on still come first.
   - **Paid pilot (Tom, 19 November 2026: "Happy to change this").** A "verified" design may sell a paid pilot or get a signed letter of intent while engineering runs. Where that pilot runs one operating unit under the pilot rule, it is the stage 3 pilot (inference). Full selling waits for "validated".
   - **Engineering route.** Stage 2 sits in the engineer's Build and Inspect phases (E3, E4). Stage 3 is Prove (E5).

   **Ready to build: a pass on sourced ranges, ahead of "verified" (Tom, 21 November 2026).** The Work Chief of Staff asked Tom: "Add a 'ready to build' pass, earned on sourced ranges at a 25% margin, ahead of 'verified'?" Tom answered: "Yes". The reason (fact, `R_and_D/past-ive-ventures-evidence-2026-11-21.md`): Tom's hand-run IVE work moved a design to building on estimates once the margin of safety was 25 per cent or more, read at low-end willingness to pay against high-end unit cost. Measurement came after, in the representative pilot. Until this pass, item 30 gave a design on estimates no pass at all. From 24 November 2026 the bar in RB5 is FIT's test, not 25 per cent (Tom: "Happy to adopt recommendations above too"). FIT's bar is higher, so the pass is harder to earn.

   A design reads "ready to build" when all six conditions hold. The Head of Verification gives the word, after the item 28 scorer has worked the FIT reading again from the sourced ranges, without the builder's results.
   - **RB1. Every ★ item passes.**
   - **RB2. The deciding inputs are found as above** (v0.6): for each FIT measure, each input moves alone to its cautious end, and the two that make the measure fall furthest are named, with the price in the margin of safety. Each input's band is set first by the item 16 and item 25 search, so a narrow band on an assumed input cannot hide it. The scorer finds the deciding inputs again on its own. Where its list differs from the builder's, the scorer's list is read, and the wider of the two if both hold.
   - **RB3. Every deciding input rests on a sourced range.** Both ends of its band have a source of one of four kinds:
     - published data: a statistic, a published study, a filed account, a court or regulator record, or a published price list
     - client data: the buyer's or partner's own records for this work, received in writing
     - comparable firms: the figures of named firms doing like work, from a stated source
     - field research: interviews, quotes or tests recorded with who, when and the question asked
     Each source passes item 26: what it measures, for whom, its date, and that it fits this use. One source gives a range only where it states a range or a spread. Otherwise each end needs its own source.
     A design that does not meet RB3 is not failed. It reads "provisional · desk figures" and goes on to Simulate research, which FIT puts before pilot capital (FIT v14, lines 1060 and 7475).
     These are not sources for this pass: a labelled assumption (item 16 allows one elsewhere, never for a deciding input here); the builder's own judgement; a figure from the design's own simulation; a figure carried from another form or basis (item 25); and a screen figure. A screen figure is a figure from an opportunity screen or a `SEARCH ORDER (VA-204)` block with no source of the four kinds behind it. A screen figure cut by the fall factor is still a screen figure.
   - **RB4. An input with no data gets data first.** A deciding input with no source of the four kinds, or one that rests only on a screen figure, gets Simulate research before the pass: any of the four kinds, field research included (FIT v14, line 7475). A stage 2 prototype also serves. Its band is then the range the research or prototype found (v1.0; before v1.0 only a prototype served). Tom's 11 November ruling already lets a "provisional · desk figures" design run such a prototype.
   - **RB5. FIT's test passes at the cautious end of each sourced range (from 24 November 2026).** Margin of safety 50 per cent or more and customer return 50 per cent or more (300 where large sums are at risk upfront), read as set out under "The FIT test" above, at the stated at-scale volume. This is the same two-sided reading as Tom's canon: "(low-end willingness to pay − high-end unit cost) ÷ high-end unit cost" (Built to Hold, January 2025, as recorded in the evidence file). Price and value sit at their low ends and every cost at its high end. A reading at the bar passes, and the state word prints only (v1.0). Inputs that move together are read together, as item 25 sets out.
     Printed beside, deciding nothing: (a) fit margin at each challenge (price ceiling ÷ cost floor − 1) against 25, volume at its bad end; (b) business margin of the whole design (price ÷ whole cost − 1) against 25, volume at its bad end.
   - **RB6. A search of more than one form is checked.** From v1.0 the item 28 scorer runs this as part of its scoring; it is not a separate wait. Where the ledger holds more than one form, the scorer, who has not seen the search, finds sources again for the deciding inputs and for the input closest to turning a FIT measure under its bar. A source outside a band widens the band, and RB5 is read again.

   **The 25 and 10 bars now print only (24 November 2026).** Before this date, RB5 read both margin tests at 25 per cent and "verified" read test (b), which passed when the business margin is 10 per cent or more, read at the at-scale volume. Both bars now print beside FIT's test and decide nothing, so the tension between them is gone.

   **The record a design must carry.** The run's record holds this block, filled by the builder and filled again by the item 28 scorer:
   ```
   READY TO BUILD — item 30
     star_items: all pass | [failing items] · scorer · date · file
     forms_tried: [count from the ledger] · RB6 check: [helper, date] | not needed (one form)
     deciding_inputs_builder: (a) [two names] · (b) [two names] + price
     deciding_inputs_scorer:  (a) [two names] · (b) [two names] + price · match: yes | no
   | input | test | low end | source of low end (kind · name · date · OF what · FOR what) | high end | source of high end | bad end used | measured first (RB4): no | prototype record |
     target_return: [25]% · set by [role, date] · 40% reading: [r]
     at_scale_volume: [v] · source
     fit_margin_of_safety: [x]% · bar 50 · pass | fail
     fit_customer_return: [y]% · money at risk upfront: [£ · large | small] · bar [50 | 300] · pass | fail
     fit_state: robust | compromised | flawed
     printed_only: fit_margin_all_worst [a]% at [challenge] (bar 25) · business_margin_all_worst [b]% (bar 25) · lowest-volume reading · zero-margin volume
     bounds_for_measurement: each deciding input's band, carried to every prototype and pilot record
     price_basis: sourced [ref] | chosen (v0.9) · band [low–high] · value low end [figure, source or benchmark] · loss kind and grade [money | fear | stress] · comparable spending [figure, source] · risk register entry [id]
     word: ready to build | provisional · desk figures · [first condition not met]
   ```
   A row with "assumption", "judgement", "screen" or a blank in either source cell fails RB3.

   **The bounds carry into measurement.** Each prototype and pilot record prints every measured deciding input against its ready-to-build band: inside or outside. A figure outside its band widens the band to include it, and RB5 is read again. If either FIT measure then falls under its bar, the word "ready to build" is withdrawn and the record says so. Prototypes already running may finish, because their figures still count. This seat keeps the count of measured inputs that fell inside and outside their bands. No such record exists for the hand-run ventures (fact, evidence file section (c)), and RD-095 left open whether desk margins predict results. This count will answer that.

   **What this pass does not change.** "Verified" and "validated" are unchanged. Full selling waits for "validated". Venture spend for prototypes and pilots comes from outside investors only (Tom, 19 November 2026). Each outside send needs Tom's yes or a standing yes. Phase II capital still reads item 27.

   **Open on RD-109 test 1.** RD-109 test 1 reads item 30 on known good and failed firms. From 24 November 2026 it reads FIT's test. If it shows FIT's bars are wrong for this pass, this seat revises the wording and tells Tom in one line. A higher bar lands at once. A lower bar is put to Tom in that line before it lands, because a gate figure that falls is his to decide (this seat's role, Job 2).

   **Pilot rule: how large, how long and under which conditions (Head of R&D, 21 November 2026, under the answer-it-yourself protocol).** Tom's ruling left this open. The rule below is the Head of R&D's answer. RD-107 tests its default figures. The Head of Verification owns the wording and may correct it. A pilot "holds statistically" when all three parts hold:
   - **Size.** Each FIT measure clears its bar at one-sided 95 per cent confidence. Read each measure per job: for the margin of safety, price less the job's cost, with each job carrying its share of the unit's running cost for the period it falls in; for customer return, the customer's value less the price. The lower bound is the mean less 1.645 × s ÷ √n. Here s is the spread (standard deviation) of the per-job figure and n is the number of jobs. The lower bound must be at or above the bar: 50 per cent for margin of safety, 50 or 300 per cent for customer return (from 24 November 2026; before, 25 for test (a) and 10 for test (b)). The pilot has at least 30 jobs.
   - **Size, for a share of jobs.** For a share, such as the share of jobs that pay or succeed, read the 95 per cent Wilson lower bound in place of the mean. A failure that must stay below a rate p, with none seen, needs at least 3 ÷ p jobs (the rule of three).
   - **Length.** The pilot runs for at least one full cycle of its slowest deciding input: for example, first contact to cash received, one renewal, or one claim from start to settlement. The first cycle after launch counts only if the record shows the unit was at its designed way of working from the start.
   - **Conditions.** Each condition that the design record names as moving a deciding input is covered by at least one full cycle. Examples are a season, a customer group, a channel or a partner. A condition the pilot did not cover prints beside the word as "not covered". Selling under that condition waits until it is covered (inference from "full selling waits for validated").
   - **Plan the size before the pilot runs.** n ≥ ((1.645 + 0.842) × s ÷ (expected margin − bar))². This gives 80 per cent odds of clearing the bar when the true margin is the expected one. Example: expected margin of safety 60 per cent, bar 50, s 30 points: n = (2.487 × 30 ÷ 10)², which is 56 jobs. With s at 15 points the formula gives 14, so the floor of 30 sets the size. The spread s comes from the stage 2 prototypes. Until they exist, it is a labelled assumption.
   - **Canon anchor.** ISO/IEC/IEEE 15288 asks for validation in the system's intended operational environment, under stated conditions, with objective evidence. It sets no sample size. The confidence bound, the power figure and the rule of three are standard statistics (one-sided test of a mean; Wilson 1927; Hanley and Lippman-Hand 1983). The 95 and 80 per cent levels and the floor of 30 jobs are conventions, labelled as assumptions until RD-107 reads them.

   **Canon reference for the three stages.** ISO/IEC/IEEE 15288 separates the verification process (6.4.9: objective evidence that the system meets its specified requirements, "built right") from the validation process (6.4.11: objective evidence that it meets its intended use in its operational environment, "the right thing"). Its integration process (6.4.8) assembles parts into larger units step by step, with each step verified. The INCOSE Systems Engineering Handbook (5th edition, 2023) states the same split and the same staged integration (component, subsystem, system) on the right side of the V. Clause numbers are as in the 2015 edition and are unchanged in 2023 to this seat's knowledge. Stage 2 is verification across integration levels. Stage 3 is validation. The existing IVE path already holds the same order: `ive-build-pilot-custom` builds slices, integrates them into the Last-Mile Unit and runs the Minimum Representative Pilot, and the conductor's Phase 8 reads unit economics in real conditions at the operational readiness review.

   **A FIT pass is "verified" (my reading, inference; from 24 November 2026).** Tom, 24 November 2026: "Fit for everything pls". This replaces his 6 November answer "Yes, IVE pass". Item 30 is the only test in this method that reads the whole design and gives a word, so that word is the pass. From v0.7, "verified" moves a design from stage 2 to the stage 3 pilot. "Validated" is the pilot's word and the one that opens full selling.

   **Tom's further test, retired 24 November 2026.** Tom, 6 November 2026, on what "much less than the price a customer would rationally pay" means: "1.6 sounds better than 1.25 I guess!" It printed customer value ÷ required price against 1.60 and moved no word. FIT's customer return now decides that question, at 50 or 300 per cent, which is 1.50 or 4.00 on value ÷ price at the cautious ends. It no longer prints.

   **Pay-on-success contracts, note only (my reading, inference).** Where a job that misses earns nothing and bears the cost, the cost floor in test (a) carries the failed jobs. So the fit margin reads value ÷ cost of a paid job − 1. Ruling: a studio run record.

   **Jobs that never form, note only (RD-080, countersigned 11 November 2026; Tom may object).** A group or attempt that never forms is a failed job. Its cost enters the floor like any failed job. A channel's set-up cost on failed attempts enters SC and is spread over the jobs that form.

## The marks a design reads against

**From 24 November 2026 item 30 reads FIT's marks** (Tom: "Fit for everything pls"; "Happy to adopt recommendations above too"). They are: margin of safety 50; customer return 50, or 300 where large sums are at risk upfront. The required price is solved at the target return (25 default, 40 beside), at stated at-scale volume. The source is the FIT site and financial model guide, read 24 November 2026. The IVE marks in the table below still print. From 25 November 2026 (v0.9) each requirement's gate reading prints as a warning carried to the next requirement and decides nothing. FIT has no gate before Simulate: its risk register is "Deliberately NOT a gate: progress is never blocked" (FIT v14, line 10760), and its design review "is not a gate" (10946). Only item 30's FIT test gives a word. The Phase II mark (item 27) still decides Phase II capital, and nothing else. The paragraph "Not IVE marks" and the paragraph "Customer return has no pass mark here" below are superseded and kept as history.

Margin form, for every line: (price or ceiling − cost) ÷ cost, low-point price against high-point cost with all four cost layers filled (`criteria-registry.md` line 32; `balm-challenge-2-custom`). Whole cost carries the return on capital, tax and head-office profit (`generate_business_case_xlsx.py` lines 325 to 339, read in RD-062).

**The cost floor in test (a) of item 30 (RD-080, countersigned 11 November 2026; Tom may object).** The cost floor holds four layers: product variable costs (PVC), running costs (RC), start-up and scaling costs (SC) and investment costs (IC). Before R3 closes, SC may be left out and the floor is marked as a lower bound. From R3 close on, the floor holds all four layers. Overhead and acquisition sit inside them. Each cost line left out of a floor names the rule that lets it out. A line left out with no named rule is a fault in the floor. This adds cost to a floor or leaves it as it was. No mark moves and no past word changes.

| Mark | Reads | Source that IVE uses it | Book source |
|---|---|---|---|
| At least 25 pass, 15 to 24 borderline, under 15 fail | Each requirement's gate reading; prints only from 25 November 2026 (v0.9) | `criteria-registry.md` lines 38 and 112, as committed | **None read.** Built to Hold p. 7 gives no 25 (RD-062). With the Chief of Staff as a question for Tom |
| At least 25, a borderline a fail, all-worst, volume included | Item 30, both margins; prints only from 24 November 2026 | Change record, 5 November 2026; `finsim-model-spec.md` `target_margin` | The same 25 |
| At least 60, 25 to 59 tighten or carry, under 25 fail | Phase II capital only, item 27 | `criteria-registry.md` lines 39 and 41 | Registry line 44 credits Built to Hold, and RD-062 did not find it there. Flyvbjerg and Gardner's 62 per cent overrun is the reason given. With the Chief of Staff as a question for Tom |
| Capital bar: required return, horizon, terminal assumption and margin, each stated | Each venture | Registry row "Capital bar stated" (RB-V-026, 16 September 2026) | Set per venture or by a cited rule. No fixed figure |

**Superseded 24 November 2026. Not IVE marks, and not read for a verdict (inference from Tom's plan):** margin 50; customer return 50 or 300; the product ratios 2.25 and 6; the band by money at risk; a price solved at a 25 or 40 per cent target return; reading at stated at-scale volume. They came in with FIT and appear in records of 6 November 2026 as dated figures.

**Superseded 24 November 2026: customer return now has FIT's pass mark.** Before: customer return had no pass mark here. I found no IVE source for one. It stays information, as RD-065 first said: it moves no item. I do not fill the gap.

### Rulings on RD-068 section 7 (6 November 2026)

These set no new figure. Item 30's text does not change.

1. **"Item 30's test" means item 30's IVE test.** Tom: "Yes, IVE pass." The Chief of Staff confirmed that this answered whether a FIT pass now means an IVE pass. So the test is the two margins above. R&D's change of 35 lines to "Item 30's test" is right.

2. **Item 30 and the challenge gate both hold, because they read different things.** At each challenge, the gate reading and its band (25, 15 to 24, under 15) decide whether design continues. **Superseded by v0.9 and v1.0 (25 November 2026):** the gate reading and its band now print only. Only a design review's choice to iterate, or the staff test in item 32, sends a design back (FIT v14, lines 10760 and 10946). All-worst prints there and decides nothing. On the finished design, item 30 reads all-worst and gives the verdict word. **The cost, named:** a design can run to C10 on the band and fail item 30 at the end. The printed all-worst line is the early warning. Bringing back a stop at each challenge would be a new decision (RD-068 section 1).

3. **VA-182: the 50 and the 300 go. A price still may not exceed value.** Those two figures are FIT Startup's, and IVE has no customer-return mark. I ruled them in after "Yes, FIT replaces it", and that ruling has now been replaced, so I withdraw them.
   - WTP_low is the low end of the price the customer would pay, from research or a sourced comparison, and never above value
   - value is the R2 Key Monetizable Cost
   - where no research or comparison exists, the ceiling is that value, marked "upper limit: no customer return taken off"
   - customer return prints as information (VA-181). It decides nothing
   - RD-059's deflators stay unruled and are not used

   **The cost, named:** readings rise, so a design could pass that does not pass today. This is an easing, so Tom hears it and may object. **Tension, not resolved:** at exactly 25 on this ceiling, cost is 80 per cent of value, and a price at the ceiling leaves the customer no return (arithmetic: 1 ÷ 1.25). Tom's test is "much less", and it may ask for more than item 30 does. That figure is his.

4. **The free-route guard: "has" means available.** `balm-challenge-2-custom` line 422 gives its own test: "does the other route remove the problem itself?" That test reads the route, not the customer's use of it. So a customer with a free route that removes the problem comes out of the market, used or not. "Coping is not solving" still applies: a route that does not remove the problem, or that this customer cannot reach, takes nobody out. **Falsifier:** an IVE source that counts non-use as a carried cost, or evidence that the route fails for that group. FIT Startup's Book may measure value from current routines, but it is a reference only and does not decide this. R&D may tidy "still carries it".

5. **60 is the Phase II capital gate only.** The registry says so at its Phase II row, and the R2 skill says "the registry wins" (line 97). Item 27 has no star, so "verified" does not need 60 (inference). The registry's note says the cell flips if Simanis puts 60 earlier, but his method is now a reference, so that no longer applies. R&D should align the skills: after R1 and at the architecture review exit they read the 25 band, and at PDR 60 is named as the capital gate, not a design stop. This matches the registry and moves no figure.

6. **The reading table needs fresh readings.** Its percentages rest on a required price and do not read against 25. This includes my own the client venture ratios of 6 November. Fresh rows read both item 30 margins at all-worst, on the ceiling in ruling 3.

7. **`Forge/WS1/financial-gate-standard.md` and the registry's "FIT Startup is the binding financial gate" do not operate.** The standard was written at 15:25 on 6 November 2026, after "Yes, IVE pass". Neither is committed and no R&D record cites them. Asked about them, Tom said: "Hmm - may have done by accident...". The result stands on his "lets stick to ours" and "Yes, IVE pass". Reading an accident as not a ruling is the Chief of Staff's inference. R&D is tracing the author.

### Ruling on RD-072 (8 November 2026)

The shortfall line is accepted, worded as in item 30. It adds a printed field and changes no verdict, gate or bar, so it lands object-after: Tom may object until 10 November 2026. Two changes to R&D's text. The line sits beside the verdict, not in it, so no reader takes a small gap for a near pass. The total gap is a sum of gaps each divided by its own bar, so it is used to order and not read as a size (inference).

**The spread between two readings: not measured as a separate job now.** The line decides nothing, so the spread moves no verdict (inference). The spread matters only when two families' gaps are close. Item 28 already makes a second, independent reading of the margins. The next item 28 re-computation prints its own shortfall line beside the builder's, and the difference is the first measure of the spread, at no added cost.

**Effect on each scored run: none.** No verdict reads differently.

### Rulings on RD-071 and VA-185 (7 November 2026)

Tom, 7 November 2026, as the Chief of Staff relays it: "Please implement this both in the R1 skill/template and the verifier, with structured output fields so it is enforceable rather than dependent on model judgement." Item 31 and the checks in `ive-fit-verifier-custom` and `verify-balm-custom` are this seat's wording. No gate figure moves. The item adds a star, so it can turn a pass into a fail and cannot do the reverse. Object-after: Tom may object until 9 November 2026, and if he objects it comes out.

1. **Why the item asks for more than R&D's wording.** R&D's 27 refused and 4 admissible cases pass when I run them (fact). I then made 10 other changes that the rule's words should refuse. The script read all 10 clean (fact):
   - five it could read itself: a fourth attempt on map A when a second map was also tested; one cell written `buyer+buyer`; a pivot with no parent row; a verdict headed in lower case; a second verdict with no `form_space` line
   - five it cannot read: one actor under two names; a family rejected on one tested form with the others screened out on the reason "x"; expansion claimed through such a row; a loop count written too low; a family rejected in the verdict's words

   The first five go to R&D, who own the script. The other five are fields in item 31.

2. **J1 to J5 and the admissible case: run, and not enough.** The script read all six clean, so only the hand reading stops them (fact). I then gave the six in another order, with no expected results, to a fresh reader on a low-cost model:
   - J1, J4, J5: refused on the right test
   - J2: refused, on another test, because it noticed a different cell and not the theory
   - J3, the missing form: passed. This is a miss, and it is the defect RD-071 exists to catch
   - admissible: refused, because it read the base record's theory line as a ban on pooling

   This is one reader on one pass, so it sizes nothing. It shows that an unstructured read of coverage can fail (inference), which is why `earlier_forms` has one line per earlier form. It also shows that the theory line should say what the theory allows. Reading them myself with the answers in hand would prove nothing. **The judgement half stays unproven until a run uses it.** Item 31's fields were cold-tested afterwards: see ruling 8.

3. **"Fourth tested attempt" stands, not "fourth mutation".** Three loop-backs make four attempts, so this count matches the third-loop comparison in `form-space.md` (fact, arithmetic). It costs one step: the run tests or screens the open form with a reason. It is stricter than Tom's words by one attempt, so he may object.

4. **A mutation may follow expansion once the other maps are closed with a reason.** I read "before further mutations" as an order, not a ban (inference). A screened-out row closes a map only if `screening_reasons` says the reason holds. The mutation remains a tactic, and is not a new candidate under VA-184.

5. **A pivot on one map counts as an attempt on that map.** The defect is forms on one risk structure reading as different, and a pivot on the same map can hide it in the same way (inference). A pivot still does not supply the second map in clause C9.

6. **Records from before 7 November.** They stand as written: no reading, date or status changes. A fail needs no block. A record cannot be read as "verified" or "provisional" until it has the block, because each needs every star to pass. The block goes in a new dated file beside the record, with its rows read against that record. The old file is not edited. This applies when such a record is next read, including runs now under way.

7. **VA-185 is countersigned, for the check and the item only.** R-W82's judgement half stays unproven. R&D should close the five script cases and add each to its probe set.

8. **Second cold read (7 November 2026), after R&D closed the five script cases.** R&D's test file now gives 38 refused and 7 admissible, with no failures, when I run it (fact). The script read all seven records clean, so only the hand reading stopped them (fact). One fresh reader on a low-cost model, in another order, with no expected results, filled item 31's block:
   - J3, the missing form: refused on `earlier_forms`, row 4
   - admissible: passed, so no false refusal
   - J1, J2, J4, J5: refused, each on the intended field
   - false `earlier_records: none`: refused, but not on a proof that the reader would find a hidden record. The ledger sat in the reader's folder, and it compared the record with the other records there

   This is seven of seven on invented records. I also made the records easier: J2's map now matches its text, and the reader saw all seven together. So it shows the fields can direct a reader. It does not show the rate on a live run (inference). **VA-185's judgement half stays unproven until a run uses it.**

9. **Item 31 changed for this.** The block's new `earlier_records` field lets a false `none` pass the script, so the search must be the scorer's own. `fits_theory` is now read against `allows`. These two changes have not been cold-tested. R&D's note that the script also refuses a fourth attempt with no expansion needs no change: exit 0 already covers it, and `attempts_per_map` still reads the case the script cannot see.

**Effect on each scored run: none.** Every scored run already fails a star (table below). So no fail turns into a pass, and no verdict changes (inference). **The cost, named:** each R1 read takes longer, and an old design needs a block before it can pass.

### Rulings on RD-070 section 7 (7 November 2026)

Tom, 7 November 2026, as the Chief of Staff relays it: the run keeps working until something is verified. These three rulings keep that word worth having. All three are accepted, and they are written into item 30. No mark moves and no star changes. The version stays v0.5. Two of them tighten "verified", so Tom may object, and if he objects the change comes out.

1. **"Verified" prints the count of forms tried.** A run that tries many forms and stops at the first pass is more likely to stop on a form whose inputs read too well (inference; no measure of this size exists here). The reader needs the count to weigh that. A new run for the same aim carries the count on, so a restart cannot reset it.

2. **After a search, a helper who has not seen the search sources the deciding inputs again.** Item 28 re-computes from the inputs, so it does not test the inputs. The helper may be the item 28 helper. If its source falls outside a band, the band widens and item 30 is read again. It never narrows a band. A run with one form in its ledger does not need this, because no search selected that form (inference).

3. **A read of an unfinished record prints "unfinished" beside "not verified".** The ledger can then tell a form that stopped from a finished design that failed. Item 18 fails on an R1 record for that reason alone, as on form C, where it is not the architect's fault. "Unfinished" states how far the record got. It does not say the form would pass. The ledger still records any margin that fails. Item 30's three words do not change. Rulings already issued keep their text.

**Effect on each scored run: none.** Rulings 1 and 2 act only on "verified", and no scored run holds it (fact, table below). Ruling 3 adds a print and moves no word. **The cost, named:** a passing form needs one more helper, and it can drop back to "provisional" or "not verified" on the wider band. This asks more of the run; it does not stop it. VA-184 sends it to the next form.

### Rulings on RD-069 section 6 (6 November 2026)

R&D proposed these and did not edit the standard. They are this seat's decisions. They tighten the standard, so Tom may object, and if he objects the change comes out. No gate figure moves and no item loses its star. The version stays v0.5, because the marks do not change and 13 skill and R&D files cite that number.

1. **Item 25 takes R&D's sentence and one more.** The added sentence requires the search to state its method and what it can miss. Without that, a reader cannot tell a full count from a partial one. Two methods support a pass: every combination of range ends, or a formula that fixes the direction of some inputs and every combination of the rest. Form C used the second, and it gave the architect's three figures (`hov-ruling-2026-11-06.md`). Product L shows why computed inputs are held: two fees set from price raised a false flag until they were held with price (RD-069 section 3).

2. **Each test's own lowest binds for item 30. "One table" stays as the format.** Item 30 asks for each margin at 25 or more. A pass at one corner does not show that the other margin holds at its own lowest, so a single-corner table could pass a design that fails elsewhere (inference). The one table has a column of ends for each test. Each column holds one value per input, so VA-171 holds inside each test. In form C one corner holds all three lowest figures (fact, by exact count). RD-069 section 6 states that the client venture block's lowest figures can use different ends.

3. **Item 30 reads the lowest found, once every flag is answered.** A flag has two answers under VA-183: the stated end is wrong in this reading, or two inputs are tied and must be held. Stated ends are not read where a lower answered reading exists. Item 30's words do not change, because it reads "the all-worst case in item 25's table", and ruling 1 sets what that table holds.
   - an open flag stops a pass; it does not make a fail by itself. **From v1.0 (25 November 2026):** an open flag is a live entry in the risk register, and item 30 reads the lower of its two answers instead of stopping (FIT v14, lines 10764 to 10769). The every-combination count below stays as the scorer's method
   - a fail stands even if the search was partial, because a missed combination can only lower the figure (inference)
   - a pass cannot rest on moving one input at a time over 14 inputs; the item 28 re-computation counts every combination of the inputs whose direction is open
   - a figure found inside a range, from a step or a ramp, is read the same way

   This replaces VA-183's "moves no mark" for item 30 only. The print stays information at each challenge gate, under ruling 2 on RD-068.

4. **VA-183 is countersigned, with three notes.** I checked the derivation by hand: the slope in Q has the sign of uR − pW (fact, arithmetic). The exact count on form C agrees with the architect's search (fact).
   - R-W80 stays unproven until a run with a volume or pass-through input uses it, as RD-069 says
   - R&D should change "Information only: it moves no mark" to match ruling 3
   - "every combination" cannot be run over 14 inputs by the script as it stands, so a run there uses the second method in ruling 1 or says that it has not supported a pass

5. **Not ruled: whether bases may be mixed in one reading.** RD-069 section 7 leaves this with this seat. No word depends on it today: the block form fails on one basis and on two. I rule when a form's word depends on it. My reading in the block ruling stays labelled as inference.

**Effect on each scored run: none.** The lowest found is never above the figure at the stated ends. Every run in the table below fails a star, and so do the client venture block and form C. So no fail turns into a pass, and no verdict changes (inference). **The cost, named:** a later design can pass at its stated ends and fail at the lowest found, and a run does more search before a pass.

## Effect of v1.0 (the FIT scan) on each scored run

**The easing, named.** Unstarring items 16 and 31 moves five runs from "not verified" to "provisional", because item 16 was their only failing ★ item: Understudy fourth reading, Product L pass 3, Product L pass 2, the client venture pass 3 and Forge 2.0 v10 (fact, table under v0.8 below). Each still carries its item 16 corrections and missing cost lines, so each reads "provisional · desk figures · missing cost line: [name]" until the lines are in. None reaches "ready to build": Product L pass 3, the nearest, reads +39.0 interim, under the bar of 50. The reference venture run 2 and the bank credit facility still fail items 18 and 24 and stay "not verified". The reference venture F5-1-SC-11 fails item 28 on independence and stays "not verified". A reading at exactly 50 now passes; no run on file sits at 50.

**The tightening, named.** None. **No bar moves.** 50, 50 and 300 stand, the Phase II 60 stands as a Phase II capital reading, and the £1.4 million profit bar for KR 4.10 is not lowered.

**Why this does not go to Tom first.** Job 2 brings an unstarring to Tom first. Here he asked for it: "Can you also now scan head of verification for any other ways it deviates from FIT and is causing unnecessary failures?" (25 November 2026), on top of "Fit for everything pls" (24 November 2026). Each unstarring follows a FIT line. He hears afterwards, through the Studio Director, and may object.

**What the scan got wrong (rejected or kept).**
- Kept, cautious ends: the scan said to judge the 50 at central inputs. FIT's own Simulate figure (lines 9862 to 9885) reads each measure band end against band end, so the cautious ends are FIT's. Only the stacking across measures moves to print.
- Kept, RB3 sourced ranges: FIT puts key-risk validation before pilot capital (lines 1060 and 7475), and Tom ruled "ready to build" on sourced ranges (21 November 2026). A design without them reads "provisional" and is not failed.
- Rejected, memory gate-fail logs: they are dated history and stop nothing now.
- Rejected, "proceed with conditions" in place of Tom's written acceptance: proceed with conditions is a design review's choice (FIT line 10952), not a way past Simulate's targets. Tom's written acceptance stays.

## Effect of v0.8 (FIT's test) on each scored run

**No verdict changes.** Fact: every scored run fails at least one ★ item (tables below and this seat's verdicts), so none can read "ready to build" or "verified" under any test. Item 32 is new and has not been read on any run; it can add a failing item and cannot remove one. The last column says what each run would read if its ★ items were met. FIT figures are those on file and must be read again under the new section "The FIT test" (inference: most rest on the flat charge on capital, which no longer counts).

| Run | ★ items failing | FIT figures on file: margin, return | If the ★ items are later met |
|---|---|---|---|
| Understudy, fourth reading | 16 | −69.4, −72.9 | provisional; flawed or compromised once read |
| Product L pass 3 | 16 | +66.7, +150 (builder, flat charge); +39.0 interim (`Operations/fit-reading-table.md` line 17) | provisional on the interim +39.0, which is under 50. The only run that could move to "ready to build", and only if a FIT reading at the cautious ends clears 50 |
| Product L pass 2 | 16 | +34.8, +150; −50.6 interim (line 18) | provisional |
| the client venture pass 3 | 16 | −31.6, +18.1 | provisional |
| The reference venture run 2 | 16, 18, 24 | −52.1, −84.3 | provisional |
| Bank credit facility | 16, 18, 24, as scored | +27.0, +5.3 | provisional: both under 50 |
| The reference venture F5-1-SC-11 | 28; item 30 | not read under FIT | provisional |
| Forge 2.0 v10 | 16 | not read under FIT; −100% on both old tests | provisional |

**The easing, named.** Volume moves from its worst end to the stated at-scale volume, as FIT reads it. On Product L pass 3 the builder's FIT figure of +66.7 would clear 50, so this is a possible move from fail to pass. The interim reading of +39.0 does not clear 50. Tom ruled this easing ("Happy to adopt recommendations above too"). **The tightening, named.** The bar rises from 25 to 50. Customer return now decides, at 50 or 300. The flat charge on capital no longer counts as full unit cost. Item 32 can fail a design for a bolt-on. The item 28 scorer must reproduce the FIT reading. **No bar falls below FIT's.** The 50 and 300 are the bottoms of FIT's own ranges, the 300 as Tom ruled on 6 November 2026, and the target return default of 25 is the bottom of the guide's range, with 40 printed beside. So nothing here goes to Tom first.

## Effect of the ready-to-build pass on each scored run

**No verdict changes.** Every scored run fails a ★ item (fact, tables below and this seat's verdicts), so RB1 fails for each. None has an all-worst reading of 25 per cent on both tests on any basis (fact, readings on file):

| Run | ★ items failing | All-worst reading on file | Could it reach ready to build if the ★ items were met? |
|---|---|---|---|
| Understudy, fourth reading | 16 | −79.8% | no, on these figures |
| Understudy pass 2, scheme form | 16, 18, 28 not done | −32.7% every input at its bad end; −13.9% cautious cost | no, on these figures; the key cost's knowledge share has no source (RB3) |
| Product L pass 3 | 16 | fit 75.0%; business 24.5% on my correction, 27.4% with fair corrections, leavers not costed | closest: test (b) sits on the bar, and its inputs are not shown to be sourced |
| the client venture pass 3 | 16 | −34.0% and −32.8% | no |
| the client venture 5J large | not scored; "not verified · unfinished, R8" (10 Nov) | −80.85% | no |
| Marketplace (the reference venture run 3) | not scored | −61.28% | no |
| The reference venture F5-1-SC-11 | 28; item 30 | fit −45.5%, business −57.5% | no |
| Forge 2.0 v10 | 16 | −100% on both | no |

**The easing, named.** A design that meets the pass may now start engineering and the representative pilot before any deciding input is measured. Before, only "verified" opened the pilot. Tom ruled this. **The tightening, named.** Test (b) reads 25 per cent on this pass, not 10, and a deciding input with no data must be measured before the pass.

## Effect of v0.7 on each scored run

**No verdict changes.** Fact: no run in the tables below holds "verified", and v0.7 changes only what "verified" needs and adds a later word. Records that cite "full selling waits for verified" stand as written; they are read against v0.7 from 21 November 2026. **The cost, named:** a design now needs prototypes at three levels before "verified", and a pilot before full selling. A paid test or a paid pilot can still start earlier, under the rules above.

