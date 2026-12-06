# TSIS #01 — Taizhan Zhantemir learning portfolio
## Student
Taizhan Zhantemir, KBTU, 24B032044; group Tue, 13 - 16 (verify against form).
## Scope and links
A static three-language personal portfolio, no authentication or server-side inquiry. Public InfinityFree URL, GitHub repository and vibe project link must be filled in submission.json before v1.0. Draft is not yet a public release.
## How to run
Open `src/index.html` or run `python -m http.server 8000 --directory src` and open the local preview. Local HTTP is for development only. For automated tests install `python -m pip install playwright` and `python -m playwright install chromium`, then `python scripts/check_site.py`. For hosted tests use `python scripts/check_site.py https://YOUR-ACTUAL-DOMAIN/`. For report rebuilding: `python -m pip install reportlab python-pptx` then `python scripts/build_submission.py`. The HTML/CSS/JS site requires no npm, PHP, database or runtime packages.
## Repository map
- `src/`: deploy these files only, directly into InfinityFree htdocs.
- `docs/`: requirements, privacy, design, testing, review, launch, reflection, checkpoints, diagrams, evidence.
- `ai/`: six required genuine exchanges. Template records must be replaced with actual prompts and complete responses.
- `submission/`: five required deliverables, regenerated from source documents.
- `scripts/`: reproducible test and report utilities.
## Release process
Review factual profile data and translations. Create public repository, preserve history, deploy exact src files via InfinityFree and HTTPS. Run hosted checks, manual desktop/mobile and independent user tests, capture results. Complete AI evidence and supervision records truthfully. Rebuild submission files, commit, tag v1.0, push tag, submit full tag SHA in mandatory MS Forms. Never commit passwords, tokens, test credentials, private data or hosting secrets. Do not submit a draft or tag until the release has been checked.
