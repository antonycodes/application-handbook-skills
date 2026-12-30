---
name: hb-change
description: "Assess source and handbook drift, map Git changes to impacted claims, and update existing application handbook incrementally. Use after feature changes, releases, refactors or documentation drift."
---

# Incremental change management
Read [contract](references/contract.md).
- Read registry baseline, coverage, changelog, existing Git status; never reset user working tree. If baseline absent/not ancestor/missing, do broad survey and do not pretend incremental coverage.
- Run hb-handbook/scripts/handbook.py impact --repo <repo> --handbook <path> [--base <sha>] to get changed paths, mapped evidence/claims/docs and uncovered paths; also inspect diff for renamed/deleted files, unstaged/untracked changes. A missing match is a coverage gap, not no impact.
- Follow related IDs in both directions; assess changed auth, migrations, UI, API, jobs, config, flags, dependencies and tests; identify new claims and review unrelated docs only when dependency warrants.
- For each impacted claim compare old evidence at previous revision with current source; update content, revision and excerpt only after review; mark outdated/conflict/unknown when unresolved. Preserve IDs for same assertion, create new ID for materially distinct assertion; retain old retired claims with status OUTDATED and visible note. Do not blindly replace baseline.
- Update owning Markdown, cross-references, coverage and 17-changelog; if requirements changed ask owner through hb-product-discovery. Record impacted vs reviewed vs pending. Re-run validator and request hb-audit; do not report complete if incomplete. Advance baseline only if relevant change set reviewed; working-tree changes must stay explicit and be revisited, do not auto-commit/push.
- Return changed chapters, source revisions, open questions and remaining drift risks.
