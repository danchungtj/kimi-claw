# HTML-to-PDF Workflow

## Purpose

Convert any local HTML page in the repository into a print-ready PDF while preserving its full CSS styling (including dark mode), local fonts, background colors, and clickable links.

## Quick Start Checklist

1. [ ] Read `skills/html-to-pdf/SKILL.md` or `.agent/skills/html-to-pdf/SKILL.md`
2. [ ] Confirm Playwright dependencies are installed (one-time setup)
3. [ ] Identify the source HTML file and desired output options
4. [ ] Run `scripts/html_to_pdf.py <path-to.html>`
5. [ ] Verify the PDF renders correctly
6. [ ] Update source document or memory notes if the conversion revealed missing assets

## Prerequisites

- Node.js installed
- PowerShell or Windows Terminal
- Chromium binary downloaded by Playwright (handled by setup step)

## Phase 1: Install Renderer Dependencies

Run once from the repo root. Dependencies are kept inside the skill folder; no global install is required.

```powershell
cd .agent/skills/html-to-pdf
npm install
npx playwright install chromium
cd ../../..
```

If you see a Windows SmartScreen or Defender prompt on the downloaded Chromium binary, allow it. The binary is cached by Playwright, so subsequent conversions do not redownload it.

## Phase 2: Convert HTML to PDF

### Default conversion

```powershell
python scripts/html_to_pdf.py books/slug/page.html
```

This writes `books/slug/page.pdf` next to the source file using A4 size, dark theme, and 10mm margins.

### With options

```powershell
python scripts/html_to_pdf.py books/slug/page.html `
  --output books/slug/page-phone.pdf `
  --format A4 `
  --theme dark `
  --margin 8mm
```

Available options:

| Flag | Default | Description |
|------|---------|-------------|
| `<html>` | — | Required. Path to the source HTML file. |
| `--output, -o` | `<input>.pdf` | Output PDF path. |
| `--format` | `A4` | Page size: `A4`, `Letter`, `A3`, `Legal`. |
| `--theme` | `dark` | `dark` or `light`; sets `prefers-color-scheme`. |
| `--margin` | `10mm` | Page margins on all sides. |
| `--landscape` | off | Landscape orientation instead of portrait. |

## Phase 3: Verify Output

1. Open the generated PDF in a PDF reader.
2. Confirm background colors and gradients rendered (especially for dark mode).
3. Confirm local fonts loaded correctly.
4. Check that links are still clickable.
5. For long pages, verify pagination is acceptable.

## Troubleshooting

**CSS or images are missing in the PDF.**
- Open the source HTML in a browser and check the console for 404s.
- Ensure all CSS, JS, and image paths are relative to the HTML file location so Chromium can resolve them via `file://`.

**Fonts look different.**
- Verify the fonts are installed system-wide or loaded via local CSS `@font-face` rules pointing to files inside `/fonts/` or `/libs/fonts/`.

**Conversion fails on first run.**
- Re-run `npx playwright install chromium` in `.agent/skills/html-to-pdf/` and allow any security prompts.

**Output is too dark / wrong theme.**
- Pass `--theme light` for white-paper output.

## When to Update AGENTS.md or This Workflow

- If a new page type (e.g., Chinese research pages) requires special print CSS, record that rule.
- If a new format becomes the user's preferred default, update the workflow.
- If the renderer is replaced or new flags are added, sync this doc, `SKILL.md`, and `AGENTS.md`.
