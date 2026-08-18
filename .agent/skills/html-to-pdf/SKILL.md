# HTML to PDF

## Purpose

Convert any local HTML page into a print-ready PDF, preserving its full CSS styling (including dark mode), fonts, and background colors. Output defaults to A4 size and dark color scheme.

## When to Use

- When you want a phone-friendly PDF copy of a research page, book summary, or study page.
- When you need a printable/print-on-demand version of an HTML document.
- When CSS `printBackground` or `prefers-color-scheme` matters.

## Why Playwright + Chromium

- **Faithful rendering** — uses a real browser instead of reimplementing CSS layout.
- **Dark mode support** — emulates `prefers-color-scheme: dark`.
- **Background colors preserved** — `printBackground: true` keeps gradients and fills.
- **A4 / A3 / Letter** — standard page formats selectable via CLI.

## Installation

Run once from the repo root to install the local Node dependencies and Chromium binary:

```powershell
Set-Location .agent/skills/html-to-pdf
npm install
npx playwright install chromium
```

Dependencies are kept inside the skill folder; no global install is required.

## Usage

### From /scripts (recommended)

```powershell
python scripts/html_to_pdf.py books/the-international-jew/the-international-jew.html
```

This writes `books/the-international-jew/the-international-jew.pdf` next to the source file.

### With options

```powershell
python scripts/html_to_pdf.py books/the-international-jew/the-international-jew.html `
  --output books/the-international-jew/the-international-jew-phone.pdf `
  --format A4 `
  --theme dark `
  --margin 8mm
```

### Direct Node renderer

```powershell
node .agent/skills/html-to-pdf/scripts/print_to_pdf.js books/slug/page.html output.pdf --format A4 --theme dark --margin 10mm
```

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `<html>` | — | Required. Path to the source HTML file. |
| `--output, -o` | `<input>.pdf` | Output PDF path. |
| `--format` | `A4` | Page size: `A4`, `Letter`, `A3`, `Legal`. |
| `--theme` | `dark` | `dark` or `light`. Affects `prefers-color-scheme`. |
| `--margin` | `10mm` | Page margins on all sides. |
| `--landscape` | off | Landscape orientation instead of portrait. |

## Output

The script prints the written PDF path and file size. PDFs include:

- Embedded fonts
- Background colors and gradients
- Web links preserved as clickable annotations
- Dark-mode styles where the page supports them

## Important Notes

- **Use local file paths**, not URLs. The renderer uses the `file://` protocol.
- **Local linked assets** (CSS, JS, images) should use relative paths from the HTML file so Chromium can resolve them.
- **Long pages** are paginated automatically by Chromium.
- **First run on Windows** may trigger a SmartScreen or Defender prompt on the downloaded Chromium binary; allow it if prompted.

## FAQ

**My CSS is not rendering correctly.**
Open the HTML in a browser to check paths. The renderer resolves relative URLs relative to the HTML file location.

**Fonts look different in the PDF.**
Make sure the fonts are installed on the system or loaded via local CSS `@font-face` rules.

**I want white paper instead of dark mode.**
Pass `--theme light`.

## Files

- `.agent/skills/html-to-pdf/scripts/print_to_pdf.js` — Node.js renderer.
- `.agent/skills/html-to-pdf/package.json` — local Node dependencies.
- `scripts/html_to_pdf.py` — user-facing Python CLI.
