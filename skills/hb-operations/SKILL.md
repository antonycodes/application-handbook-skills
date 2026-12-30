---
name: hb-operations
description: "Document deployment, security controls, configuration, runbooks and testing coverage for an application handbook. Use for existing operational practices and onboarding; not for executing production changes."
---

# Security, operations and testing
Read [contract](references/contract.md).
- Inspect deployment manifests, CI workflows, Dockerfiles, config examples, logging/monitoring config, migrations, backup/restore docs and test suites. Never expose secret values, real PII or sensitive endpoints beyond authorized scope.
- Map auth, authorization, session lifecycle, tenant isolation, audit, PII, input validation and dependency trust. Separate actual controls from intended policy. No claim of certification/compliance without appropriate confirmation. Report risks responsibly, do not scan targets.
- Document environment prerequisites, build/release steps, migrations, rollback, health check, config key purpose/owner (not values). Label commands as existing docs or untested suggestions; destructive/production steps require explicit approval and are not executed.
- Draft runbooks: signal, severity criteria if known, safe read-only checks, decision points, escalation role, recovery prerequisite, verification, rollback and postmortem. RTO/RPO/SLA unknown unless evidenced; never infer backup recovery from config alone.
- Map test files/cases to features/rules; distinguish planned tests, existing test assertions and actual run evidence. Only execute safe local tests when authorized; record command, environment, commit, outcome and failures. No fabricated pass.
- Write 11,12,13,14; hand off uncertain controls/operational gaps and crosslink feature, data and architecture claims.
