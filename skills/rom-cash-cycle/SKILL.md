---
name: rom-cash-cycle
description: Use Rom Cash Cycle to forecast cash, the cash conversion cycle and working capital, test payment terms and stock levels, and find funding gaps before accepting orders or expanding.
---

# Rom Cash Cycle

Lead with the first cash shortfall, lowest balance and funding needed to protect the agreed reserve. Distinguish timing pressure from losses. Give a narrow calculation when that answers the question.

## Where the method comes from

[Richards and Laughlin (1980)](https://doi.org/10.2307/3665310) described liquidity through the cash conversion cycle. Inventory ties up money before sale. Customer credit delays collection. Supplier credit postpones payment. Measure all three over the same period of D days.

- Inventory days = D × average inventory at cost / cost of goods sold.
- Collection days = D × average trade receivables / credit sales.
- Supplier days = D × average trade payables / credit purchases.
- Cash conversion cycle = inventory days + collection days − supplier days.

Use average balances from comparable dates. Flag zero denominators, seasonality and proxies such as cost of sales for purchases. For services without stock use zero inventory days. A negative cycle means receipts typically precede supplier payments. Other commitments can still exhaust cash.

Operating working capital = stock + trade receivables − trade payables. With steady activity use daily cost × inventory days + daily credit sales × collection days − daily credit purchases × supplier days. Multiplying total sales by cycle days mixes different cost bases.

## Forecast the gap

Collect opening unrestricted cash, aged invoices and bills, inventory, credit mix, actual payment lags, planned orders, margin and dated outflows. Keep confirmed commitments separate from proposals. Use a dated cash schedule for real decisions, including payroll, taxes, debt, capital spending and committed funding. Reconcile to bank balances. Check daily lows near large payments even when month ends are positive.

For a simplified 12-month scenario, use the cash equation below or run this optional calculator from the skill folder. Without a calculator, show the receipts and payments by date and flag any periods you cannot verify.

`python3 scripts/cash.py OPENING_CASH BASE_MONTH_SALES MONTHLY_GROWTH_PCT GROSS_MARGIN_PCT MONTHLY_EXPENSES STOCK_DAYS COLLECTION_DAYS SUPPLIER_DAYS`

The model assumes steady past sales, growth from month one, uniform trading within 30-day months and identical terms for all orders. Each sale is collected after collection days. Buy its stock inventory days before sale and pay after supplier days. Forecast beyond month 12 for advance purchases. Opening cash already reflects earlier commitments. Each scenario assumes its own opening stock and invoice balances. Changing terms today requires scheduling existing contracts separately.

Monthly operating profit = sales × gross margin − monthly expenses. Closing cash = opening cash + receipts − supplier payments − cash expenses. Check that cash change equals operating profit less the increase in operating working capital under these simplified assumptions. Exclude financing, taxes, noncash charges and capital spending from this illustration. Negative balances show unfunded needs. The model assumes trading continues.

## Test a decision

Compare the base case with slower collections and practical alternatives. Hold other drivers constant first. Check stockouts, early payment discounts, supplier consent and lost sales. Find the first period below reserve and maximum gap across periods. Test a range of growth rates and report the highest tested rate meeting the cash floor, horizon and step size. Do not extrapolate indefinitely or assume faster growth always consumes cash.

When available, use Rom Break-even (`rom-break-even`) for profitability and Rom Queue (`rom-queue`) for delivery capacity. Give the next decision, who can make it, the evidence needed and the date to review actual receipts. Never assume borrowing is available or recommend unagreed late payments.
