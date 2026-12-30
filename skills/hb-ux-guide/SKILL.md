---
name: hb-ux-guide
description: "Document application screens, navigation and practical role-based user guides for existing applications. Use for handbook UI inventory and user flows; skip visual redesign."
---

# UX and user guide
Read [contract](references/contract.md).
- Trace routes, page components, navigation guards, forms, labels, validation, loading/empty/error states, localization and accessibility evidence. Separate hidden client controls from server authorization.
- With authorized existing screenshots or read-only test environment, compare visible flow to code; otherwise mark screenshots/runtime verification unknown. Do not use production accounts or mutate data.
- Inventory screen name, path, allowed actor, entry point, actions, states, related feature and evidence. For each user task specify prerequisites, exact labels only if verified, ordered steps, expected outcome, error recovery; mark untested steps and avoid fake screenshots.
- Describe existing experience, not recommendations as fact. Keep redesign ideas separate TO_BE. Write 09-ui-ux and 10-user-guide, link workflow/role/feature claims; disclose inaccessible paths and unknown locales.
