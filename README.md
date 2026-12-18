# Rom Method

Rom is a free, practical guide for operators — anyone responsible for turning company strategy into work that teams can deliver.

You might be opening new markets, improving margins or preparing for growth. Rom helps you work out what the company needs to do differently, put the right people, processes and tools in place, and run the work across teams.

## Start with the ambition

Fictional example. A pottery studio wants to supply schools alongside its retail business. Can it fill both sets of orders with its existing kilns? Start by checking how many finished pieces each firing produces.

| Step | Question | What you leave with |
| --- | --- | --- |
| Understand | What must we be able to deliver, by when? | A clear target and the promises we need to keep |
| Observe | What can we reliably deliver today? | Evidence of what works and where we are short |
| Diagnose | What will hold us back first? | A gap we can check before spending money |
| Decide | Where should we invest our time and money? | Priorities and a decision about what can wait |
| Transform | How will teams work together to deliver this? | Responsibilities, deadlines and the order of work |
| Evolve | Are we on course, and what needs to change? | A regular review and a way to correct course |

[Work through the pottery example](skills/rom/references/execution.md) or [start your own delivery plan](skills/rom/assets/delivery.md).

For a narrower decision, see [how a sound studio chooses which recordings to keep](examples/audio.md).

## Where the method comes from

Rom grew out of operational practice. Version 2.1 connects its six questions to [nine published approaches](skills/rom/foundations/README.md). The [source register](skills/rom/foundations/references.md) distinguishes guidance, empirical findings and open questions. Rom's combined approach still needs independent outcome testing.

| Decision | Rom framework |
| --- | --- |
| Can we trust the evidence? | [Visibility assessment](skills/rom/frameworks/visibility-assessment.md) |
| Which complexity creates value? | [Complexity model](skills/rom/frameworks/complexity-model.md) |
| What limits delivery? | [Constraint diagnostic](skills/rom/frameworks/constraint-diagnostic.md) |
| Which option pays for itself? | [Operational economics](skills/rom/frameworks/operational-economics.md) |
| Can we hand over safely? | [Independence assessment](skills/rom/frameworks/independence-assessment.md) |

## Use Rom on your own or with an AI assistant

Use the [method](skills/rom/references/method.md), [diagnostic](skills/rom/references/diagnostic.md) and [field guide](skills/rom/references/field-guide.md) directly, or install the self-contained skill. No API keys, account connections or background jobs are required by the skill.

From this checkout on macOS or Linux run `sh install.sh`. Open a new Codex session in a private business folder. Try one of these prompts.

**Company goal**

> $rom Our studio wants to supply schools while keeping our retail range available. What needs to be ready before we sign a contract?

**Interview**

> $rom Our museum wants to digitise fragile posters. Interview me about the risks before suggesting equipment.

**Plan**

> $rom Build a 90-day plan for a seed library to introduce self-service returns. Flag assumptions and save the plan as ROM.md.

**Review**

> $rom Compare our repair workshop’s trial with the targets in ROM.md. Which changes should we keep?

To use another agent, give it the complete skills/rom folder and ask it to follow SKILL.md. Keep client information in a separate private workspace for each business. Only supply evidence you are authorised to use.

## What a useful result looks like

The [museum example](examples/posters.md) tests a purchase before committing funds. The [workshop review](examples/repairs.md) shows how a team decides whether a faster method is worth keeping.

| Your situation | Starting point |
| --- | --- |
| The problem is plausible but unmeasured | [Visibility plan](skills/rom/assets/visibility.md) |
| You need to choose an intervention | [Operating plan](skills/rom/assets/plan.md) |
| You need a staged rollout | [Conditional roadmap](skills/rom/assets/roadmap.md) |
| You have new evidence | [Review record](skills/rom/assets/review.md) |

## Rom Standards · 1.0.0

Use **$rom-standardise** separately to write or check instructions for recurring work.

Run `sh install.sh --standards` from the checkout. To upgrade this module alone run `sh install.sh --standards --update`. In a new session try these prompts with a procedure or transcript attached.

> $rom-standardise Turn these notes into an SOP. Separate agreed rules from suggestions.

> $rom-standardise Audit this handover. What happens if nobody accepts it?

> $rom-standardise What can an AI assistant safely draft, and what needs human approval?

Read the [seven standards](skills/rom-standardise/standards/index.md), [glossary](skills/rom-standardise/standards/glossary.md), [procedure template](skills/rom-standardise/assets/procedure.md), [audit template](skills/rom-standardise/assets/audit.md) and [worked example](skills/rom-standardise/examples/handover.md). The complete portable module lives in `skills/rom-standardise`. Review changes with the authorised owner before use.

## Publishing rules

All scenarios and test prompts must be independently fictional. Never adapt real work or meeting material. Read the [public repository rule](CONTRIBUTING.md) before sharing changes.

## Maintain Rom Method

Version 2.1.0. Run `sh install.sh --update` after reviewing changes. The installer by default copies only skills/rom into ~/.agents/skills/rom and moves a differing previous copy to ~/.agents/rom-backups. To revert, move the current skill out of the skills directory and restore the previous rom folder from the printed backup path.

Run `python3 verify.py` for packaging checks in a temporary home. Use the [behaviour scenarios](evaluations.md) to evaluate judgement separately. Examples are fictional. The skill does not implement decisions or monitor a business automatically.

## Rom Break-even

Use [Rom Break-even](skills/rom-break-even/SKILL.md) to check how much sales volume, contribution or cash savings a change needs to pay off.

Install with `npx skills add robmomp/rom-method --skill rom-break-even` or run `sh install.sh --break-even` from this checkout.

> $rom-break-even How many extra orders would cover a new hire? Include training costs and check whether we have enough demand.

The optional [volume calculator](skills/rom-break-even/scripts/volume.py) uses Python 3 and the standard library.

## Rom Queue

Use [Rom Queue](skills/rom-queue/SKILL.md) to estimate waiting times and compare staffing, scheduling and variability. The [calculator](skills/rom-queue/scripts/wait.py) uses the Python 3 standard library.

Install with `npx skills add robmomp/rom-method --skill rom-queue` or run `sh install.sh --queue` from this checkout.

## Rom Cash Cycle

Use [Rom Cash Cycle](skills/rom-cash-cycle/SKILL.md) to forecast working capital and identify when profitable orders could leave a cash shortfall. The [calculator](skills/rom-cash-cycle/scripts/cash.py) uses the Python 3 standard library.

Install with `npx skills add robmomp/rom-method --skill rom-cash-cycle` or run `sh install.sh --cash-cycle` from this checkout.

## Rom Org

Use [Rom Org](skills/rom-org/SKILL.md) to trace approvals, clarify who owns the outcome and test what happens when the founder is away.

Install with `npx skills add robmomp/rom-method --skill rom-org` or run `sh install.sh --org` from this checkout.

## Rom Cadence

Use [Rom Cadence](skills/rom-cadence/SKILL.md) to review recurring meetings, compare time commitments and decide how urgent issues reach the right person.

Install with `npx skills add robmomp/rom-method --skill rom-cadence` or run `sh install.sh --cadence` from this checkout.
