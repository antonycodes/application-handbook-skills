---
name: hb-handbook
description: "Build, resume, audit, or refresh an application handbook from an existing repository and stakeholder knowledge. Use for cẩm nang ứng dụng, application SSOT or comprehensive system documentation; skip isolated coding tasks."
---

# Application Handbook Orchestrator

Read [contract](references/contract.md) first. Consult [registry schema](references/registry.schema.json) for machine-readable fields; structural validation also checks cross-file relationships. Read [routing](references/routing.md) for phase ownership and dependency order. Use the actual path of this SKILL.md to locate scripts/assets, never assume an installation location.

1. Establish scope: repo root, branch/commit, intended readers, language, handbook path and accessible systems. Read project instructions before accessing files. Default to repository code/read-only, Vietnamese and docs/application-handbook. Do not wait for answers if safe defaults work; ask only blocking scope questions. In monorepo, inventory services and record excluded modules.
2. Select mode: BUILD for new handbook, RESUME for partial, UPDATE for changed code, AUDIT for review-only, DISCOVER for business gaps. Never overwrite existing user-authored docs. If unknown existing layout, map it before migrating. For AUDIT do not write unless requested.
3. Run `python3 <skill-dir>/scripts/handbook.py init --repo <repo> --handbook <path>` (relative to repo) only for a new handbook; it refuses existing non-empty roots. Templates are in assets/templates. For existing registry, read coverage and baseline, validate first, preserve outstanding questions and stable IDs. Record scoped exclusions and dirty tree condition.
4. Survey with hb-codebase. Inventory available evidence before interviewing; no source modification, no secrets, no assumptions about deployed behavior. Create/update claims/coverage, leave gaps explicit.
5. Invoke specialist skills by reading installed sibling <name>/SKILL.md and its referenced resources, not by assuming slash commands are executable or subagents exist. If unavailable, use routing and contract as a manual fallback and report omission. Coordinate serially when no delegation; never launch subagents without permission. If delegated, give file ownership and merge staged claims centrally (avoid ID collision).
6. Run hb-product-discovery only on remaining gaps / proposed changes. Keep AS_IS and TO_BE separate. Continue documentation on verified portions even if discovery is waiting for answers. Persist open items; do not call a partial draft complete.
7. Use hb-writer to assemble chapters, index, crosslinks and coverage. Ensure every material assertion has matching ledger marker in its owning file, and each chapter is readable independently. Keep raw inventory separate from deliverable.
8. Use hb-audit to challenge sources and consistency, execute validator, fix issues or report blockers. Validate again after changes. For UPDATE use hb-change after impact mapping to review old and new content, preserve unimpacted documents.
9. Record version, scope, baseline and review outcome. Do not advance baseline during partial UPDATE until all impacted claims/documents have been reviewed, including explicit pending items. For dirty/untracked source, never claim baseline captures it; re-review at next update.
10. Return path, coverage numbers with denominator, verified vs uncertain counts, gaps/risks, tests actually run and proposed review owners. Never equate a clean structural validator with factual accuracy or completeness.

Commands use absolute skill script path and repo-relative handbook path. See [contract](references/contract.md).
