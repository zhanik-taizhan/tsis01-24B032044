# T6 — Testing, security and quality
## Test approach and traceability
`requirements.csv` defines eight acceptance criteria. `tests.csv` now records the 19 executed hosted browser checks; all AC IDs appear. Browser evidence is under `evidence/local/` and first-version evidence under `evidence/baseline/`. The browser ran the actual HTML, CSS and JavaScript inserted into a local Chromium document because the environment blocked navigation to localhost and file URLs. This does not prove that the hosted assets load, that a real-origin reload persists preference, or that the external GitHub link works. Storage write/read and failure are verified using a documented test double. The final run was 19/19; the initial run was 12/19 (including one test-harness focus issue, corrected before final run). These initial results were local only; a later hosted run is recorded below.

## Defects and corrections
| ID | Observed issue | Correction | Evidence |
|---|---|---|---|
| D-01 | Page title and description not localized | Render updates both metadata fields | T-02–T-04 |
| D-02 | Error inputs lacked aria-invalid | Mark invalid controls and focus them | T-12 |
| D-03 | Language not retained | Optional guarded localStorage read/write | T-16/T-17 |
| D-04 | Previous draft remained visible after editing | Invalidate preview and status on input/change | T-18 |
| D-05 | Initial keyboard test setup did not isolate focus | Start from a fresh document; explicit main focus on skip | T-15 |

## Security and dependability
No login, database, API keys, third-party runtime dependencies, remote resources or real submissions. Message text is bounded and inserted through textContent. Topics are allow-listed. Markup input remains text and generates no network request (T-14). Language state handles unavailable storage (T-17). Only local preference is stored. No credentials or private information should be committed; source history is a backup, not a substitute for reviewing it. HTTPS navigation was verified by the hosted Chromium run; the external GitHub contact link was inspected for HTTPS format but its reachability was subsequently checked by the student.


## Hosted checks — 2026-12-06
The student executed `py scripts/check_site.py https://taizhan-zhantemir.gt.tc/` on Windows. Chromium 159.0.8154.6 returned 19/19 PASS against source commit be50333a2ddc76607dd5eba421cdc527f5cf8ead. See `docs/evidence/hosted/run.json` and hosted screenshots. The test results cover the eight acceptance criteria, language persistence on a real origin, validation, safe rendering, keyboard navigation and a 375 px viewport. T-10 checks link format and privacy, not external reachability. T-05 checks the presence of education fields, not factual truth. Earlier temporary download timeouts resolved sufficiently for the test run to complete.

## Manual user testing
The student confirmed that the site works and the supplied profile details are correct. The independent peer reported checking all three languages, navigation, the contact form and phone layout, with no technical errors or comments. See `docs/evidence/independent-test.md` for scope and limitations. Exact device/browser and individual form inputs were not reported. Private correspondence is retained offline, not published. No new defect was reported by the peer. The student subsequently confirmed the GitHub profile link and anonymous repository access.

## Student release verification
The student confirmed anonymous repository and shared AI conversation access, live HTTPS site and contact-link access, profile and translation review, AI decisions, reflection and review of repository contents/history. These are student confirmations, not additional automated test executions.
