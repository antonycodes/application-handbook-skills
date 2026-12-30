---
name: hb-data-api
description: "Document database schema, data lifecycle, API contracts, webhooks and external integrations from an application codebase. Use for handbook ERD, data dictionary and endpoint inventory."
---

# Data and API analysis
Read [contract](references/contract.md).
- Inspect schema and ordered migrations, ORM mapping, queries, serializers, routes, OpenAPI and tests. Distinguish current model vs migration order, DB constraints vs app validations; do not query live data without permission.
- For entities record table/model, field/type/nullability/default, keys/constraints/indexes, relationships, ownership, deletion/retention and PII classification. Record discrepancies between declarations and migration, unknown runtime schema. Generate ERD only with supported cardinalities.
- For endpoint inventory record method/path/version, auth/role/tenant, request field constraints, response/status/error, pagination/filter, side effects, idempotency, rate limits; cite handler and guard, not only generated spec.
- For jobs/webhooks record producer/consumer, validation/signature, delivery model, retry/backoff, timeout, failure, duplicates, reconciliation and ownership. Never dump tokens, production sample payloads or PII; use placeholders.
- Compare docs/spec with implementation and tests; log incompatible behavior as CONFLICT, unknown contract parts as UNKNOWN. Write 07 and 08; relate endpoints/entities to features/rules/access/test claims.
