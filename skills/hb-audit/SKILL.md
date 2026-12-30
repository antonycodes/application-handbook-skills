---
name: hb-audit
description: "Audit application handbook facts, evidence references, completeness, consistency and traceability. Use for documentation quality gates or verifying an updated handbook; skip automatic rewrites unless requested."
---

# Handbook quality audit
Read [contract](references/contract.md).
- Establish scope, baseline, dirty state and accessible source. Run hb-handbook/scripts/handbook.py validate --repo <repo> --handbook <path> if available, inspect warnings/errors; validator is structural, not semantic.
- For high-impact claims (security, role, payments, deletion, data retention, deployment, KPI) independently re-open referenced sources at specified revision or runtime record; check actual behavior, scope, guard/constraint and wording. Sample other claims by module, report examined/total count and exceptions; do not claim all verified if only sampled.
- Verify source existence, line/symbol, revision, applicability, valid status, absence of secrets/PII, as-is/to-be distinction, contradiction/duplicate IDs, missing modules/roles, links, coverage and unsupported metrics/compliance.
- Check evidence supports statement rather than merely mentioning entity; source DOC alone may not establish VERIFIED. Check code-to-test distinction and user guide consistency. Treat disagreements as conflict, not silent overwrite.
- Grade findings BLOCKER (false/unsafe claim or broken evidence), MAJOR (missing critical coverage/trace/gap), MINOR (clarity). Produce findings with claim/doc/source, why, proposed fix, owner, disposition. If audit-only do not modify files; for authorized repair, preserve user edits and revalidate.
- Gate: structural errors or unresolved blockers prevent approved status. Unknowns with clear notes can remain draft. Report structural test outcome separately from manual factual review and stakeholder approval.
