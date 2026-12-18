"""Operating cash forecast using daily sale cohorts and 30-day months."""
import argparse
from math import isfinite

def forecast(cash, sales, growth, margin, expenses, stock, collection, supplier):
    if (not all(map(isfinite, (cash, sales, growth, margin, expenses)))
            or min(sales, expenses) < 0 or growth < -100 or margin > 100
            or any(type(d) is not int or not 0 <= d <= 365 for d in (stock, collection, supplier))):
        raise ValueError("Check amounts, percentages and whole day inputs (0 to 365).")

    def daily(day):
        return sales * (1 + growth / 100) ** max(0, day // 30 + 1) / 30

    def cost(day):
        return daily(day) * (1 - margin / 100)

    def working(end):
        owed = sum(daily(d) for d in range(end - collection, end))
        held = sum(cost(d) for d in range(end, end + stock))
        due = sum(cost(d + stock) for d in range(end - supplier, end))
        return owed + held - due

    rows = []
    previous = working(0)
    for month in range(1, 13):
        end = month * 30
        days = range(end - 30, end)
        revenue = sum(map(daily, days))
        profit = revenue * margin / 100 - expenses
        receipts = sum(daily(d - collection) for d in days)
        payments = sum(cost(d + stock - supplier) for d in days)
        cash += receipts - payments - expenses
        capital = working(end)
        assert abs(receipts - payments - expenses - (profit - capital + previous)) < 0.01
        previous = capital
        rows.append(dict(month=month, sales=round(revenue, 2), profit=round(profit, 2),
                         receipts=round(receipts, 2), payments=round(payments, 2),
                         working_capital=round(capital, 2), cash=round(cash, 2)))
    return rows

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("cash", "sales", "growth", "margin", "expenses", "stock", "collection", "supplier"):
        parser.add_argument(name, type=int if name in ("stock", "collection", "supplier") else float)
    args = parser.parse_args()
    try:
        rows = forecast(**vars(args))
    except ValueError as error:
        parser.error(str(error))
    print("Cycle days:", args.stock + args.collection - args.supplier)
    for row in rows:
        print(row)
    print("First negative month end:", next((r["month"] for r in rows if r["cash"] < 0), "none"))
    print("Maximum month-end gap:", max(0, -min(r["cash"] for r in rows)))
