# Rom Method

Rom is a free, practical guide for operators — anyone responsible for turning company strategy into work that teams can deliver.

You might be opening new markets, improving margins or preparing for growth. Rom helps you work out what the company needs to do differently, put the right people, processes and tools in place, and run the work across teams.

## Download the skills

### All seven skills in Claude

**[Download the Rom Method plugin for Claude (ZIP)](https://github.com/robmomp/rom-method/releases/latest/download/rom-method-plugin.zip)**

1. Download the ZIP above and **leave it zipped**.
2. Open [Claude Plugins](https://claude.ai/plugins), choose **Add → Upload plugin** and select `rom-method-plugin.zip`. If your sidebar shows **Customize**, open **Customize → Plugins**.
3. Enable the `rom-method` plugin. Type `/` in a new chat to see the seven skills, or ask for one by name.

Try this fictional example.

> Use Rom. Our studio wants to supply schools while keeping our retail range available. What needs to be ready before we sign a contract?

### Individual skills and chat guides

The [Claude plugin](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) includes every skill below. If you only want one, download its ZIP and follow [Claude’s skill upload instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude). If uploads are restricted, attach a Markdown guide to your chat.

| Skill | Use it to | Claude upload | Chat attachment |
| --- | --- | --- |
| **Rom Method** | Turn a company goal into a delivery plan | [Download ZIP](https://github.com/robmomp/rom-method/releases/latest/download/rom.zip) | [Markdown](https://github.com/robmomp/rom-method/releases/latest/download/rom-guide.md) |
| **Rom Standards** | Write or audit a procedure or handover | [Download ZIP](https://github.com/robmomp/rom-method/releases/latest/download/rom-standardise.zip) | [Markdown](https://github.com/robmomp/rom-method/releases/latest/download/rom-standardise-guide.md) |
| **Rom Break-even** | Check whether a price change or investment pays off | [Download ZIP](https://github.com/robmomp/rom-method/releases/latest/download/rom-break-even.zip) | [Markdown](https://github.com/robmomp/rom-method/releases/latest/download/rom-break-even-guide.md) |
| **Rom Cash Cycle** | Find cash shortfalls before taking on more work | [Download ZIP](https://github.com/robmomp/rom-method/releases/latest/download/rom-cash-cycle.zip) | [Markdown](https://github.com/robmomp/rom-method/releases/latest/download/rom-cash-cycle-guide.md) |
| **Rom Queue** | Estimate waiting times and compare staffing options | [Download ZIP](https://github.com/robmomp/rom-method/releases/latest/download/rom-queue.zip) | [Markdown](https://github.com/robmomp/rom-method/releases/latest/download/rom-queue-guide.md) |
| **Rom Org** | Clarify who can make a decision | [Download ZIP](https://github.com/robmomp/rom-method/releases/latest/download/rom-org.zip) | [Markdown](https://github.com/robmomp/rom-method/releases/latest/download/rom-org-guide.md) |
| **Rom Cadence** | Improve meetings and follow-up | [Download ZIP](https://github.com/robmomp/rom-method/releases/latest/download/rom-cadence.zip) | [Markdown](https://github.com/robmomp/rom-method/releases/latest/download/rom-cadence-guide.md) |

Rom Break-even, Rom Cash Cycle and Rom Queue include optional Python calculators. All seven skills work independently.

### In other chat apps

In ChatGPT, use the Skills menu if your workspace supports [skill uploads](https://help.openai.com/en/articles/20001066-skills-in-chatgpt). In any assistant that reads text, attach the Markdown guide or paste the relevant sections and ask it to use them. Each guide includes the skill’s references and templates. Keep your own business plan in a separate `ROM.md` file.

### In a project

Project installs are separate from chat uploads. To install [Agent Skills](https://agentskills.io/specification) for Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot or [another supported agent](https://github.com/vercel-labs/skills#supported-agents), run this command in your project and choose the skills and agents you use.

```sh
npx skills add robmomp/rom-method
```

Add `--skill rom` for the core alone or `--skill '*'` for all seven. For a manual install, copy the complete skill folder into the directory your agent watches. On macOS or Linux, `sh install.sh` from this checkout copies the core to `~/.agents/skills/rom` for agents that read that directory.

Start a new session and check the skill list if the app has one. If the assistant cannot find Rom, select the skill by its folder name or point it to the installed `SKILL.md`. The `agents/openai.yaml` files supply optional Codex menu prompts. All shared instructions live in Markdown and the three Python calculators are optional.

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

## More prompts to try

Use the [method](skills/rom/references/method.md), [diagnostic](skills/rom/references/diagnostic.md) and [field guide](skills/rom/references/field-guide.md) directly, or install the self-contained skill. No API keys, account connections or background jobs are required by the skill.

These prompts are fictional. Attach any plan or results the assistant needs.

**Interview**

> Use Rom. Our museum wants to digitise fragile posters. Interview me about the risks before suggesting equipment.

**Plan**

> Use Rom. Build a 90-day plan for a seed library to introduce self-service returns. Flag assumptions and give me a plan I can save as ROM.md.

**Review**

> Use Rom. Compare our repair workshop’s trial with the targets in ROM.md. Which changes should we keep?

Keep client information in a separate private workspace for each business. Only supply evidence you are authorised to use.

## What a useful result looks like

The [museum example](examples/posters.md) tests a purchase before committing funds. The [workshop review](examples/repairs.md) shows how a team decides whether a faster method is worth keeping.

| Your situation | Starting point |
| --- | --- |
| The problem is plausible but unmeasured | [Visibility plan](skills/rom/assets/visibility.md) |
| You need to choose an intervention | [Operating plan](skills/rom/assets/plan.md) |
| You need a staged rollout | [Conditional roadmap](skills/rom/assets/roadmap.md) |
| You have new evidence | [Review record](skills/rom/assets/review.md) |

## Rom Standards · 1.0.0

Use [Rom Standards](skills/rom-standardise/SKILL.md) to write or check instructions for recurring work.

Install with `npx skills add robmomp/rom-method --skill rom-standardise` or run `sh install.sh --standards` from this checkout. Try these prompts with a procedure or transcript attached.

> Use Rom Standards. Turn these notes into an SOP. Separate agreed rules from suggestions.

> Use Rom Standards. Audit this handover. What happens if nobody accepts it?

> Use Rom Standards. What can an AI assistant safely draft, and what needs human approval?

Read the [seven standards](skills/rom-standardise/standards/index.md), [glossary](skills/rom-standardise/standards/glossary.md), [procedure template](skills/rom-standardise/assets/procedure.md), [audit template](skills/rom-standardise/assets/audit.md) and [worked example](skills/rom-standardise/examples/handover.md). The complete portable module lives in `skills/rom-standardise`. Review changes with the authorised owner before use.

## Rom Break-even

Use [Rom Break-even](skills/rom-break-even/SKILL.md) to check how much sales volume, contribution or cash savings a change needs to pay off.

Install with `npx skills add robmomp/rom-method --skill rom-break-even` or run `sh install.sh --break-even` from this checkout.

> Use Rom Break-even. How many extra orders would cover a new hire? Include training costs and check whether we have enough demand.

The optional [volume calculator](skills/rom-break-even/scripts/volume.py) uses Python 3 and the standard library.

## Rom Queue

Use [Rom Queue](skills/rom-queue/SKILL.md) to estimate waiting times and compare staffing, scheduling and variability. The [calculator](skills/rom-queue/scripts/wait.py) uses the Python 3 standard library.

Install with `npx skills add robmomp/rom-method --skill rom-queue` or run `sh install.sh --queue` from this checkout.

> Use Rom Queue. How would staggered appointments affect the wait for a repair?

## Rom Cash Cycle

Use [Rom Cash Cycle](skills/rom-cash-cycle/SKILL.md) to forecast working capital and identify when profitable orders could leave a cash shortfall. The [calculator](skills/rom-cash-cycle/scripts/cash.py) uses the Python 3 standard library.

Install with `npx skills add robmomp/rom-method --skill rom-cash-cycle` or run `sh install.sh --cash-cycle` from this checkout.

> Use Rom Cash Cycle. Can we pay our suppliers if our largest customer pays a month late?

## Rom Org

Use [Rom Org](skills/rom-org/SKILL.md) to trace approvals, clarify who owns the outcome and test what happens when the founder is away.

Install with `npx skills add robmomp/rom-method --skill rom-org` or run `sh install.sh --org` from this checkout.

> Use Rom Org. Which decisions would stall if the founder took a week off?

## Rom Cadence

Use [Rom Cadence](skills/rom-cadence/SKILL.md) to review recurring meetings, compare time commitments and decide how urgent issues reach the right person.

Install with `npx skills add robmomp/rom-method --skill rom-cadence` or run `sh install.sh --cadence` from this checkout.

> Use Rom Cadence. Which weekly updates could we share in writing without delaying decisions?

## Publishing rules

All scenarios and test prompts must be independently fictional. Never adapt real work or meeting material. Read the [public repository rule](CONTRIBUTING.md) before sharing changes.

## Maintain Rom Method

Version 2.1.0. For shell installs, run `sh install.sh --update` after reviewing changes. For a specialist, keep its flag before `--update`, as in `sh install.sh --standards --update`. The installer by default copies only skills/rom into ~/.agents/skills/rom and moves a differing previous copy to ~/.agents/rom-backups. To revert, move the current skill out of the skills directory and restore the previous rom folder from the printed backup path.

Run `python3 verify.py` for packaging checks in a temporary home. To refresh the [public downloads](https://github.com/robmomp/rom-method/releases/latest), run `python3 package_skills.py` in a clean checkout and attach `dist/rom-method-plugin.zip`, the seven individual skill ZIPs and the seven Markdown guides to the next GitHub release. Keep the filenames stable so the links above keep working.

Use the [behaviour scenarios](evaluations.md) to evaluate judgement separately. Examples are fictional. The skill does not implement decisions or monitor a business automatically.
