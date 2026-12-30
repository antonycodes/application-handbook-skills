# Validation report — 30/12/2026

## Automated checks (executed)
- Upstream inventory: 13 tracked files at commit 6665fba8bafb8198c2d0416415bccd472c0a2b2e. Vendored content compared byte-for-byte against checkout; all 13 match. Embedded reference/example/license copies also match.
- Skill structural quick_validate: 11/11 accepted (name, description, frontmatter). This is not execution in Claude Code/Codex.
- Python unittest: 13/13 passed; covers blank draft, existing directory refusal, path traversal, valid ledger, missing evidence/future status, line bounds, duplicate/orphan markers, worktree impact, Git rename, missing baseline, installer dry-run/install/conflict, missing source revision, conflict evidence count.
- Fixture validator: 0 errors, expected 3 warnings (no reviewed baseline, 2 working-tree evidence). 4 claims: 2 VERIFIED static code, 2 UNKNOWN; 18 chapters: 4 PARTIAL, 14 PENDING.
- Scripts run with local Python/Git; no external credentials, runtime environments or production access.
- See tests/SCENARIOS.md for 18 manual behavioral cases covering gaps, source conflict, access restrictions, security, drift, resuming and non-triggering prompts.

## Not verified
- End-to-end Claude Code and Codex CLI invocation, model behavior on large real projects, enterprise policies, or production runtime.
- Semantic correctness of arbitrary claims: validator checks IDs, required status evidence, source existence, literal line bounds, coverage and markers, not the truth of claims. Manual independent audit and stakeholder confirmation remain necessary.
- Installer is conservative: refuses collisions, does not delete existing skills and does not guarantee atomicity across multiple destinations on OS failures.

## Independent discovery forward check (executed, one agent simulation)
Prompt: existing order management app; want AI to speed approval; supplied description of manager/pending guard; KPI, data, process not known. Another agent was given only the discovery adapter and this task. Observed output: flagged Solution Bias, separated AS-IS/TO-BE, did not claim source was inspected, showed 5 layers, asked exactly 5 contextual questions, did not propose AI design, and mapped findings to handbook chapters. Pass for this single first-turn scenario against S02; no claim of full multi-turn or CLI testing.

JSON Schema draft 2020-12 checked with jsonschema; blank and fixture registry passed.
