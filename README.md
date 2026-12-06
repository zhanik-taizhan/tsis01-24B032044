# TSIS #01 — Taizhan Zhantemir learning portfolio
## Student
Taizhan Zhantemir, KBTU, 24B032044; group Tue, 13 - 16 (verify against form).
## Scope and links
A static three-language personal portfolio, no authentication or server-side inquiry. Live site: https://taizhan-zhantemir.gt.tc/

Repository: https://github.com/zhanik-taizhan/tsis01-24B032044

Hosted test result: 19/19 (6 December 2026). Six genuine AI exchanges are documented; review the release checklist before tagging v1.0.
## How to run
Open `src/index.html` or run `python -m http.server 8000 --directory src` and open the local preview. Local HTTP is for development only. For automated tests install `python -m pip install playwright` and `python -m playwright install chromium`, then `python scripts/check_site.py`. For hosted tests use `python scripts/check_site.py https://taizhan-zhantemir.gt.tc/`. For report rebuilding: `python -m pip install reportlab python-pptx pillow pypdf` then `python scripts/build_submission.py`. The HTML/CSS/JS site requires no npm, PHP, database or runtime packages.
## Repository map
- `src/`: deploy these files only, directly into InfinityFree htdocs.
- `docs/`: requirements, privacy, design, testing, review, launch, reflection, checkpoints, diagrams, evidence.
- `ai/`: six required genuine exchanges. All six genuine exchanges are recorded.
- `submission/`: five required deliverables, regenerated from source documents.
- `scripts/`: reproducible test and report utilities.
## Release process
Review factual profile data and translations. Create public repository, preserve history, deploy exact src files via InfinityFree and HTTPS. Run hosted checks, manual desktop/mobile and independent user tests, capture results. Complete AI evidence and supervision records truthfully. Rebuild submission files, commit, tag v1.0, push tag, submit full tag SHA in mandatory MS Forms. Never commit passwords, tokens, test credentials, private data or hosting secrets. Do not submit a draft or tag until the release has been checked.

## Student release verification
The student confirmed anonymous repository and shared AI conversation access, live HTTPS site and contact-link access, profile and translation review, AI decisions, reflection and review of repository contents/history. These are student confirmations, not additional automated test executions.
