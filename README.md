# Six-Pager Toolkit

> A Claude Code plugin for writing **Amazon-style Six-Pager** narrative memos — the prose-based business proposal format Jeff Bezos established at Amazon in 2004 to replace PowerPoint.

The Six-Pager is six prose sections of six pages or fewer (plus an unlimited data appendix), read silently for the first 20–30 minutes of a meeting so every reader starts on the same informed footing. The format works because **the writing process is the thinking**: vague phrasing and unstated assumptions become visible on the page in a way bullet points hide.

This toolkit packages that expertise into one foundational **expert** skill plus seven **workflow** skills — each one matched to a specific moment in the writing process, from first idea to reviewer feedback. The skills auto-trigger in Claude Code, and every one is also a self-contained prompt you can paste into any AI assistant.

## What's inside

| Skill | Use it when… |
|---|---|
| [`six-pager-expert`](skills/six-pager-expert/SKILL.md) | You need the format itself — the six-section structure, the Bezos writing standard, or the review-meeting context. Also the shared grounding for every skill below. |
| [`six-pager-kickoff`](skills/six-pager-kickoff/SKILL.md) | You have a vague idea and haven't scoped the memo. Clarifies the proposal, the decision being requested, and the audience — and surfaces gaps before you draft. |
| [`six-pager-goals`](skills/six-pager-goals/SKILL.md) | Your goals are vague, unmeasurable, or disconnected from a metric leadership tracks. Pressure-tests each into a specific, time-bound target. |
| [`six-pager-tenets`](skills/six-pager-tenets/SKILL.md) | You're writing the Tenets section and can't tell a real decision rule from a values platitude. Generates "when X and Y conflict, we choose Z because…" rules. |
| [`six-pager-drafter`](skills/six-pager-drafter/SKILL.md) | You're ready to draft one section from raw notes and want strong prose to react to — at the right word count, with the gaps in your inputs flagged. |
| [`six-pager-self-review`](skills/six-pager-self-review/SKILL.md) | Your draft is complete and you want an honest section-by-section critique against the Bezos standard before sharing it. |
| [`six-pager-premortem`](skills/six-pager-premortem/SKILL.md) | Your draft is near-final and you want to red-team it — imagining it failed 12 months from now — before the review meeting. |
| [`six-pager-reviewer-coaching`](skills/six-pager-reviewer-coaching/SKILL.md) | You're reviewing **someone else's** memo and need to produce structured, actionable feedback in the spirit of the Amazon study hall. |

The `six-pager-expert` skill also bundles the full source material it distills under [`skills/six-pager-expert/references/`](skills/six-pager-expert/references/): the story and theory, the writing guide, a working template, and the cognitive-science research behind the format.

## Two ways to use it

### As a Claude Code plugin

This repository doubles as a plugin marketplace. From inside Claude Code:

```
/plugin marketplace add JosephJohnKarl/six-page-skills
/plugin install six-pager@six-pager
```

(Replace `JosephJohnKarl/six-page-skills` with your GitHub `owner/repo` once pushed. To try it from a local clone, point the first command at the repo path instead, e.g. `/plugin marketplace add ./six-page-skills`.)

Once installed, the skills load automatically when your conversation matches their triggers — ask to "scope a six-pager for X" and `six-pager-kickoff` engages; paste a finished draft and ask for a critique and `six-pager-self-review` engages. You can also invoke any skill explicitly by name.

### As standalone prompts

Every skill body is fully self-contained — no setup required. Open any [`SKILL.md`](skills/), copy everything below the YAML frontmatter, and paste it into:

- **Claude** — the Custom Instructions / Project Instructions field, or the start of a conversation.
- **GitHub Copilot** — a `.github/copilot-instructions.md` file or an inline chat prompt.
- **ChatGPT or any other assistant** — a system/custom-instruction field or the first message.

Then paste your own initiative, goals, or draft after it.

## The Six-Pager format at a glance

| # | Section | Target | What it must do |
|---|---|---|---|
| 1 | Introduction | 250–350 words | State what is proposed, why now, and the **specific decision requested**, with the stakes of not acting. |
| 2 | Goals | 200–300 words | Three to five **measurable, time-bound** targets, each tied to a metric leadership tracks. |
| 3 | Tenets | 150–250 words | Three or four **decision rules** that resolve trade-offs without escalation. |
| 4 | State of the Business | 400–600 words | The honest current picture — including what is **not working** and what is unknown. Senior reviewers probe here hardest. |
| 5 | Lessons Learned | 250–350 words | What worked and what didn't, **and why**, each linked to a priority that follows. |
| 6 | Strategic Priorities | 400–600 words | Three to five investment-grade priorities, each with investment, expected impact (metric + timeline), and a named risk with a specific mitigation. |

An unlimited **Appendix** holds supporting data, charts, and models. The core rule throughout: complete sentences and explicit logical connectives (*because, therefore, however, this means*) — no bullet points, no vague language, no padding to hit a word count.

## Repository structure

```
six-page-skills/
├── .claude-plugin/
│   ├── plugin.json              # plugin manifest
│   └── marketplace.json         # lets the repo be added as a marketplace
├── skills/
│   ├── six-pager-expert/
│   │   ├── SKILL.md             # foundational format + writing standard
│   │   └── references/          # the four source docs + combined guide
│   ├── six-pager-kickoff/SKILL.md
│   ├── six-pager-goals/SKILL.md
│   ├── six-pager-tenets/SKILL.md
│   ├── six-pager-drafter/SKILL.md
│   ├── six-pager-self-review/SKILL.md
│   ├── six-pager-premortem/SKILL.md
│   └── six-pager-reviewer-coaching/SKILL.md
├── docs/
│   └── build-spec.md            # the original spec that generated this kit
├── README.md
└── LICENSE
```

## Provenance

The skills distill a set of reference documents on the Amazon Six-Pager method, preserved under [`skills/six-pager-expert/references/`](skills/six-pager-expert/references/). The original build specification that generated the kit is kept at [`docs/build-spec.md`](docs/build-spec.md). The content is an educational distillation of the publicly documented Six-Pager practice; "Amazon" and "Bezos" are referenced only to describe the method's origin.

## License

Released under the [MIT License](LICENSE).
