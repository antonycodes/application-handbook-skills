---
name: hb-codebase
description: "Survey an existing application repository for handbook evidence, modules and implemented behavior. Use for reverse engineering, as-is inventory or technical discovery; skip feature coding."
---

# Codebase discovery
Read [contract](references/contract.md).
- Resolve repo scope and Git revision; use git status and git ls-files, inspect manifests/entrypoints/routes, feature flags, config schemas, ORM/migrations, tests, docs/ADR, deployment files. Do not read .env secrets, private keys, database dumps, vendor dependencies or generated build folders. If needed use redacted examples and variable names.
- Build an inventory by service: language/framework evidence, runtime boundaries, business feature candidates, route handlers, auth boundaries, persistent stores, background workers and integrations. Cite file + symbol/line + revision per fact.
- Follow at least one end-to-end trace per material feature: UI/client or API entry → guards → service/domain rules → storage/side effect → error/response → tests. Distinguish implementation, tested paths, runtime and dead code. Report sampling and uncovered scope.
- Create CODE/SCHEMA/CONFIG/TEST evidence and scoped claims; put feature behavior in 03-functional-specs, architecture evidence for hb-architecture, unknowns in 18-discovery. Map path to claims and stable IDs. Do not guess feature intent or prod deployment.
- For partial access, list inaccessible modules, uninspected tests and specific missing evidence. Hand off module inventory, trace candidates and question backlog to orchestrator.
