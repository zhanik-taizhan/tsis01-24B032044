# T8 — Deployment and launch
## Status
NOT DEPLOYED in this draft. InfinityFree is mandatory, and the public URL must use HTTPS. GitHub Pages or Bolt Hosting alone is not an acceptable substitute. No URL, launch date, public commit or teacher approval is claimed.
## Procedure
1. Create a free InfinityFree account/subdomain; use the official client area. Never share passwords, FTP credentials or account screenshots that reveal secrets.
2. Open hosting account → File Manager → htdocs. Upload only the four current files from src/ (index.html, style.css, content.js, app.js) directly into htdocs. Remove an unused default landing page only if it conflicts; do not upload repository or documentation files.
3. Enable/verify HTTPS with the actual subdomain; check the address in a private window and on a phone. Run `python scripts/check_site.py https://ACTUAL-DOMAIN/` and retain the hosted results and screenshots. Test the GitHub link and all three language controls manually. Record date and host limitations.
4. Confirm public repo name tsis01-24B032044, complete submission.json, actual vibe project URL, and all required evidence. Rebuild the PDF/AI PDF/presentation from working sources. Commit release evidence. Create and push v1.0, then use `git rev-parse v1.0` for the 40-character SHA in MS Forms. The tag identifies the whole submission; the tested code commit is separately recorded in test output. Do not embed a self-referential SHA in a file committed at that SHA.
