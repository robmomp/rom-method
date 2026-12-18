---
name: rom-queue
description: Use Rom Queue to estimate waiting times, utilisation and spare capacity when work queues for people or machines. Compare staffing and scheduling options against a service target.
---

# Rom Queue

Answer how long ready work waits before it starts, where the delay comes from and which change to test. Distinguish observed times from model estimates. Give the smallest useful calculation for a narrow question.

## Measure the constraint

Follow one queue at a time. Collect ready, start and finish timestamps, interruptions, staff on duty and abandoned or unfinished jobs. Count arrivals including unserved demand. Compare similar shifts in working time. Check whether jobs are waiting for approval or missing information before blaming capacity. Treat a crew working together on one job as one server.

For each stable period estimate arrivals per hour λ, mean minutes occupied per job s and interchangeable workers c. Measure variability as standard deviation divided by mean (CV) separately for gaps between arrivals and service times. State coverage and missing data. If unknown, show sensitivity around CVs of 1 and label assumptions. Check recorded busy time and average wait against estimates.

## Where the maths comes from

[J. F. C. Kingman’s 1961 paper](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/single-server-queue-in-heavy-traffic/81C55BC00A68FE6D5385638AA0B0AF37) studies one server in heavy traffic. Kingman’s approximation estimates mean queue time from utilisation, variability and service duration. As the spare fraction shrinks, random bursts take longer to clear.

- Capacity per hour = 60c/s. Load ρ = λs/(60c). Spare capacity = capacity − λ. At or above full load do not report a finite steady-state wait. Above capacity estimate backlog growth per hour.
- Set V = (arrival CV² + service CV²)/2. For one server, mean wait W ≈ V × ρ/(1 − ρ) × s minutes. Fictional example. With 12-minute jobs and both CVs at 1, three arrivals per hour give 60% load and 18 minutes of waiting. Four give 80% and 48 minutes.
- For one shared line feeding several independent workers, use the [Allen–Cunneen approximation](https://www.telecomm.at/documents/Queueing_Models_CC.pdf#page=113). Multiply the Erlang C mean wait by V. Erlang C assumes Poisson arrivals, exponential service and no abandonment. The adjustment for general variability is approximate.
- Mean turnaround = W + s. Little’s law gives mean jobs waiting = λW/60. Never treat an average as a percentile or delivery guarantee.

Use the formulas above or, with Python 3, run `python3 scripts/wait.py ARRIVALS_PER_HOUR MINUTES WORKERS ARRIVAL_CV SERVICE_CV` from this skill folder. If you cannot evaluate Erlang C reliably for multiple workers, report capacity and load and explain why the wait is unknown. Assume a stable first-come, first-served queue with independent arrivals and durations. For priority work, batching, separate lines, shift changes or a starting backlog, replay actual events or simulate those rules before setting staffing levels.

## Compare choices

For a mean wait target T and one server, solve ρ ≤ T/(T + Vs) for positive T and V. For pooled workers test increasing whole worker counts until the target is met. Report the assumptions, required headroom and gap from current capacity. For a percentile target inspect the wait distribution instead.

Compare unchanged staffing, smoothing arrivals, shortening tasks, reducing rework and adding cover. Check whether the next stage can absorb the output. Use Rom Break-even (`rom-break-even`) if available to compare incremental cost with evidenced recovered contribution or avoided penalties. Keep hours released separate from cash savings. Propose a trial with a review date, observed wait, quality and backlog checks, and a condition for reversing the change.
