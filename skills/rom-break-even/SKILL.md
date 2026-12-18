---
name: rom-break-even
description: Test the economics of a commercial decision in Rom. Use for price changes, discounts, unit or customer profitability, operating leverage, hiring, automation payback, expansion and sensitivity analysis. Exclude routine bookkeeping.
---

# Rom Break-even

Lead with the threshold that would change the decision. For a narrow calculation show inputs, result and the assumption most likely to invalidate it. For a material recommendation use the decision review below.

## Establish the baseline

Define the alternative to acting, currency, time horizon, customer segment and unit sold. Use realised prices after discounts and refunds. Separate costs that vary with each sale from fixed commitments and costs triggered at capacity limits. Label sources, dates, estimates and unknowns. If evidence is missing, solve for the missing value or give a conditional answer. Never invent a forecast.

Unit contribution = net unit price − variable unit cost. Contribution margin = unit contribution / net unit price. Operating profit = total contribution − fixed operating costs. Keep cash timing separate from accounting profit.

## Choose the relevant test

- **Pricing and discounts.** With positive starting contribution margin m and unchanged unit costs, fixed costs and mix, a price rise r permits a volume loss of r/(m+r). A discount d requires volume growth of d/(m−d). If d ≥ m, no finite positive volume restores the original contribution. Use decimal rates against the original price. Fictional example. At a 36% margin a 9% rise permits 20% volume loss, while a 9% discount requires one third more volume.
- **Changing costs.** Run `python3 scripts/volume.py OLD_PRICE OLD_UNIT_COST OLD_VOLUME NEW_PRICE [NEW_UNIT_COST] [FIXED_COST_CHANGE]` from this skill directory. Enter fixed cost increases as positive amounts over the same period. The calculator preserves baseline operating profit. Round required whole units up. Compare with capacity and plausible demand. Model different segments separately and sum their contributions. Only translate volume loss into customer churn for equal purchase volumes. Check renewals, acquisition, trust and lifetime effects separately.
- **Customer profitability.** Deduct attributable support, returns, fulfilment and acquisition costs once over a common horizon. Show which costs would actually disappear if the customer left. Avoid treating allocated overhead as savings.
- **Growth and leverage.** For constant mix and positive unit contribution, break-even units = fixed costs / unit contribution. Margin of safety = (actual units − break-even units) / actual units for positive sales. For positive operating profit, total contribution / operating profit estimates local profit sensitivity to volume. Near zero profit show absolute changes. Recalculate at each staffing or capacity step and reject thresholds outside the applicable range.
- **Hiring and expansion.** Divide incremental commitments net of evidenced savings by positive incremental contribution per unit. Include ramp time, recruitment, benefits, supervision, displaced work and cannibalisation. Check achievable demand and throughput against required units by period.
- **Automation.** Compare incremental cash flows including setup, migration, training, maintenance, exceptions and failures. Separate released hours from cash savings. Count redeployed capacity only when it generates additional contribution, without double counting. ROI = (benefits − costs) / costs over a stated horizon with positive costs. Find when cumulative net cash first recovers the investment and check later outflows. Report if payback falls outside the horizon.

## Decision review

Compare doing nothing with the proposed intervention and relevant alternatives. Show baseline, downside, base and upside with explicit assumptions, volume, contribution, operating profit and cash impact where available. Call a case expected only with supporting evidence. Vary one uncertain driver at a time to find the reversal point, then stress related changes together. A break-even threshold alone cannot predict demand.

Recommend proceeding, testing, waiting or stopping. State what evidence would change the choice. Propose a review date, accountable role, measurable success and stop conditions, and customer or quality limits. Keep proposed limits distinct from agreed ones.
