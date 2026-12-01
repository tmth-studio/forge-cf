# FIT Startup and IVE: numbering and the price lines

<!-- FIT alignment 24 Nov 2026 -->
> **FIT alignment — 24 November 2026.** Authority: Tom, 24 November 2026: "Fit for everything pls" and "Yes, fix them all". Source: FIT Startup v14 (`06-Resources/IVE/FIT_Startup_snapshot_2026-11-04/landing_page_v14.html`), requirement sections at about lines 4366 to 6660. Fault list: `04-Projects/TMTH_Venture_Studio/Operations/plan-90/kr410-root-cause-2026-11-24.md`, section "Design reviews, Simulate and faults A, D and E", fault 8. Where this file and FIT differ, FIT wins.
>
> - **Change:** the line under the table said FIT Startup "publishes no primers" for R4 to R9. v14 has a full section for each. The line now gives each section's start line (R3 about 4366, R4 4736, R5 5043, R6 5350, R7 5658, R8 5965, R9 6272).
> - **Not changed:** the table, the price lines and the rest of this file.
> - **Open for the Head of R&D:** line 3 still says FIT Startup "is not used for verdicts", and the price-lines section still reads 25% as a pass mark. Item 30 now reads FIT's test (content v0.8). Those lines are outside this fix.

**Owner:** Head of R&D · **Source:** RD-063, 5 November 2026 · **Status:** reference (RD-068, 6 November 2026). FIT Startup is Erik Simanis's method. It is not used for verdicts

## Which text means which

**Changed 24 November 2026 (RD-112; Tom: "Sure").** Requirements now carry FIT Startup's numbers, R1 to R9, in FIT's order. IVE R3 is no longer a requirement: it runs at Simulate as the payment-timing check. Skill folders keep their old numbers. Old run records keep IVE numbers; read them with `04-Projects/TMTH_Venture_Studio/R_and_D/fit-sources/nine-requirements-map-2026-11-24.md`. The table below still holds.

In IVE text, the fit gate, the FIT reading, the `FMOS` figure and `ive-fit-verifier-custom` are IVE's own check. They do not mean FIT Startup.

## Name the system each time

FIT Startup has nine requirements and IVE has ten. The same number can mean different things, so write "FIT Startup R3" or "IVE R3", never a bare number, whenever FIT Startup's numbering is in use.

| FIT Startup | FIT Startup name | IVE | IVE name |
|---|---|---|---|
| FIT Startup R1 | Critical limiting operation | IVE R1 | Circumvent at-scale cost bottleneck |
| FIT Startup R2 | Value bottleneck | IVE R2 | Eliminate customers' value bottleneck |
| none | FIT Startup handles scaling and working capital in its financial model | IVE R3 | Circumvent scaling cost bottleneck |
| FIT Startup R3 | Gateway barrier | IVE R7 | Activate gateway partners |
| FIT Startup R4 | Want | IVE R4 | Want block |
| FIT Startup R5 | Use | IVE R5 | Use block |
| FIT Startup R6 | Buy | IVE R6 | Buy block |
| FIT Startup R7 | Customer defection | IVE R8 | Create a switching cost |
| FIT Startup R8 | Pricing race to the bottom | IVE R9 | Manufacture a resource moat |
| FIT Startup R9 | Supplier control over key input | IVE R10 | Replaceability of key supplier input |

The mapping for FIT Startup R4 to FIT Startup R9 rests on FIT Startup's own text for each requirement, and on The Wrong Level. FIT Startup v14 (`06-Resources/IVE/FIT_Startup_snapshot_2026-11-04/landing_page_v14.html`) has a full section for each requirement, each with its definition, steps and Evaluate Risk. The sections start at about these lines: R3 4366, R4 4736, R5 5043, R6 5350, R7 5658, R8 5965, R9 6272. Read the section before you map or run a requirement. (Corrected 24 November 2026: this line said FIT Startup "publishes no primers" for R4 to R9. That was wrong.)

## Three price lines, three meanings

| Line | Form | What it is |
|---|---|---|
| Screen required revenue per customer (FIT step 3) | investment requirements and assumed penetration | Compares opportunities only. Not a selling price, willingness to pay, a value limit or a design limit (pricing standard 1a, RD-120) |
| FIT Startup's required price | the price at which net present value is zero at the investors' target return | The modelled required price: our full unit cost with return on capital included. Not the line above |
| Capital bar (IVE R2) | from the PCO investment parameters | The same form as FIT Startup's screening price at the PCO |

FIT Startup's 25 to 40 per cent is an annual rate on invested capital. A margin on unit cost is a different quantity. The 25 per cent margin line on the cost floor was removed from the requirement skills on 26 November 2026 (RD-120).

Our simulation page prints FIT Startup's form as "Price at zero net present value", information only, from `ive-fin-sim-custom/scripts/zero_npv_price.py`. We never label it "required". The margin line is "price clearing the target margin". Item 30 v0.5 does not read this figure (the standard, line 86). Item 30 v0.4 did, for one day; that text is a dated record.

The verdict reads item 30 of the run verification standard: margin of safety and customer return. A flat charge on the cost floor decides nothing.

Use the method in our own words. Nothing here implies that Erik Simanis or FIT Startup endorses our work.
