# Athir Learning Guide

Interactive HTML study guide for the **Odoo 19** addon `bh_athir_integration`.

Educational text is in **Egyptian Arabic**; technical identifiers stay in **English**. Layout is **RTL**, with code blocks forced **LTR**.

## Open the guide

```bash
# From this folder — any modern browser:
xdg-open index.html
# or: firefox index.html / google-chrome index.html
```

No build step. Open `index.html` directly (`file://` works). Sidebar, search, progress, and theme need JavaScript enabled.

## Directory

```
bh_athir_learning_guide/
├── index.html
├── glossary.html
├── index-files.html
├── index-classes.html
├── checklist.html
├── README.md
├── css/style.css
├── js/
│   ├── lessons-config.js
│   ├── shell.js
│   ├── navigation.js
│   └── app.js
└── lessons/
    ├── 01-business-overview.html
    ├── …
    └── 17-architecture-review.html
```

`_generate.py` regenerates HTML from embedded lesson bodies (optional for maintainers).

## External dependencies (CDN — internet preferred)

| Resource | CDN | Purpose |
|---|---|---|
| Cairo + JetBrains Mono | Google Fonts | Arabic UI + monospace code |
| Prism.js 1.29 | cdnjs | Syntax highlighting |
| Mermaid 10 | jsDelivr | Architecture / sequence diagrams |

**Without internet:** lessons remain readable (HTML + local CSS/JS). Fonts fall back to system fonts; Prism/Mermaid features degrade (app.js shows a short Mermaid warning). Offline copies of the CDNs are not bundled.

## Features

- Sidebar of all 17 lessons + reference pages
- Prev/Next lesson navigation
- Search (Ctrl+K) over titles/keywords/excerpts + current page text
- Progress checkboxes + progress bar (`localStorage`)
- Dark/light theme (`localStorage`)
- In-lesson TOC (from `h2[id]`)
- Expandable sections, quizzes, copy buttons on code blocks
- Mermaid diagrams grounded in the real addon flow
- Clear **actual vs theory** callouts

## Source of truth

Content was derived from the addon under `/home/asm/senior/bh_athir_integration` (controllers, application, adapters, domain, mappers, gateways, models, security, tests, README). Incomplete items (refunds, unused auto-post flags, unverified Athir wire sample) are marked explicitly.

**Original addon files were not modified** to produce this guide; output lives only under `bh_athir_learning_guide/`.
