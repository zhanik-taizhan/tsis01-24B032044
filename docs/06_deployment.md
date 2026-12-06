# T8 — Deployment and launch
## Actual launch — 2026-12-06
- Hosting: InfinityFree free subdomain, uploaded through File Manager into htdocs.
- Public HTTPS website: https://taizhan-zhantemir.gt.tc/
- Source repository: https://github.com/zhanik-taizhan/tsis01-24B032044
- Tested source commit: be50333a2ddc76607dd5eba421cdc527f5cf8ead
- Four website files: index.html, style.css, content.js, app.js.
- Evidence: student-provided browser screenshot (`evidence/hosted/published-site.png`), actual hosted run (`evidence/hosted/run.json`), and independent user test (`evidence/independent-test.md`). The student supplied screenshots confirming upload and a successful Git push of main after switching GitHub credentials. Anonymous repository access has not been independently verified by the assistant.
## Verification and limitations
The hosted browser run returned 19/19 PASS on Chromium on 6 December. The peer reported no errors in the three languages, navigation, form and mobile layout. The form prepares a local draft and does not send or reserve anything; there is no login or test credential. The student confirmed external GitHub link reachability; cross-browser compatibility beyond the observed tests is not fully established. InfinityFree is a free host, not a guaranteed-availability service.
## Final release procedure
The six AI exchanges are documented. Review the decisions and reflection, verify anonymous repository and contact-link access, rebuild the submission artifacts from source, and commit them. Create and push tag v1.0 only after reviewing the release. Use `git rev-parse v1.0` to obtain the exact 40-character commit SHA for mandatory MS Forms. The tested source commit above is not the future release commit; documentation-only updates do not change the deployed source. No password or hosting credential is included.

## Student release verification
The student confirmed anonymous repository and shared AI conversation access, live HTTPS site and contact-link access, profile and translation review, AI decisions, reflection and review of repository contents/history. These are student confirmations, not additional automated test executions.
