---
name: "admissions-evidence-page"
description: "Creates evidence pages with local PDFs, archived web pages, and verbatim quotes proving specific admission claims. Invoke when user needs to show a student or parents documented proof of university admission requirements during a meeting."
---

# Admissions Evidence Page Builder

## Purpose

When meeting with students or parents, you need a page that proves specific claims (e.g., "you cannot take the entrance exam without a diploma") with **clickable primary sources** hosted locally — no internet required. This skill creates that page.

## When to Invoke

- User says "create an evidence page" or "show evidence for" an admissions claim
- User needs to prepare for a meeting with a student or parents
- User wants to prove a specific admissions requirement with primary sources
- User asks to "pull out quotes" or "collect links" proving a claim

## What the Skill Produces

1. **A new HTML evidence page** in `research/admissions/` (e.g., `evidence-{student-name}-{year}.html`)
2. **A new assets folder** in `research/admissions/` (e.g., `{student-name}-assets/`) containing:
   - Downloaded PDFs from university websites
   - Archived HTML copies of key web pages (in an `evidence-sources/` subfolder)
3. Each evidence card on the page has:
   - A verbatim quote from the source document
   - A "Where to look" annotation (page number, section, paragraph)
   - The original full URL displayed in monospace text (for printed copies)
   - A clickable link to open the local PDF or archived web page

## Page Structure (Template)

```
HERO (gold/amber gradient)
  → Main claim in one headline sentence
  → What this page proves

SECTION 1: First claim group
  ├── Evidence card: Quote + "Where to look" + Original URL + Local link
  ├── Evidence card: ...
  └── Red callout: Summary of what's proven

SECTION 2: Second claim group
  ├── Evidence card: ...
  └── Red callout: Summary

SECTION N: Additional sections as needed

SUMMARY TABLE
  → University | Claim | Source Document | Where to Look

BOTTOM LINE
  → Gold/amber hero box with the conclusion
```

## Visual Style

Reuse the existing research page dark theme:
- Background: `#0d1117`
- Gold/amber hero treatment for key conclusions (gradient `#1a1404` → `#0d1117`, border `#d4a84b`)
- Teal callout boxes for evidence cards (border-left `#00d4aa`)
- Red callout boxes for blocking factors (border-left `#f87171`)
- Monospace font for original URLs (`Consolas, Courier New, monospace`)
- No dependency on `research.css` — all styles inline for portability

## Evidence Card Template

```html
<div class="ev-card">
  <div class="label">Evidence N — Source Name</div>
  <p>Context sentence explaining what this source proves.</p>
  <blockquote>
    <!-- Verbatim quote from the source -->
  </blockquote>
  <p class="translation"><em>Translation: "..."</em></p>  <!-- if non-English -->
  <p class="where"><strong>Where to look:</strong> Page X, Section Y</p>
  <p class="orig-url"><strong>Original URL:</strong> https://...</p>
  <a class="source-link" href="{assets-folder}/{filename}" target="_blank">Open Source</a>
</div>
```

## Workflow

See `workflow.md` in this skill directory for the step-by-step process.

## Key Rules

1. **Every link must be local** — PDFs and web pages are downloaded and hosted in the assets folder
2. **Every source shows its original URL** in plain text so it works when printed
3. **Quotes are verbatim** — never paraphrase primary source quotes
4. **"Where to look" tells the reader the exact page/section** — not just "see this document"
5. **The assets folder name follows the pattern** `{student-name}-assets/` and lives in `research/admissions/`
6. **Archived web pages go in** `{student-name}-assets/evidence-sources/`
7. **PDFs go directly in** `{student-name}-assets/`
8. **No git push or Cloudflare deployment** — these pages are for local/private use during meetings
9. **Link back to the full admissions analysis page** if one exists

## Existing Evidence Pages

- `research/admissions/evidence-mashenpei-2027.html` — Proof that a 12-year diploma is required for ETH entrance exams and German university applications (APS gatekeeper). Assets in `research/admissions/mashenpei-assets/`.
