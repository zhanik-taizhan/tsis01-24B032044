# T3 — Design and architecture
A single-page, static architecture: index.html defines semantic landmarks and eight section anchors; style.css provides responsive presentation; content.js supplies the three dictionaries; app.js renders content, switches languages, validates and clears the local inquiry form. No server runtime, API, account or database. Browser storage holds only the language preference. The page remains on the same section during language switching. An English default is used if a saved language is missing or invalid.

## Decisions and trade-offs
1. Static HTML/CSS/JS instead of React or PHP: minimal deployment risk, no build dependencies, same files uploaded to htdocs; manual DOM binding is less convenient than a framework for a large site.
2. Single page instead of eight routes: every required section is reachable via anchors, translations share one state and direct hosting requires no rewrite rules; the page is longer, so section navigation and clear headings are needed.
3. No backend contact form: avoids collection, spam and credential exposure; the visitor must initiate contact separately through GitHub. A local draft is explicitly not a sent message.
4. Original CSS monogram instead of a portrait: no image copyright or private photo exposure; less personal visual identity.

## Editable design models
See diagrams/use-case.mmd, components.mmd, sitemap.mmd, wireframe-desktop.mmd, wireframe-mobile.mmd. The wireframes are low-fidelity, not screenshots.
