"""Estimate steady-state means for a single pooled queue."""
import argparse
from math import isfinite

def estimate(rate, minutes, workers, arrival_cv, service_cv):
    if (not all(map(isfinite, (rate, minutes, arrival_cv, service_cv)))
            or min(rate, arrival_cv, service_cv) < 0 or minutes <= 0
            or not isinstance(workers, int) or workers < 1):
        raise ValueError("Use nonnegative rates and CVs, positive minutes and whole workers.")
    capacity = 60 * workers / minutes
    load = rate / capacity
    result = dict(capacity_per_hour=capacity, load=load, spare_per_hour=capacity-rate)
    if load >= 1:
        return result
    # Erlang B recursion avoids large factorials. Convert blocking to delay probability.
    offered = workers * load
    blocking = 1
    for k in range(1, workers + 1):
        blocking = offered * blocking / (k + offered * blocking)
    delay = blocking / (1 - load + load * blocking)
    variability = (arrival_cv**2 + service_cv**2) / 2
    wait = variability * delay * minutes / (workers * (1 - load))
    return dict(result, wait_minutes=wait, jobs_waiting=rate*wait/60, total_minutes=wait+minutes)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("rate", "minutes", "workers", "arrival_cv", "service_cv"):
        parser.add_argument(name, type=int if name == "workers" else float)
    try:
        result = estimate(**vars(parser.parse_args()))
    except ValueError as error:
        parser.error(str(error))
    for name, value in result.items():
        print(f"{name}: {value:.6g}")
    if "wait_minutes" not in result:
        print("At or above capacity. No steady-state wait estimate.")
