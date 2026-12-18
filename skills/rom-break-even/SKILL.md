---
name: rom-break-even
description: Use Rom Break-even for pricing, discounts, customer profitability, hiring, expansion, operating leverage and automation payback. Test sales and savings thresholds. Exclude routine bookkeeping.
---

# Rom Break-even

Lead with the threshold that would change the decision. For a narrow calculation show inputs, result and the assumption most likely to invalidate it. For a material recommendation use the decision review below.

## Establish the baseline

Define the alternative to acting, currency, time horizon, customer segment and unit sold. Use realised prices after discounts and refunds. Separate costs that vary with each sale from fixed commitments and costs triggered at capacity limits. Label sources, dates, estimates and unknowns. If evidence is missing, solve for the missing value or give a conditional answer. Never invent a forecast.

Unit contribution = net unit price − variable unit cost. Contribution margin = unit contribution / net unit price. Operating profit = total contribution − fixed operating costs. Keep cash timing separate from accounting profit.

## Where the pricing method comes from

When explaining a price change, show how contribution per sale changes and why that changes the volume required. This is break-even sales analysis, an application of cost–volume–profit analysis. The target here is the original operating profit, which may be above or below zero. [Andreas Hinterhuber, What every manager should know about pricing, p. 3](https://publications.pricingsociety.com/wp-content/uploads/2023/10/Pricing_What_Every_Manager_Should_Know.pdf#page=3) attributes the formula to Smith and Nagle (1994).

A separate illustration explains the interest in pricing. In [Managing Price, Gaining Profit (1992), Exhibit 1](https://hbr.org/1992/09/managing-price-gaining-profit), McKinsey’s Michael Marn and Robert Rosiello modelled the average economics of 2,463 companies. Raising price 1% at constant volume increased operating profit 11.1% in that model. Increasing volume 1% at constant price raised it 3.3%. An extra sale incurs variable costs while a price increase on an existing sale can contribute the full increase. Never use these historical sensitivities as a forecast for a particular business.

## Derive the sales threshold

Let P be the original unit price, C the variable unit cost, Q the original quantity and F fixed costs. Set m = (P − C)/P. Express the price rise r and the fraction of volume lost x as decimals. Assume unchanged unit costs, mix and fixed costs.

1. Original operating profit is Q × P × m − F.
2. The new contribution per sale is P × (1 + r) − C = P × (m + r). New profit is Q × (1 − x) × P × (m + r) − F.
3. Equate profits. Cancel F and divide by Q × P. This gives (1 − x) × (m + r) = m.
4. Keep m/(m + r) of sales. The fraction you can lose is x = 1 − m/(m + r) = r/(m + r). Round required units up before subtracting them from the original quantity.

A thinner starting margin makes the same price rise a larger proportional gain in contribution. For a discount d, replace r with −d. The negative loss means extra volume is required, provided the new contribution stays positive.

## Choose the relevant test

- **Pricing and discounts.** With positive starting contribution margin m and unchanged unit costs, fixed costs and mix, a price rise r permits a volume loss of r/(m+r). A discount d requires volume growth of d/(m−d). If d ≥ m, no finite positive volume restores the original contribution. Use decimal rates against the original price. Fictional example. At a 36% margin a 9% rise permits 20% volume loss, while a 9% discount requires one third more volume.
- **Changing costs.** For positive unit contributions, divide (original volume × original unit contribution + change in fixed costs) by the new unit contribution. Set a negative result to zero. Optionally run `python3 scripts/volume.py OLD_PRICE OLD_UNIT_COST OLD_VOLUME NEW_PRICE [NEW_UNIT_COST] [FIXED_COST_CHANGE]` from this skill directory. Enter fixed cost increases as positive amounts over the same period. This preserves at least the baseline operating profit. Round required whole units up. Compare with capacity and plausible demand. Model different segments separately and sum their contributions. Only translate volume loss into customer churn for equal purchase volumes. Check renewals, acquisition, trust and lifetime effects separately.
- **Customer profitability.** Deduct attributable support, returns, fulfilment and acquisition costs once over a common horizon. Show which costs would actually disappear if the customer left. Avoid treating allocated overhead as savings.
- **Growth and leverage.** For constant mix and positive unit contribution, break-even units = fixed costs / unit contribution. Margin of safety = (actual units − break-even units) / actual units for positive sales. For positive operating profit, total contribution / operating profit estimates local profit sensitivity to volume. Near zero profit show absolute changes. Recalculate at each staffing or capacity step and reject thresholds outside the applicable range.
- **Hiring and expansion.** Divide incremental commitments net of evidenced savings by positive incremental contribution per unit. Include ramp time, recruitment, benefits, supervision, displaced work and cannibalisation. Check achievable demand and throughput against required units by period.
- **Automation.** Compare incremental cash flows including setup, migration, training, maintenance, exceptions and failures. Separate released hours from cash savings. Count redeployed capacity only when it generates additional contribution, without double counting. ROI = (benefits − costs) / costs over a stated horizon with positive costs. Find when cumulative net cash first recovers the investment and check later outflows. Report if payback falls outside the horizon.

## Decision review

Compare doing nothing with the proposed intervention and relevant alternatives. Show baseline, downside, base and upside with explicit assumptions, volume, contribution, operating profit and cash impact where available. Call a case expected only with supporting evidence. Vary one uncertain driver at a time to find the reversal point, then stress related changes together. A break-even threshold alone cannot predict demand.

Recommend proceeding, testing, waiting or stopping. State what evidence would change the choice. Propose a review date, accountable role, measurable success and stop conditions, and customer or quality limits. Keep proposed limits distinct from agreed ones.
