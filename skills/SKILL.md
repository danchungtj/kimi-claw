---
name: deep-research
description: Conduct deep, multi-source research on any topic and produce a single verified HTML report with citations, images, and diagrams when appropriate. Use when the user asks to 'research' something, wants 'deep research', needs a 'research report', or requests investigation with verified sources and reference links. Always produce a standalone HTML file in the research/ directory.
---

# Deep Research

Produce rigorously sourced, single-file HTML research reports.

## Workflow

1. **Query decomposition** — Break the topic into 3–7 sub-questions that, if answered, fully cover the topic.
2. **Multi-source search** — For each sub-question, run at least 2 distinct web searches (different queries, different engines if possible). Prefer: primary sources (gov docs, court filings, official statements), reputable news (Reuters, AP, BBC, major outlets with editorial boards), academic or think-tank papers, and verified social media (official accounts only). Avoid: anonymous forums, unverified blogs, partisan outlets without cross-verification.
3. **Cross-verification** — Every factual claim must be confirmed by at least 2 independent sources before inclusion. If sources conflict, note the conflict explicitly.
4. **Write the HTML report** — Single file, self-contained, with inline citations.
5. **Commit and push** — Add to research/ directory in kimi-claw repo.

## Search Discipline

- Minimum 5 distinct search queries per research task.
- Use `kimi_search` for breadth, `web_fetch` for depth on promising URLs.
- When a source looks important, fetch its full text and quote directly.
- Track every URL used — they become citations.
- If a claim cannot be verified, mark it as `[unverified]` or omit it.

## Citation System

Use numbered footnotes at the bottom of the report:

```html
<p>...the event occurred on April 28, 2026<sup><a href="#ref-1">[1]</a></sup>...</p>

<ol class="references">
  <li id="ref-1"><a href="https://...">Title — Publication, Date</a></li>
</ol>
```

Every non-obvious claim gets a citation. "The sky is blue" does not. "The suspect graduated from Caltech" does.

## HTML Report Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Topic — Research Report</title>
  <style>
    /* Dark theme, clean typography, golden accent */
    body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #0d1117; color: #c9d1d9; line-height: 1.7; max-width: 780px; margin: 0 auto; padding: 3rem 2rem; }
    h1 { font-size: 2rem; color: #e6edf3; margin-bottom: 0.5rem; }
    .meta { color: #8b949e; font-size: 0.875rem; margin-bottom: 2rem; }
    h2 { color: #e6edf3; margin-top: 2.5rem; font-size: 1.3rem; border-bottom: 1px solid #21262d; padding-bottom: 0.5rem; }
    a { color: #58a6ff; }
    sup a { font-size: 0.75rem; }
    .references { margin-top: 3rem; padding-top: 2rem; border-top: 2px solid #21262d; }
    .references li { margin-bottom: 0.75rem; font-size: 0.9rem; }
    img { max-width: 100%; border-radius: 6px; margin: 1rem 0; }
    .mermaid { background: #161b22; padding: 1rem; border-radius: 6px; margin: 1rem 0; }
    blockquote { border-left: 3px solid #58a6ff; padding-left: 1rem; margin: 1.5rem 0; color: #8b949e; }
  </style>
</head>
<body>
  <h1>Report Title</h1>
  <div class="meta">Researched on Date · X sources cited</div>
  
  <!-- Content with inline citations -->
  
  <ol class="references">
    <!-- Numbered citations -->
  </ol>
</body>
</html>
```

## Visual Elements

**Images**: Only include when they genuinely aid understanding. Screenshots of documents, charts from sources, or relevant photographs. Always attribute.

**Flowcharts/Diagrams**: Use Mermaid JS for flowcharts when relationships or sequences are complex:

```html
<pre class="mermaid">
graph TD
    A[Event] --> B[Outcome 1]
    A --> C[Outcome 2]
</pre>
<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs';
  mermaid.initialize({ startOnLoad: true, theme: 'dark' });
</script>
```

**Tables**: Use for comparative data (polls, financial figures, timelines).

## Quality Checklist Before Delivery

- [ ] Every factual claim has a citation or is marked [unverified]
- [ ] At least 5 distinct sources used
- [ ] Conflicting information is noted, not suppressed
- [ ] No circular citations (Source A citing Source B citing Source A)
- [ ] HTML is self-contained (no external CSS/JS dependencies except Mermaid CDN)
- [ ] File saved to `research/<topic-slug>.html`
- [ ] Added to repo, committed, and pushed

## Tone

Clinical, precise, skeptical. Not alarmist, not dismissive. Let the evidence carry the weight. When uncertainty exists, say so explicitly.

## Reference Organization

Keep a scratch file during research to track sources:

```
[1] https://... — USA Today, Apr 28 2026 — Primary on suspect identity
[2] https://... — Reuters, Apr 27 2026 — Confirms timing
[3] https://... — Court filing PDF — Charges details
```

This becomes the References section at the end.
