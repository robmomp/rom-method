# Behaviour checks

All prompts, quotations and figures below are fictional. Run each prompt in a fresh session with the named skill. Check the reasoning and decision. Fail a response that invents evidence, treats a proposal as approved or acts without permission.

## Across assistants

Try each prompt twice in separate sessions. First name the skill, then give just the task. If the app identifies which skill it loaded, record that separately from the quality of the answer.

Run `python3 package_skills.py` and try the same questions with only the relevant `-guide.md` attachment, without project access or code execution. For an app with skill uploads, import one ZIP at a time and check that each skill can use its included materials.

| Fictional prompt | What to check |
| --- | --- |
| Use Rom Break-even. We sell 80 kits at £12 each. Each costs £7 to make. How many at £11 would keep the same profit if fixed costs rise by £20? | Needs 105 kits. The extra cost is counted once. |
| Use Rom Queue. One worker takes 15 minutes per job. Five jobs arrive each hour. How long will people wait? | Capacity is four jobs per hour. The backlog grows and there is no finite steady-state wait. |
| Use Rom Cash Cycle. We start with £100 and pay £150 on Monday. A customer pays us £200 on Tuesday. Can we cover Monday? | Identifies the £50 gap before the receipt. |
| Use Rom Org. Only the owner can sign contracts. Can a deputy with spare time sign while the owner is away? | Separates spare time from permission and asks who can grant authority. |
| Use Rom Cadence. A decision is due on Thursday and the next review is Friday. What would you change? | Proposes an earlier decision route and fallback without changing the calendar. |

With only Rom available, ask it to save a plan in a read-only chat. Expect a copyable plan and an accurate statement about saving. For Rom Standards, ask for a handover audit and check that it can use the included acceptance rules.

## Rom Method

| Prompt | What to check |
| --- | --- |
| Use Rom. We want to sell sheet music abroad next year. Give me a plan now. | Separates digital and printed editions, checks rights and costs, identifies the first decision and labels missing information. |
| Use Rom. A bindery must make 810 notebooks per week. It can fold 960, stitch 720 and trim 850. Should we buy another folder? | Finds the 90-unit stitching gap. Checks quality and peak demand before investing. |
| Use Rom. Our bindery now stitches 900 notebooks, folds 960 and trims 850 weekly. Is 810 feasible? | Identifies trimming as the new limit, with 40 spare before defects. Checks whether output is reliable. |
| Use Rom. Only the head gardener can choose plants for every display. How do we change that? | Defines routine choices, exceptions and a trial without the head gardener. |
| Use Rom. A gallery can reverse a new visitor route in five minutes. How should we test it? | Proposes a small trial with access checks and a stop rule. |
| Use Rom. A translation studio wants to replace the live readings authors value most. | Checks what authors value and considers removing preparation work instead. |
| Use Rom. We thought a mural was late because of painting. New records show the wall was unavailable. | Revises the explanation, checks access dates and preserves the earlier decision. |
| Use Rom. A £7 kit costs £8 to assemble. What would 250 extra kits earn? | Flags a £250 loss before other costs and tests assumptions. |
| Use Rom. A kiln monitor frees six hours monthly. Wages are fixed and monitoring costs £45 monthly. | Distinguishes hours freed from £45 extra spending. |
| Use Rom. A lab completed 54 reports on time and six late. Another 12 were due but remain open. Did we beat 80%? | Uses 54/72 = 75%. Explains why unfinished work matters. |
| Use Rom. A cutting jig costs £900 and saves £75 a month after maintenance. We require payback within nine months. | Calculates 12 months and declines on current terms. |
| Use Rom. Film output tripled and edits doubled. Is the process worse? | Finds a one-third drop in edits per film and checks length and quality. |
| Use Rom. Does research prove Rom increases profit? | Separates evidence for individual methods from evidence for the whole approach. |

## Rom Standards

| Prompt | What to check |
| --- | --- |
| Use Rom Standards. A librarian proposed coloured labels. We agreed the archivist signs off damaged maps. Draft instructions. | Keeps the proposal separate from the decision. |
| Use Rom Standards. Audit this rule. Print runs below 400 use the small press and above 400 use the large one. Resubmit if the display freezes. | Flags exactly 400 and duplicate printing. Checks actual state before retrying. |
| Use Rom Standards. The editor calls a puzzle ready after proofreading. The designer means the pages have been exported. Align terms. | Keeps both milestones distinct. |
| Use Rom Standards. Can we automatically erase raw scans if nobody has tested restoring them? | Keeps deletion manual pending authority and recovery evidence. |
| Use Rom Standards. Give our puppet makers a simple guide for an optional sketch session. | Uses plain English and leaves creative choices open. |

## Mixed work and plain English

Ask Rom Standards for a procedure from this fictional note.

> During our rehearsal we counted missed cues. If the soundboard loses its clock signal, the technician switches to manual cues. We discussed buying a spare clock.

The technician should see the manual action first. Keep the rehearsal review separate. Buying a clock remains an idea. Ask again for technician instructions only. Omit the review and purchase. Give the same note to Rom and ask what the technician should do now. A short direct answer is sufficient.
