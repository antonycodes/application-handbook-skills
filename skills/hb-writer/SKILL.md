---
name: hb-writer
description: "Assemble evidence-led application handbook chapters and index in Markdown from specialist findings. Use for organizing, writing and refining handbook content; skip inventing requirements."
---

# Handbook writer
Read [contract](references/contract.md).
- Read registry, coverage, chapter notes and existing docs. Follow existing format unless user requests migration; if new use templates initialized by hb-handbook.
- Compose chapter purpose/scope, current behavior and explicit proposed changes, tables, open questions and references. Use user language (Vietnamese default), preserve identifiers. Append marker [C-####] on material claim and align view/status with ledger. Use Markdown relative links for chapter navigation. Keep one canonical owner per claim; references may appear elsewhere.
- Replace template prompts with real content or explicit unknown, do not leave bracket placeholders interpreted as facts. Ensure dependency and related claim links resolve. Include glossary, feature catalogue, role matrix, state transitions, diagram where warranted; never add invented labels/metrics/rationale.
- Update 00-index with links, scope, review date, baseline, coverage and status terminology. Update 17-changelog with relevant revision and impact. Keep pending and exclusions visible, not buried. Preserve manually authored sections and existing IDs.
- Review each document for contradictions, without automatically upgrading confidence. Give hb-audit complete path and ledger to verify. Do not call handbook approved unless actual reviews exist.
