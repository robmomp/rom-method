"""Calculate volume required to preserve operating profit for a single product."""
import argparse
from fractions import Fraction
from math import ceil

def required_volume(old_price, old_cost, units, new_price, new_cost=None, fixed_delta=0):
    if new_cost is None:
        new_cost = old_cost
    if min(old_price, new_price, units) <= 0 or min(old_cost, new_cost) < 0:
        raise ValueError("Use positive prices and volume, and nonnegative unit costs.")
    if old_price <= old_cost or new_price <= new_cost:
        raise ValueError("This model requires positive unit contribution before and after the change.")
    return max(0, (units * (old_price - old_cost) + fixed_delta) / (new_price - new_cost))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("old_price", "old_cost", "units", "new_price"):
        parser.add_argument(name, type=Fraction)
    parser.add_argument("new_cost", nargs="?", type=Fraction)
    parser.add_argument("fixed_delta", nargs="?", type=Fraction, default=0)
    args = parser.parse_args()
    try:
        target = required_volume(**vars(args))
    except ValueError as error:
        parser.error(str(error))
    print(f"Minimum volume: {target} units. Whole units: {ceil(target)}.")
    print(f"Volume change at threshold: {float(target / args.units - 1):+.4%}")
