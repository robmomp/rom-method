# Decision field guide

Use the relevant question independently. The examples follow a fictional embroidery shop.

## Understand

Check how much each finished patch earns after costs that rise with output. A £9 patch using £6 of materials and labour leaves £3. An extra 60 patches would leave £180 before equipment rental or overtime. Check when those costs start.

A club asks for faster samples. Measure the time from artwork submission to a usable sample. Agree what counts as an acceptable colour match.

Write one sentence naming the outcome, affected customer, constraint and deadline. If the goal is volume, check contribution per additional transaction and service capacity first. Revisit the goal if meeting it would increase losses.

## Observe

Use [the diagnostic](diagnostic.md) and [visibility plan](../assets/visibility.md). Inspect an ordinary week and an exception if available. Include unresolved requests to avoid measuring only successes. Find out when the clock starts and stops in each source.

Machine time excludes time waiting for thread. Compare artwork and sample timestamps before buying a faster machine.

### Trace the work

Trace one delayed case and a comparable success. Capture a row at each handover.

| Event | Owner | Input and rule | Active time | Waiting time | Next event or exception |
| --- | --- | --- | --- | --- | --- |
| Artwork arrives | Designer | Check thread colour reference | Unknown | Unknown | Prepare pattern or ask for a colour code |

Follow returns to earlier steps. Mark informal approvals and where work waits overnight. Ask the operator to explain discrepancies between written policy and practice. Check whether improvements would simply move the queue.

## Diagnose

Compare arrivals and productive capacity in the same intervals. If queues grow at peaks but clear later, test shift coverage. If ready work accumulates while staff are free, investigate authority and routing. If repeat contacts drive demand, trace the original service failure. Check whether local targets encourage early closure. Test removing the suspected constraint against downstream capacity.

If incomplete artwork causes delay, complete designs should move faster. If thread runs out, complete designs using scarce colours will wait too. Compare designs of similar size.

State the symptom, likely mechanism, evidence against it and smallest check that would change your judgement. Where causes overlap, estimate their separate reach without counting a case twice.

## Decide

Compare no change, a small intervention and a structural alternative. For each record affected volume, expected effect, confidence, setup cost, ongoing cost, risk, reversibility and time to learn. Prefer the option that relieves the binding constraint. Explain why the runner-up should wait.

A pattern library saves eight minutes on each of 75 monthly designs. That frees ten hours. A £65 subscription still increases spending if wages stay fixed and the team cannot use those hours for paid work.

### Investment check

Show a conservative and an optimistic case when uncertain. Divide one-off spend by positive monthly net cash benefit for simple payback. If the benefit is zero or negative there is no cash payback under those assumptions. Compare across the same time horizon and flag what would have to change.

### Compare designs

Could customers select from a thread chart before sending artwork? Compare the change with stocking extra colours. Check whether customers who need help choosing can still reach the designer.

For the preferred design, describe one standard case and one exception. Specify who has discretion, what they need to see and when to escalate. Protect personal support for sensitive cases.

## Transform

Choose the riskiest assumption. Trial a reversible change on a bounded group. For example, prefill references for one channel and compare with similar requests using the existing flow. Keep approval rules unchanged.

Before starting, agree the denominator, time window, meaningful improvement, unacceptable harm and rollback owner. Track unresolved requests, repeats and errors. If volumes or mix differ materially, treat the result as uncertain. Stop on harm, adjust an inconclusive test and expand only when improvement survives the safeguards.

### Clarify roles and rules

Write the rule as a trigger, required inputs, action, exception, escalation owner and log entry. Have a second operator replay a normal and a failed case. If the operators disagree, capture the missing judgement before encoding a rule.

Example. When a reference matches multiple records, send it to manual review and record the reason. Do not silently choose the first result.

### Only if automation is a candidate

Ask how a bad result would be detected, contained and reversed. Start with suggestions or a shadow run where errors are expensive. Compare recommendations against reviewed cases, including rare exceptions. Preserve human approval where required.

Move from assistance to automatic execution only within tested limits. Name a maintainer, fallback queue and disable procedure. If critical inputs are unreliable, fix the source or retain manual handling.

### Test independent adoption

Ask operators what extra work the new process creates and which targets may encourage workarounds. Pair an outcome metric with a safeguard. For example, check repeat contact alongside fast ticket closure.

Have someone other than the designer train a colleague, recover a failed case and explain how to revise the rule. Hand over only when the team can demonstrate these tasks. Assign gaps to proposed owners.

## Evolve

Use [the review record](../assets/review.md). Compare actual impact with the original case on equivalent populations. Include training, maintenance and time spent correcting errors. Look for displaced delays, adoption differences and unresolved cases.

Keep, change or stop the trial. If design time falls but samples still arrive late, check thread availability and delivery time. Preserve the original decision and explain the change.
