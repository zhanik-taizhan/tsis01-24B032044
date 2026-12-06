# T7 — Agentic review and human verification
ChatGPT (GPT-6.2) assisted with a requirements/security/accessibility/maintainability review of the initial prototype. The following decisions reflect actual code and local browser checks, but student acceptance and the six separate AI exchanges still require confirmation. They are not invented records of external conversations.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
|---|---|---|---|---|
| R-01 | Localize title and meta description on language change | accepted | Initial KK/RU/EN metadata tests failed | 23d5418, src/app.js, T-02–T-04 |
| R-02 | Add aria-invalid and clear stale form previews | accepted | Validation and stale preview checks failed | 23d5418, src/app.js, T-12/T-18 |
| R-03 | Persist only selected language with guarded storage access | accepted | Initial preference test failed; storage may be unavailable | 23d5418, src/app.js, T-16/T-17 |
| R-04 | Treat a failed keyboard test as a site defect | corrected | Initial harness did not isolate focus; corrected the test and made skip focus explicit rather than claiming a confirmed accessibility failure | 23d5418, scripts/check_site.py, T-15 |
| R-05 | Add a server-side contact form or login | rejected | Optional and increases personal-data, spam and authentication risks without satisfying an additional essential requirement | docs/03_design.md, src/app.js, T-10/T-14 |

R-05 is a design alternative considered during this AI-assisted draft, not a quote from a separate recorded review. Obtain an actual review response and record its decisions before submission. Verify each material finding yourself, retain exact prompt and complete response, and update this table if the decisions change. Do not claim a security audit of the hosting platform or accessibility certification. The local test suite is evidence of scoped checks, not proof that all vulnerabilities are absent.
