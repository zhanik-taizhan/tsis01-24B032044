# T6 — Testing, security and quality
## Test approach and traceability
`requirements.csv` defines eight acceptance criteria. `tests.csv` records 19 executed local browser checks; all AC IDs appear. Browser evidence is under `evidence/local/` and first-version evidence under `evidence/baseline/`. The browser ran the actual HTML, CSS and JavaScript inserted into a local Chromium document because the environment blocked navigation to localhost and file URLs. This does not prove that the hosted assets load, that a real-origin reload persists preference, or that the external GitHub link works. Storage write/read and failure are verified using a documented test double. The final run was 19/19; the initial run was 12/19 (including one test-harness focus issue, corrected before final run). No result represents human or hosted testing.

## Defects and corrections
| ID | Observed issue | Correction | Evidence |
|---|---|---|---|
| D-01 | Page title and description not localized | Render updates both metadata fields | T-02–T-04 |
| D-02 | Error inputs lacked aria-invalid | Mark invalid controls and focus them | T-12 |
| D-03 | Language not retained | Optional guarded localStorage read/write | T-16/T-17 |
| D-04 | Previous draft remained visible after editing | Invalidate preview and status on input/change | T-18 |
| D-05 | Initial keyboard test setup did not isolate focus | Start from a fresh document; explicit main focus on skip | T-15 |

## Security and dependability
No login, database, API keys, third-party runtime dependencies, remote resources or real submissions. Message text is bounded and inserted through textContent. Topics are allow-listed. Markup input remains text and generates no network request (T-14). Language state handles unavailable storage (T-17). Only local preference is stored. No credentials or private information should be committed; source history is a backup, not a substitute for reviewing it. HTTPS and external link reachability require hosted verification.

## Required remaining manual tests (not yet executed)
1. Student: major, high school and personal achievement supplied and publication consent given; review the final claims and translations in KK/RU/EN.
2. Independent person: on desktop and mobile, try switching all languages, navigating, opening the GitHub profile, empty and valid form, clearing and keyboard navigation. Record actual date, device/browser, steps, results and feedback; avoid personal data.
3. Hosted: run the browser checks against the actual InfinityFree HTTPS URL, verify every local asset, external link and three languages on both screen sizes. Test another browser/device manually. Record real defects, fixes and retests. Do not mark as passed before performing them.
