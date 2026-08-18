---
name: school-online-forms
description: Build anonymous bilingual (EN/中文) online forms for TEHS students, parents, and staff using Cloudflare Pages + D1. Covers surveys, course registration, event RSVPs, teacher evaluations, and any structured data collection. Produces a student-facing form, a teacher dashboard with table + CSV export, and a Chromium MV3 autofill extension (Phase 3). Use when Dan asks to create a new school form, survey, or data collection tool.
---

# School Online Forms

Build and deploy anonymous, bilingual HTML forms backed by Cloudflare D1 — zero infrastructure, zero PII, $0 cost at TEHS scale.

## When to Use

- Dan says "create a form," "new survey," "course registration," "feedback form"
- Dan needs students/parents/staff to submit structured data
- Dan wants a dashboard to view and export submissions
- Dan asks about collecting data without Google Forms (blocked in China)

## Architecture

```
Cloudflare Pages          ← Hosts static HTML/CSS/JS + Pages Functions
  public/index.html       ← Student-facing bilingual form
  public/dashboard.html   ← Teacher dashboard (table, filters, CSV)
  public/app.js           ← Language toggle + form submit
  public/styles.css       ← Shared CSS (teal palette, bilingual rules)

Cloudflare Pages Functions
  functions/api/submit.js ← POST → INSERT into D1 (whitelist, no PII)
  functions/api/list.js   ← GET → SELECT from D1 (returns JSON)

Cloudflare D1 (SQLite)
  survey-db               ← Single database, one table per form
  {form_slug}             ← Per-form table (all TEXT columns, nullable)
```

**Hard rules:**
- No PII ever stored (no IP, name, email, user-agent, cookie)
- All questions optional — students skip anything
- Bilingual via CSS toggle, not a library
- No CDNs — all assets local
- No build step — vanilla HTML/CSS/JS

## Quick Start

### Create a new form from scratch

1. Read `online-forms/prd.md` for architecture and design decisions
2. Read `online-forms/workflow.md` for the step-by-step process
3. Use `online-forms/survey-app/` as the reference implementation — copy and modify templates

### Reference implementation

`online-forms/survey-app/` contains the fully working AI Coding Class Student Feedback Survey:
- 7 questions (radio + textarea)
- Bilingual EN/中文 toggle
- Dashboard with stats, filters, CSV export
- Deployed at `https://ai-coding-survey.pages.dev`

### Copy-paste workflow (fastest path)

```bash
# 1. Clone the reference
cp -r online-forms/survey-app my-new-form
cd my-new-form

# 2. Create Pages project
wrangler pages project create my-new-form --production-branch main

# 3. Update wrangler.toml name
# Edit: name = "my-new-form"

# 4. Rewrite schema.sql with new table + columns
# 5. Rewrite functions/api/submit.js (allowed array + table name)
# 6. Rewrite functions/api/list.js (table name + columns)
# 7. Rewrite public/index.html (questions, labels, field names)
# 8. Rewrite public/dashboard.html (LABELS, Q_HEADERS, filters)
# 9. Apply schema:
wrangler d1 execute survey-db --remote --file=schema.sql

# 10. Test locally:
wrangler pages dev ./public

# 11. Deploy:
wrangler pages deploy ./public --branch main --project-name my-new-form --commit-dirty=true
```

## Form Patterns

### Radio question (single-select)

```html
<section class="question">
    <div class="q-title">
        <span class="q-num">1.</span>
        <span class="en">English question text here?</span>
        <span class="zh">中文问题？</span>
    </div>
    <div class="radios en">
        <label><input type="radio" name="q1_field" value="option_a"> Label EN A</label>
        <label><input type="radio" name="q1_field" value="option_b"> Label EN B</label>
    </div>
    <div class="radios zh">
        <label><input type="radio" name="q1_field" value="option_a"> 标签 A</label>
        <label><input type="radio" name="q1_field" value="option_b"> 标签 B</label>
    </div>
</section>
```

### Textarea question (free text)

```html
<section class="question">
    <div class="q-title">
        <span class="q-num">3.</span>
        <span class="en">English question?</span>
        <span class="zh">中文问题？</span>
    </div>
    <textarea name="q3_field" rows="4" maxlength="5000"
        data-placeholder-en="English placeholder..."
        data-placeholder-zh="中文占位符..."></textarea>
</section>
```

### API submit.js template

```js
export async function onRequestPost(context) {
    const { request, env } = context;
    let body;
    try { body = await request.json(); } catch { return json({ error: "Invalid JSON" }, 400); }

    const allowed = ["language", "q1_field", "q2_field", /* ... */];
    const data = {};
    for (const key of allowed) {
        const v = body[key];
        if (typeof v === "string") {
            let val = v.trim().slice(0, 5000);
            if (key === "language") val = val === "zh" ? "zh" : "en";
            if (val.length > 0) data[key] = val;
        }
    }

    const answerKeys = allowed.filter(k => k !== "language");
    if (!answerKeys.some(k => data[k] !== undefined)) {
        return json({ error: "Please answer at least one question." }, 400);
    }

    const columns = Object.keys(data);
    const placeholders = columns.map(() => "?").join(", ");
    const values = columns.map(k => data[k]);

    try {
        const result = await env.survey_db
            .prepare(`INSERT INTO {form_slug} (${columns.join(", ")}) VALUES (${placeholders})`)
            .bind(...values)
            .run();
        return json({ ok: true, id: result.meta.last_row_id });
    } catch (err) {
        return json({ error: "Database error", detail: String(err) }, 500);
    }
}
```

### Dashboard LABELS pattern

```js
const LABELS = {
    q1_field: {
        option_a: "Option A Display", option_b: "Option B Display"
    }
};
const Q_HEADERS = [
    ["submitted_at", "Submitted"],
    ["language",     "Lang"],
    ["q1_field",    "Q1 Label"],
    // ...
];
const TEXT_KEYS = new Set(["q3_field", "q4_field"]); // which columns show as wrapped text
```

## D1 Reference

```
Account:    dan.chung.tj@gmail.com (6ab60985640a8d770b9f99d0f551232e)
Database:   survey-db (d790d359-323b-4070-9ac0-ee599f692ef1, WNAM)
Binding:    survey_db (in wrangler.toml)
```

### Common commands

```bash
# Apply schema
wrangler d1 execute survey-db --remote --file=schema.sql

# List tables
wrangler d1 execute survey-db --remote --command="SELECT name FROM sqlite_master WHERE type='table'"

# View data
wrangler d1 execute survey-db --remote --command="SELECT * FROM {form_slug} LIMIT 10"

# Count rows
wrangler d1 execute survey-db --remote --command="SELECT COUNT(*) FROM {form_slug}"

# Add column to existing table
wrangler d1 execute survey-db --remote --command="ALTER TABLE {form_slug} ADD COLUMN q_new TEXT"

# Delete test row
wrangler d1 execute survey-db --remote --command="DELETE FROM {form_slug} WHERE id=1"
```

## Phase 2 Roadmap (Form Generator)

The end goal is `scripts/generate-form.py` that reads a JSON form definition and outputs all files:

```json
{
  "form_slug": "course-registration",
  "title": { "en": "...", "zh": "..." },
  "questions": [
    { "id": "q1", "field_name": "course", "type": "radio", "label": {...}, "options": [...] }
  ],
  "dashboard": { "stats": [...], "filters": [...] }
}
```

This enables:
- Non-technical form creation by editing a JSON file
- Consistent API/HTML generation from a single source of truth
- Reusable dashboard that reads form definitions at load time

Not yet built — currently forms are created by hand using `online-forms/survey-app/` templates.

## Phase 3 Roadmap (Chromium MV3 Extension)

A browser extension that:
1. Fetches submissions from `/api/list`
2. Reads target webpage form fields
3. Maps survey fields → webpage fields (configurable per domain)
4. One-click autofill

See `online-forms/prd.md` Section 9 for full plan.

## Files

| File | Purpose |
|------|---------|
| `online-forms/prd.md` | Full architecture, D1 design, JSON schema, preferences |
| `online-forms/workflow.md` | Step-by-step create/deploy/test workflow |
| `online-forms/survey-app/` | Reference implementation (AI Coding feedback form) |
| `online-forms/alumni-survey/` | Second deployed form (Alumni Spotlight Survey) |
| `scripts/generate-form.py` | Form generator (Phase 2 — planned) |
