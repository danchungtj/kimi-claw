# Admissions Evidence Page — Workflow

## Step 1: Understand the Claims

Ask the user:
- What specific claims need to be proven? (e.g., "diploma required for entrance exam")
- Which universities are involved?
- Which student is this for?
- Is there an existing admissions analysis page to draw from?

Check `research/admissions/` for existing pages about this student. Read the relevant sections to extract:
- Claims being made
- Quotes already captured
- Sources already cited (PDFs, URLs)
- External links that need to be downloaded locally

## Step 2: Inventory Existing Local Assets

Check `research/admissions/` for PDFs already downloaded. List them with their filenames.

If an existing `{student-name}-assets/` folder exists, check what's already inside.

## Step 3: Identify Sources to Download

For each claim, identify:
1. **PDFs** already on disk → note their filenames
2. **Web pages** that need to be archived → collect their URLs
3. **Missing PDFs** that need to be downloaded → note the download URL

Categorize each source by what it proves:
- ETH entrance exam requirements
- Swiss university 12-year rule
- German APS gatekeeper
- IB Diploma requirements
- University-specific requirements

## Step 4: Download Web Pages

Use `WebFetch` to retrieve each web page's content.

For each page, create a local HTML file in `{student-name}-assets/evidence-sources/`:
- Include an archive header with: original URL, retrieval date, page type
- Preserve the key content (quotes, requirements, tables)
- Highlight critical quotes in red callout boxes within the archived page
- If the page is in German/Chinese, include English translations of key passages
- Cross-references between archived pages should use relative links (same folder)

## Step 5: Download Missing PDFs

If PDFs are not yet on disk, download them using:
```
curl -o "research/admissions/{student-name}-assets/{filename}.pdf" "{URL}"
```
Or use WebFetch to find the direct download link, then RunCommand to download.

## Step 6: Create the Evidence Page

Create `research/admissions/evidence-{student-name}-{year}.html`

### Page Structure

1. **Top nav** — back link to full admissions analysis page
2. **Hero (gold/amber)** — main claim in one sentence, what the page proves
3. **Section per claim group** — each with:
   - Section intro (1-2 sentences)
   - Evidence cards (3-5 per section)
   - Red summary callout with the proven conclusion
4. **Summary table** — University | Claim | Source | Where to Look
5. **Bottom line hero** — gold/amber box with the final conclusion

### Evidence Card Structure

Each card must contain:
```
- Label: "Evidence N — Source Name"
- Context sentence
- Verbatim quote (blockquote)
- Translation (if non-English source)
- "Where to look" annotation (page number, section, paragraph)
- Original URL in monospace text (for printed copies)
- Clickable link to local file
```

### Link Paths

- PDFs: `{student-name}-assets/{filename}.pdf`
- Web archives: `{student-name}-assets/evidence-sources/{filename}.html`
- Full analysis page: `{admissions-page-name}.html` (relative, same directory)

## Step 7: Add Timeline Information

If the claim involves processing times (like APS certificate or application deadlines), add a timeline subsection explaining:
- When documents become available (e.g., graduation date)
- Processing times (APS: 2-4 weeks, uni-assist: additional weeks)
- University deadlines (Summer: Jan 15, Winter: Jul 15)
- Earliest possible start date

## Step 8: Verify All Links

After creating the page:
1. Grep for all `href=` attributes in the evidence page
2. Verify each linked file exists using Glob or LS
3. Check that archived web pages' cross-references use correct relative paths
4. Count evidence cards to ensure all have `orig-url` entries

## Step 9: Report to User

Summarize:
- Evidence page created at: path
- Assets folder: path
- Number of PDFs (local)
- Number of web archives (local)
- Number of evidence cards
- All links verified

## File Naming Conventions

| Asset Type | Location | Naming Pattern |
|---|---|---|
| Evidence page | `research/admissions/` | `evidence-{student-name}-{year}.html` |
| Assets folder | `research/admissions/` | `{student-name}-assets/` |
| PDFs | `{student-name}-assets/` | `{Original-filename}.pdf` |
| Web archives | `{student-name}-assets/evidence-sources/` | `{Institution}-{page-name}.html` |

## CSS Classes (Inline in Page)

| Class | Purpose |
|---|---|
| `.hero` | Gold/amber gradient box for main claims |
| `.ev-card` | Teal-bordered evidence card |
| `.ev-card .label` | Uppercase teal label |
| `.ev-card blockquote` | Blue-bordered verbatim quote |
| `.ev-card .translation` | Grey italic translation |
| `.ev-card .where` | "Where to look" annotation |
| `.ev-card .orig-url` | Monospace original URL for print |
| `.ev-card .source-link` | Clickable button-style link to local file |
| `.callout-red` | Red summary callout |
| `.callout-red h3` | Red header |
| `.claim-num` | Gold numbered badge for sections |

## Do NOT

- Push to git or deploy to Cloudflare
- Link to external URLs for critical evidence (always download locally)
- Paraphrase primary source quotes (always use verbatim)
- Create the page without "Where to look" annotations
- Omit original URLs (they must be visible when printed)
