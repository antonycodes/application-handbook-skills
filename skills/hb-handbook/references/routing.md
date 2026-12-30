# Routing and handoffs
Default sequence: inventory → gap discovery → specialists → writer → audit → changelog. UPDATE begins with change impact; audit-only is read-only. Pass repo scope, registry path, baseline, coverage, findings and assigned chapters. Centrally serialize writes to registry; no parallel writes without explicit merge plan. 
| Skill | Owned chapters |
|---|---|
| hb-codebase | inventory, 03 seed, evidence |
| hb-product-discovery | 01, 16, 18 |
| hb-business | 02–05 |
| hb-architecture | 06,15 |
| hb-data-api | 07,08 |
| hb-ux-guide | 09,10 |
| hb-operations | 11–14 |
| hb-writer | 00,17 plus assembly |
| hb-audit | review report only |
| hb-change | impact all relevant chapters, 17 |

If a specialist is missing, perform its coverage using the chapter prompts and contract; mark actual limitations. Use stable IDs and source scope, never pretend missing skills ran.
