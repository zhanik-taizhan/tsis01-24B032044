# T7 — Agentic review and human verification
ChatGPT (GPT-6.2) assisted with a requirements/security/accessibility/maintainability review of the initial prototype. The decisions below reflect actual changes, recorded tests and a subsequent two-exchange static review. The student confirmed these decisions before release; no new tests are attributed to the separate review.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
|---|---|---|---|---|
| R-01 | Localize title and meta description on language change | accepted | Initial KK/RU/EN metadata tests failed | 23d5418, src/app.js, T-02–T-04 |
| R-02 | Add aria-invalid and clear stale form previews | accepted | Validation and stale preview checks failed | 23d5418, src/app.js, T-12/T-18 |
| R-03 | Persist only selected language with guarded storage access | accepted | Initial preference test failed; storage may be unavailable | 23d5418, src/app.js, T-16/T-17 |
| R-04 | Treat a failed keyboard test as a site defect | corrected | Initial harness did not isolate focus; corrected the test and made skip focus explicit rather than claiming a confirmed accessibility failure | 23d5418, scripts/check_site.py, T-15 |
| R-05 | Replace the whole controller with the proposed refactoring | rejected | Maintainability benefit does not justify changing the verified release before a new regression run; keep as a future plan | ai/exchange-05.md, src/app.js, hosted run.json |
| R-06 | Preserve static architecture and local-only form | accepted | Existing architecture is sufficient and avoids new privacy risks | ai/exchange-06.md, src/app.js, T-10/T-14 |
| R-07 | Improve brand accessible name and associate topic validation feedback | deferred | Confirmed minor source-level findings; fix in a separately tested iteration | ai/exchange-06.md, src/index.html, ACC-09/ACC-10 |


## Separate review verification
The student supplied the full two-exchange PDF; the assistant compared the findings with the actual checked-out source. In src/index.html the brand link has aria-label="TZ" despite the visible full name, and the topic select describes only formHelp while the message describes formHelp and formStatus. These match ACC-09 and ACC-10. In src/app.js, status rendering and validation reset are repeated and the Clear handler duplicates draft reset; these match R-01–R-05 in the refactoring proposal. The 19 hosted checks apply to the unchanged source, not to a hypothetical replacement. Security headers, cross-browser support, screen-reader behavior, contrast and exhaustive input coverage are unverified. No critical or high defect was identified by the static review; this is not a guarantee of security. No new RF or CR tests were executed. The rejected replacement and deferred accessibility adjustments preserve the tested release; the student confirmed this decision.

The exact prompts and complete responses are in ai/exchange-05.md and ai/exchange-06.md; the original transcript is in ai/review-transcript.pdf. The earlier R-04 correction distinguishes test setup from a site defect.
