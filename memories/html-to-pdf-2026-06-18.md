# Learnings: HTML-to-PDF Skill (2026-06-18)

## Overview

Created a reusable skill for converting local HTML pages into print-ready PDFs. The user wanted a reliable way to turn research pages, book summaries, and other HTML content into PDFs that preserved CSS styling, dark mode, and local fonts.

## Solution

### Stack
- **Playwright + Chromium** for headless browser rendering.
- **Node.js renderer** inside the skill folder: `.agent/skills/html-to-pdf/scripts/print_to_pdf.js`.
- **Python CLI wrapper** in the canonical scripts location: `scripts/html_to_pdf.py`.

### Why Playwright
- Uses a real browser instead of reimplementing CSS layout, so complex `research.css` / `book.css` render faithfully.
- `page.emulateMedia({ media: 'screen', colorScheme: theme })` lets us choose dark or light output.
- `printBackground: true` preserves background colors and gradients.
- `page.pdf()` supports A4, A3, Letter, Legal, portrait/landscape, and margins.

## Files Created

| File | Purpose |
|------|---------|
| `.agent/skills/html-to-pdf/SKILL.md` | Skill definition and usage guide. |
| `.agent/skills/html-to-pdf/scripts/print_to_pdf.js` | Node.js renderer. Parses CLI args, launches Chromium, generates PDF. |
| `.agent/skills/html-to-pdf/package.json` | Local Playwright dependency; no global install needed. |
| `scripts/html_to_pdf.py` | User-facing Python CLI that shells out to the Node renderer. |
| `.agent/workflows/html-to-pdf.md` | Step-by-step workflow doc for future conversions. |

## CLI Options

| Flag | Default | Notes |
|------|---------|-------|
| `--output, -o` | `<input>.pdf` | Output path. |
| `--format` | `A4` | A4, A3, Letter, Legal. |
| `--theme` | `dark` | dark or light; drives `prefers-color-scheme`. |
| `--margin` | `10mm` | Uniform margins. |
| `--landscape` | off | Rotate to landscape. |

## Setup Process

1. `cd .agent/skills/html-to-pdf`
2. `npm install`
3. `npx playwright install chromium`

The Chromium binary is downloaded once and cached by Playwright. On Windows, this may trigger a SmartScreen / Defender prompt; the user must allow it.

## Key Decisions

### User-facing script in `/scripts/`, renderer in `.agent/skills/`
Kept `html_to_pdf.py` in `/scripts/` per the AGENTS.md rule that user-facing scripts live there. The Playwright-specific renderer and its `node_modules` stay inside the skill folder to keep the root clean and avoid polluting `/scripts/` with Node dependencies.

### Dark-mode default
Defaulted to `--theme dark` because the repository's research and book pages look best in dark mode, and the user will likely want PDFs that match the on-screen experience. Default format is A4 because it is the most common print/PDF format globally.

### Wait for fonts
Added a 1000ms `waitForTimeout` after `networkidle` to let webfonts settle before PDF generation. This is a pragmatic short-term fix; for pages with heavier webfonts or slow local fonts, we may need a more deterministic signal.

## Gotchas

1. **Windows Defender / SmartScreen** — the first Playwright Chromium download can be flagged. The user must allow the binary or the conversion hangs silently.
2. **Relative asset paths** — if the HTML uses absolute or broken paths for CSS/images, the PDF will render without them. All research/book pages must use relative paths from the HTML file.
3. **Local fonts** — fonts referenced only via system names may fall back if not installed. Pages using `@font-face` with files in `/libs/fonts/` or `/fonts/` are safer.
4. **Long pages** — Chromium paginates automatically. Some visually tuned pages may need `@media print` overrides in the future.
5. **Skill location in AGENTS.md** — added to both the skills list and the hard-rules section to avoid ad-hoc puppeteer scripts being written later.

## Updates to AGENTS.md

- Added `html-to-pdf` to the **Utilities & Workflows** skill list.
- Added `html_to_pdf.py` to the scripts table.
- Clarified the script-location rule: user-facing scripts must be in `/scripts/`; skill-specific helper scripts may live in `.agent/skills/<skill>/scripts/` when called through a `/scripts/` entry point.
- Added a hard rule: **HTML-to-PDF conversions use the canonical renderer** — `scripts/html_to_pdf.py` + `.agent/skills/html-to-pdf/scripts/print_to_pdf.js`. No ad-hoc scripts. Default A4 dark, override only when asked.

## What to Improve Next Time

1. **Font readiness detection** — replace the 1000ms hard wait with a `document.fonts.ready` check inside the browser for more reliable font loading.
2. **Header/footer support** — add optional page numbers, document title, or URL in the PDF margins if the user needs printable research handouts.
3. **Print-specific CSS** — consider adding `@media print` tweaks to `research.css` and `book.css` for better page breaks and hiding interactive UI.
4. **Batch conversion** — if the user often wants multiple PDFs at once, add a `--batch` or directory mode to `scripts/html_to_pdf.py`.
5. **Link to workflow doc from SKILL.md** — keep the two docs in sync if options change.
