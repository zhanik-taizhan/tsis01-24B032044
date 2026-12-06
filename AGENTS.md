# Agent instructions
## Scope
Static personal learning portfolio, no authentication, no real contact submission. Preserve eight data-section markers and three language data-testid buttons.
## Commands
Serve: `python -m http.server 8000 --directory src`. Automated browser checks: `python scripts/check_site.py` (requires Playwright and Chromium). Review: `git diff --check`, `git status`.
## Conventions
UTF-8, semantic HTML, CSS system fonts, separate content dictionary and controller. No unnecessary dependencies, no remote scripts or assets. Update all three languages together. Do not publish unverified biographical claims or private data. Never expose secrets or use production credentials; no auto-deployment or tagging. Human approval before release.
## Acceptance criteria
See docs/requirements.csv and docs/tests.csv. Three languages, correct metadata, eight sections, 375 px layout, accessible keyboard controls, validated local-only draft, HTTPS hosted release, real evidence. Do not fabricate tests, AI exchanges, review or teacher checkpoints.
