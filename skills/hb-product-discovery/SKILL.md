---
name: hb-product-discovery
description: "Elicit business purpose, stakeholder needs and gaps for an application handbook or proposed change using Ask Why. Use after existing docs/code review or when vague product goals need clarification; skip final spec writing."
---

# Product discovery adapter
Attribution: inspired by Ask Why — Phúc NT / BA Zone / Digital School (https://bazone.org); see references/upstream/LICENSE. Read [contract](references/contract.md).
- Start with known evidence, not a blank interview. Summarize known/unknown and identify conflicting scope. Classify intent (feature, complaint, ops pain, workaround, KPI, solution bias, objective, process, reporting, compliance). A named solution is a hypothesis, not a goal.
- Read references/upstream/detection-logic.md when ambiguous; requirement-layers.md for classification; question-library.json when domain matches. The original upstream schema/template and examples are audit references only; do not apply their inconsistent shapes as an output contract.
- Maintain 5-layer matrix: business, stakeholder, functional, NFR, transition (confirmed/partial/unknown/N/A with reason and evidence). Separate verified behavior from intended behavior and owner statements.
- Identify missing rationale, measurable KPI baseline/target/time, actors, volume, current process, rules, exceptions, constraints, risk, NFR, transition. Prioritize business impact and cause before solution selection. Ask at most 3–5 contextual questions total per turn including follow-ups, never repeat answered items. Ask fewer for high-impact unknowns; don't demand information present in source.
- After response paraphrase and ask confirmation if ambiguity matters; classify actual statement vs inference. Log stakeholder evidence with role/date/context only; do not claim a response confirms something it did not say.
- Scan abuse, RBAC, audit, duplicates, failure/timeout, recovery, retries, data inconsistency, privacy and compliance where relevant. Record unknown owner/deadline as unknown, no fabricated metrics.
- For future solutioning, stop only when business goal is measurable, cause and scope actionable, major risks surfaced and owner can review; otherwise report blocked discovery. For as-is handbook, deliver partial evidence-backed draft without blocking other chapters.
- Write 18-discovery with 13 findings buckets (problem, goal, stakeholders, pain, causes, FR, NFR, rules, constraints, risks, assumptions, dependencies, open questions) plus transition. Use [discovery template](references/discovery.md); record ledger claims per contract. Write proposed outcomes to 16-roadmap, never as current implementation.
- Do not regenerate spec or design before goals confirmed; hand off findings and pending questions to orchestrator.
