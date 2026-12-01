# Fin-sim model data file — specification (v1.5, 11 November 2026)

**v1.5 (11 November 2026, Head of R&D, RD-081, VA-192; object-after 13 November 2026 with the Head of Verification's countersignature):** a top-level `scale` block. The at-scale volume a year (units × transactions per unit per month × 12) must equal the market size times the share at scale. The market size is read from the venture's market model, where C2 states it for each customer group. The share at scale is argued at C4 (conversion among those reached) and C7 (reach through gateway partners). The builder prints the volume as a share of the market. It prints a warning if that share is above 100% (RD-121, 26 November 2026; it stopped the run before then). It refuses to build if the market size is not the record's figure, or if the volume does not equal market size × share. A model dated on or after 13 November 2026 without the block is refused. An earlier model builds and prints a warning. Reason: a simulation ran on 20.6 million bookings a year with no market size behind it. Against the range then held for the market, that volume was between 10% and 760% of it (feedback log, 11 November 2026). The block sits at top level so no cell address or number moves. Every v1.4 file dated before 13 November 2026 is still valid.

**Record figures (11 November 2026, Head of R&D, RD-082, RD-083, RD-086, VA-193; object-after 13 November 2026 with the Head of Verification's countersignature):** this spec governs the model file. The figures a challenge record prints from it are checked by `.claude/skills/shared/generators/check_record_sums.py --gate`. Each cost is a `COST LINE`, each printed result a `SUM` line, and each cost the text says is in a row an `IN COST LINE` claim. A result that does not recalculate fails the financial limb. No cell, block or number in this spec moves.

**v1.4 (9 November 2026, Head of R&D, RD-076; no change to the data file):** the builder now marks and words the workbook itself. An input whose tier is 4 or blank, or whose source starts with "assumed" or "inferred", prints red on tab 1 in columns B to E. A cell off tab 1 that only repeats such an input prints red, and any number typed off tab 1 prints red. No cell carries a verdict word: tab 10 B8 shows the band (25% or more, 15% to 24%, under 15%) and says it is a reading, not a verdict; tab 19 and tab 20 say "agrees" or "differs" and "all checks agree". The scenario switch on tab 1 B4 takes a fourth value: 4 moves every input to its adverse end, so tab 10 B6 at B4 = 4 reproduces the worst-corner figure live, and a cell beside the worst corner says whether they agree. Scenarios 2 and 3 are all-low and all-high, not worst and best. Reason: the Head of Verification found the red marks and word changes were made by a separate step after the build, the worst corner was typed in with no live check, and B4 = 2 gave −30% against a worst corner of −90% on the the reference venture size-mix model (6 November 2026). No number in any built workbook changes; the check proves it on two models. Every v1.3 file is still valid.

**v1.3 (23 September 2026, Venture Architect, the reference venture; object-after 25 September 2026 17:00 BST):** two optional blocks, `readings` and `price_cases`. With `readings.verdict_reading` set, the verdict cell on tab 10 (B8) reads that reading, not the central margin in B6; the central verdict moves to tab 20 as `verdict_central`. Reason: under VA-171 the verdict is taken on the pessimistic value, which the workbook's central model does not compute, and the the reference venture run-2 audit (NCR-194) found B8 reading the central value while the record ruled on another. New tabs are appended as 20 and 21, so no existing cell address moves. A file without either block builds exactly as before; the test proves it, and a second test proves both new blocks in both directions.

**v1.2 (22 September 2026, object-after 24 September 2026 17:00 BST):** an optional `book` block for a lending venture. `balance_per_transaction` is the balance one transaction carries (for a line priced per £1,000 of drawn balance a month, £1,000 by definition) and `capital_share_of_balance` is the share of that balance the venture funds with its own capital; the rest is deposit-funded. With the block present, tab 7 adds the book one unit carries and the capital held against it to the capital that earns the cost of capital (so the investment return per transaction is the capital charge on the balance lent); tab 15 carries the units running, the loan book, its yearly increase, the deposits and the capital by year; tab 17 shows the book's growth as investing cash and its deposit and capital funding as financing cash (cash-neutral by construction); tab 18 carries loans to customers as an asset, deposits as a liability and the capital held against the book as equity. Names added: `book_per_unit`, `book_capital_per_unit`, `book_at_scale`, `book_capital_at_scale`, `forecast_loan_book_year_N`, `forecast_deposits_year_N`, `forecast_book_capital_year_N`. Reason: the credit facility run (22 September 2026) prices per £1,000 drawn, and its largest cost is the return on the capital held against the balance — a v1.1 file had nowhere to carry it. A file without the block builds exactly as before; the test proves it.

**v1.1 (22 September 2026, object-after 24 September 2026 13:00 BST):** a head-office role's monthly cost, a running amount (unit or head office), a unit one-time cost and a head-office development cost may each be written as a TPM record, not only as a bare number. A banded line is registered on the Master tab like any other input, so the scenario switch, the one-at-a-time sensitivity and the worst corner move it; a bare number stays a constant on its own tab as in v1. Reason: the Traverse run carried its fixed-team and set-up-cost bands in the record, and a v1 file could not reproduce the record's worst corner. Every v1 file is still valid.

The financial simulation writes one data file per venture. The business-case workbook and the business-case document are both built from it, so the two never disagree. The file is plain text in YAML form, named `{slug}-model.yaml`, saved beside the venture's design record.

Example, complete and tested: `.claude/skills/ive-fin-sim-custom/scripts/example-model.yaml`.
Builder: `.claude/skills/ive-fin-sim-custom/scripts/generate_business_case_xlsx.py <model.yaml> [<out-dir>]`.
Test: `.claude/skills/ive-fin-sim-custom/scripts/test_generate_business_case_xlsx.py`.

## Two rules the file obeys

1. **Every load-bearing input is a TPM record**, not a bare number: `{value, low, high, unit, tier, source, adverse}`. `adverse` names the end of the band that lowers the margin of safety (`low` or `high`). The builder moves each input to its adverse end one at a time, sorts the results and names the binding input. If an "adverse" end turns out to raise the margin, the builder prints a warning: fix the label. Inputs that do not move the margin (tax rate, loan term) may be bare numbers.
2. **Steady state, one operating unit, per month.** Every quantity in `market`, `hr`, `assets`, `running` and `startup` describes one last-mile operating unit running at its designed scale, per month. Head office is described once for the whole venture. The year-one cash flow is derived from the steady state by the ramp — it is not entered separately.

## Blocks

### `venture`
`name` · `slug` (file-safe) · `one_line` · `currency` (ISO code, default GBP) · `date` · `unit_name` (what one operating unit is called) · `unit_description` · `design_record` (path to the venture design record the numbers come from).

### `market` — IFC step 1, bound the unit
| key | meaning |
|---|---|
| `total_reachable_population` | people, households or firms the venture can reach at scale (geographic reach × density) |
| `non_viable_share` | share of the reachable population screened out as not viable |
| `unit_population` | reachable population one operating unit serves. Number of units = reachable ÷ this, rounded up |
| `penetration_steady_state` | share of the unit's viable population that becomes customers |
| `transactions_per_customer_per_month` | frequency |

### `scale` — the volume read from a market size (v1.5, VA-192)
| key | meaning |
|---|---|
| `tam_model` | path to the venture's market model, relative to this file |
| `segments` | the customer groups in that model the volume is drawn from |
| `market_size` | `{value, unit, source}`. `value` equals the sum of the named groups' `market_size.count.value` in the market model, within 0.5% |
| `share_at_scale` | TPM record `{value, low, high, tier, source}` plus `argued_at: {C4, C7}`, each naming the argument in that challenge's record. Above 0 and at or below 1 |

The builder checks that the volume a year equals `market_size.value` × `share_at_scale.value`, within 1%. It writes the line "volume X a year = Y% of a market of Z" to the run output and the cell index.

### `products` — list, up to four (the Start Up Loans sales sheet holds four)
`name` · `share_of_transactions` (shares sum to 1) · `price` (the selected selling price from R2's price selection, at or below willingness to pay; never the Screen required revenue per customer and never cost × 1.25; pricing standard section 1a, RD-120) · `cost_of_goods` per transaction.

### `hr` — IFC step 2, activities to headcount
- `available_hours_per_person_month` — productive hours, not contracted hours.
- `unit_roles` — map of role → `{monthly_cost}` (fully loaded: salary, on-costs, employer contributions).
- `unit_activities` — list of `{activity, role, minutes, driver, multiplier, note}`. `driver` is one of `per_transaction`, `per_customer_month`, `per_unit_month`. `multiplier` scales the driver quantity: 0.6 when the activity applies to 60% of transactions; 1.3 when there are 1.3 contacts per booking. Hours per month = minutes ÷ 60 × driver quantity × multiplier. Headcount per role = hours ÷ available hours, rounded up to whole people; the workbook shows utilisation so a role at 40% is visible.
- `head_office_roles` — list of `{role, count, monthly_cost}`. `monthly_cost` may be a TPM record (v1.1).

### `assets` — IFC step 2, depreciation
`unit` and `head_office` lists of `{name, cost, life_months, quantity}` or `{name, cost, life_months, quantity_driver: per_head}` (one per head of unit staff). Depreciation per month = cost × quantity ÷ life.

### `running` — IFC step 2, general running costs
`unit` list of `{name, driver, amount}` with `driver` one of `per_unit_month`, `per_transaction`, `per_customer_month`, `per_head`. `head_office` list of `{name, amount}` per month. `amount` may be a TPM record (v1.1).

### `startup` — IFC step 3, investment costs
`unit_one_time` list of `{name, cost}` (`cost` may be a TPM record, v1.1) · `working_capital_months` (working capital = months × (cost of goods + staff + running) per month) · `head_office_development` list of `{name, cost}` (`cost` may be a TPM record, v1.1) · `investment_period_months` (start-up and development are spread over this period as a monthly charge).

### `finance`
`cost_of_capital_annual` · `tax_rate` (applied to the investment return) · `head_office_target_ebit_margin` (head-office target profit = head-office cost × this) · `target_margin` (0.25 — the registry's per-requirement gate).

### `book` — optional, a lending venture (v1.2)
`balance_per_transaction` (the balance outstanding that one transaction carries; a TPM record) · `capital_share_of_balance` (the share of that balance funded by the venture's own capital, a TPM record; the remainder is funded by deposits or another liability). Present only when the venture lends: the capital held against the book earns the cost of capital on tab 7, and the book, its deposits and its capital appear on tabs 15, 17 and 18. The book at any year end = balance per transaction × transactions per unit × units running (units open at the start of the year at steady state, the year's new cohort at its month-twelve share).

### `cashflow` — the Start Up Loans twelve-month forecast
`year1_units` (operating units open in year one) · `year1_head_office_share` (the share of the at-scale head-office staff and running cost carried in year one — the launch head office; default 1.0) · `ramp_share_of_steady_state` (twelve numbers, each month's volume as a share of steady state) · `opening_balance` · `loan_amount` · `loan_rate_annual` · `loan_term_months` (repayment is a level monthly instalment) · `other_equity` (month one) · `stress_revenue_reduction` (0.10 — the template's test).

Year-one unit staff are costed in full from month one (a unit opens with its team). Head-office staff and running costs are charged at `year1_head_office_share`; head-office development and capital are paid in month one in full. Running costs with `per_unit_month` and `per_head` drivers are charged in full; those with `per_transaction` and `per_customer_month` drivers follow the ramp. Start-up costs, capital assets and head-office development are paid in month one.

### `forecast` — the three forecast financial statements, by year (tabs 15 to 18)
`years` (default 5) · `units_open_by_year` (operating units open at each year end; the first value must equal `cashflow.year1_units`) · `head_office_share_by_year` (the first value must equal `cashflow.year1_head_office_share`) · `equity_raised_by_year` (the first value must equal `cashflow.other_equity`). If the block is absent the builder forecasts five years with year one repeated and no further equity.

Rules the forecast keeps, stated on the tabs: a cohort of units opens at the start of its year and follows the year-one ramp; units already open run at steady state; start-up costs and head-office development are charged to profit when paid; an asset is replaced in the year that holds the month after its life ends, and depreciation is capped at what remains to be written off; the loan is the level monthly instalment on tab 14, split into principal and interest by year; tax is charged on profit after losses brought forward and paid the year after it is charged; a cash business — no debtors, creditors or stock; later funding is equity. Year one of the forecast closes at the same cash balance as month twelve on tab 14, and the Check tab proves it.

### `readings` — optional, figures read outside the central model (v1.3)
`source_files` (a map from a short key to a file path, relative to the model file) · `verdict_reading` (optional: the name of the reading tab 10's verdict reads) · `note` · `items`, a list of `{name, label, unit, tier, owner, source}` with exactly one of:
- `from: {file, path}` — a value copied at build from a named file by dotted path (for example a margins file). Re-run the builder when the file changes.
- `value` — a literal number or text.
- `formula` — a live formula over other readings, written `{rd:name}`, and Master inputs, written `{in:key}` (for example `{in:product.0.cogs}`). Only `+ - * /` and brackets are allowed.

An item may carry `check_against` (`rd:name` or `in:key`) and `check_tolerance`; column G then reads "agrees" or "differs", and `readings_checks` reads "all agree" when every check agrees (v1.4). `owner` names a role, never a person. Tier 4 readings print red. Each item is named `rd_<name>` and listed in the cell index.

### `price_cases` — optional, the forecast at other fees (v1.3)
A list of `{price, label, status}`. For each case the builder scales every product price so revenue per transaction equals `price`, holds every other input at its base value, and writes the forecast statements by year (revenue, operating profit, profit after tax, closing cash, net assets), the central margin of safety and the lowest closing cash on tab 21. They are values computed by the builder, labelled as not live; the prices on tab 1 drive every other tab. The first block on tab 21 is the tab 1 price, linked live. Names: `pc<N>_revenue_year_<Y>`, `pc<N>_operating_profit_year_<Y>`, `pc<N>_profit_after_tax_year_<Y>`, `pc<N>_closing_cash_year_<Y>`, `pc<N>_net_assets_year_<Y>`, `pc<N>_<measure>_total`, `pc<N>_margin_of_safety`, `pc<N>_lowest_closing_cash`, with N counting from 1.

## What the builder computes (so the file need not)

Number of units · customer base · transactions · revenue and cost of goods by product · hours, headcount and cost by role · depreciation · running cost · working capital · start-up charge · investment return · tax · head-office total and its allocation per unit · whole cost per unit and per transaction · interim price · margin of safety = (price − cost) ÷ cost · band against the registry gates (25% or more, 15% to 24%, under 15%; a reading, not a verdict, v1.4) · price clearing the target margin = cost × (1 + target), printed by the builder today as information only; it decides nothing and is neither the modelled required price nor item 30's margin of safety (RD-120) · that price by product (same uplift) · one-at-a-time sensitivity and the binding input · worst-corner margin · unit and venture profit and loss · year-one sales, cash flow and the stress test · the roll-out, the loan schedule and asset replacement by year · the forecast profit and loss, cash flow and balance sheet by year · the Check tab.

## Where the numbers come from

| block | source in the design record |
|---|---|
| `market` | PCO and R2 (the key market characteristic and the target customer); R3 (the operating unit and its population) |
| `products.price` | R2 selected selling price and willingness to pay; R6 (what people pay for) |
| `products.cost_of_goods`, `hr`, `assets`, `running` | R1 cost floor — the activity-based cost build |
| `startup` | R3 (the scaling architecture) and the launch plan |
| `finance` | the finance standard; cost of capital from the funding route |
| `cashflow` | the launch plan's ramp; the funding route |
| `forecast` | the scaling architecture (R3) for units by year; the funding route for equity by year |

Two optional top-level keys name the first block, which is always the tab 1 price and is live: `price_cases_base_label` (default "At the tab 1 price (live)") and `price_cases_base_status` (a line printed in red under the label). A `from` reading may resolve to text when its `unit` is `text`; it is copied as text and cannot enter a formula. Both added 23 September 2026 so a model can label its own price, for example as a delegated fee of record.
