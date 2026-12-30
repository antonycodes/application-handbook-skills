---
name: hb-architecture
description: "Document application architecture, system boundaries, dependencies and architecture decisions with code evidence. Use for handbook context maps, components, runtime architecture or ADR reconstruction."
---

# System architecture
Read [contract](references/contract.md).
- Inspect manifests, entrypoints, service composition, infra declarations, dependency setup and integrations. Inventory components with owners if known, responsibility, interface, data access, execution context, trust zone and dependencies.
- Trace representative synchronous/asynchronous flows; record actual topology vs declared deployment. Do not infer replica count, cloud runtime or availability from local compose or sample IaC.
- Produce context/container/component diagrams only for supported edges; add legend for inferred/unknown, and accompanying table of evidence claims, not unsupported topology.
- Document architecture decisions (15-decisions): distinguish existing ADR, observed design, candidate interpretation, and proposed decision. Never retroactively invent rationale, approvals or trade-off.
- Write 06-system-architecture and 15-decisions, identify dependencies/security gaps for other specialists. Link to data/API/deployment claims and state scope limitations.
