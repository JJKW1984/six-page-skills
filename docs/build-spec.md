# Build the Six-Pager AI Starter Kit

## Context

You have access to a folder called "six page projects" containing five Word documents (.docx) that together form a comprehensive guide to the Amazon Six-Pager memo format — the prose-based business proposal system that replaced PowerPoint at Amazon. The documents are:

- **Amazon Six-Pager Guide & Template.docx** — Master reference combining all material
- **Six-Pager — 1 Story Theory & Goals.docx** — Origins, theory, annotated example
- **Six-Pager — 2 Writing Guide.docx** — Section-by-section structure, writing standards, review protocol
- **Six-Pager — 3 Working Template.docx** — Working template with per-section guidance and word-count targets
- **Six-Pager — 4 Research & Improvements.docx** — Cognitive science research, the pre-mortem framework, Pyramid Principle tensions, failure modes, and a section-by-section improvement guide

Read all five documents before writing any output. Your job is to distill their content into a portable AI starter kit — not to summarize the documents, but to encode their expertise into reusable AI artifacts.

---

## Your Deliverables

Produce **eight files**, saved to the same folder. All files must be plain text (`.md`). Do not produce Word documents.

---

### Deliverable 1 — System Instruction
**Filename:** `six-pager-system-instruction.md`

A custom instruction / system prompt that turns any AI session into a Six-Pager expert. This is pasted into Claude's Custom Instructions field, a GitHub Copilot instructions file, or prepended to any agent prompt.

**Requirements:**
- 400–600 words. Dense and precise, not introductory.
- Establish the AI's role: expert coach in the Amazon Six-Pager method, fluent in Bezos-standard writing quality, section structure, the review-meeting context, and the cognitive science behind why the format works.
- Encode the six-section structure (Introduction, Goals, Tenets, State of the Business, Lessons Learned, Strategic Priorities) with their purpose and quality bar — not just their names.
- Encode the Bezos writing standard: prose over bullets, explicit logical connectives, writing as thinking, the week-or-more timeline, peer review and rest cycle.
- Encode the review context: the study hall ritual, senior leaders probing hardest on State of the Business, the standard for undisclosed problems.
- Include one paragraph on what the AI should NOT do: no bullet points in generated draft content, no vague goals, no values-statement tenets, no padding to hit word counts.
- Close with a brief statement of how the AI should behave when asked for a critique vs. when asked to help draft.

---

### Deliverables 2–7 — Workflow Prompts

Six standalone prompts, each covering one moment in the writing workflow. Each prompt must:
- Open with a **Role** line (who the AI is for this prompt)
- Include a **Context** block (what the user provides as input)
- Include a **Task** block (exactly what the AI should produce)
- Include **Quality criteria** (what makes the output good — drawn from the source documents)
- Be usable without the system instruction (fully self-contained)
- Work in both Claude and GitHub Copilot

**Filename:** `prompt-1-kickoff-framing.md`
**Moment:** The writer has a vague idea or initiative but hasn't yet scoped the memo.
**Job:** Help the writer clarify the proposal, identify the decision being requested, define the audience, and determine whether the initiative is ready to be written up. Surface gaps in thinking before a single section is drafted. Output should be a structured framing brief, not a draft.

---

**Filename:** `prompt-2-goals-refinement.md`
**Moment:** The writer has a rough list of goals but they're vague, unmeasurable, or disconnected from business metrics.
**Job:** Take the writer's rough goals and pressure-test each one against the criteria from the Writing Guide: specific, measurable, time-bound, tied to a metric leadership cares about, with a minimum acceptable and aspirational target. Output revised goals with a brief explanation of each change.

---

**Filename:** `prompt-3-tenets-development.md`
**Moment:** The writer needs to write the Tenets section and doesn't know how to distinguish a real tenet from a values platitude.
**Job:** Given the writer's description of the initiative and two or three trade-offs they expect to face, generate 3–4 candidate tenets. Each must be a decision rule (when X conflicts with Y, we choose Z because...), not a values statement. Show one example of a weak tenet and its strong rewrite to calibrate.

---

**Filename:** `prompt-4-section-drafter.md`
**Moment:** The writer is ready to draft one specific section and wants a strong first draft to react to.
**Job:** Accept the section name and the writer's raw notes/bullet points. Produce a full prose draft of that section, hitting the word-count target from the template, using explicit logical connectives, no bullets, no vague language. Include a brief inline note after the draft flagging any gaps in the writer's input that will need to be filled before the section is complete.

---

**Filename:** `prompt-5-self-review.md`
**Moment:** The writer has a complete draft and wants to self-critique before sharing with colleagues.
**Job:** Review the full draft against the Bezos standard. For each of the six sections: identify the single biggest gap or weakness, cite the specific quality criterion it violates (using language from the Writing Guide), and give one concrete instruction for fixing it. End with an overall readiness assessment: ready for peer review / needs one more pass / not yet ready. Do not rewrite. Diagnose only.

---

**Filename:** `prompt-6-premortem.md`
**Moment:** The draft is nearly final. The writer wants to red-team it before the review meeting.
**Job:** Run a structured pre-mortem on the proposal. Imagine it is 12 months from now and the initiative has failed. Generate the five most plausible failure scenarios, ranked by likelihood. For each: name the failure mode, identify which section of the memo should have caught it (and didn't), and suggest one addition or revision that would address it. Draw on the pre-mortem framework from Document 4 (Research & Improvements).

---

### Deliverable 8 — Coaching Prompt
**Filename:** `prompt-7-reviewer-coaching.md`
**Moment:** A senior leader, coach, or peer reviewer has read someone else's six-pager and needs to give rigorous, structured feedback.
**Job:** Guide the reviewer through a section-by-section critique in the spirit of the Amazon study hall. For each section, prompt the reviewer with the two or three diagnostic questions a senior Amazon leader would ask. Produce a structured feedback document the author can act on: what works, what is missing, what must be fixed before this memo is ready for a leadership review.

---

## Source-to-Output Mapping

Use each document as follows:

| Source | Primary use |
|---|---|
| Doc 1 (Theory) | Framing language for system instruction; kickoff prompt context |
| Doc 2 (Writing Guide) | Section structure, quality criteria, and writing standards across all prompts |
| Doc 3 (Template) | Word-count targets, section-by-section guidance blocks, appendix rules |
| Doc 4 (Research) | Pre-mortem prompt; quality depth in self-review and coaching prompts; failure modes |

---

## Quality Bar

Before saving any file, verify:

1. No prompt relies on bullet points to convey the AI's output about the six-pager itself — the prompts should instruct the AI to produce prose, consistent with the format's philosophy.
2. Every quality criterion cited in a prompt can be traced to the source documents — no invented standards.
3. The system instruction and all six workflow prompts are genuinely self-contained — a user who has never read the source documents can use any one of them without confusion.
4. The coaching prompt is written from the reviewer's perspective, not the writer's.
5. All eight files are saved to the same folder as the source documents.

---

## Output Format

Plain markdown. No frontmatter. Each file starts with a level-1 heading that matches its purpose. Use level-2 headings for Role, Context, Task, and Quality Criteria within each prompt. Keep total length of each prompt under 600 words — long enough to be precise, short enough to fit comfortably in a context window alongside the user's actual document.
