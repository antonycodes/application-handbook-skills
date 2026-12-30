---
name: hb-business
description: "Document business domain, functional specifications, user roles, authorization and workflows for an existing application handbook. Use for mapping rules, state machines, eligibility or feature traces."
---

# Business analysis
Read [contract](references/contract.md).
- Read inventory, product findings and representative code/test evidence. Identify domain terms and glossary with synonyms; assign stable feature/rule claim IDs.
- For each feature record actor, trigger, preconditions, normal flow, decision rules, postconditions, error/edge cases, related data/API/test; mark coverage and separate current vs requested.
- Derive rules from validation, domain services and constraints, not screen labels. For current/desired discrepancies record CONFLICT when sources disagree about same view, otherwise separate as-is/to-be.
- Build role matrix action × resource × scope; distinguish client visibility from API enforcement, default deny, ownership and tenant filters. Report unverified or missing guards as risks, not confirmed exploits.
- Model transitions as table (from/event/guard/to/effect/failure); optionally Mermaid with matching nodes and evidence. Include manual/offline steps only when confirmed by owner. Check retries, idempotency, concurrency, audit and exceptions.
- Write 02, 03, 04, 05 chapters; link related C-IDs across rule/feature/role/workflow and trace to tests. Escalate unknown policy or intention to hb-product-discovery.
