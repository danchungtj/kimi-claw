# School Online Forms — Workflow

## Purpose

Create a new anonymous online form (survey, RSVP, registration, evaluation) for TEHS students/parents/staff using Cloudflare Pages + D1. Every form gets its own Pages project, a shared D1 database, a student-facing HTML form, and a teacher dashboard with table + CSV export.

## Prerequisites (one-time setup)

- Wrangler installed globally: `npm install -g wrangler`
- Authenticated: `set CLOUDFLARE_API_TOKEN=xxx`
- D1 database `survey-db` already exists (id: `d790d359-323b-4070-9ac0-ee599f692ef1`, region: WNAM)
- Cloudflare account: `dan.chung.tj@gmail.com`, Account ID `6ab60985640a8d770b9f99d0f551232e`

---

## Phase 1: Plan the Form

### 1.1 Define questions

Write down every question with:
- **Field name** (snake_case, e.g., `q3_class_structure`)
- **Type**: `radio` / `checkbox` / `textarea` / `text`
- **Bilingual labels** (EN + ZH)
- **Options** (for radio/checkbox — value + label_en + label_zh)
- **Placeholder** (for text/textarea)
- **Required?** (default: all optional)

### 1.2 Choose a form slug

Pick a descriptive short name: `course-registration`, `parent-survey`, `ee-topic-preference`. This becomes:
- The Pages project name
- The `pages.dev` subdomain
- The D1 table name
- The folder name in `online-forms/`

### 1.3 Decide what the dashboard should show

- **Stats cards:** e.g., "Total submissions", "中文 submissions", "Rated 5 stars"
- **Filters:** e.g., language filter, quiz difficulty filter, any radio/checkbox field
- **CSV filename:** e.g., `course-registration-2026-07.csv`

---

## Phase 2: Scaffold the Project

### 2.1 Create folder and Wrangler project

```bash
cd "e:\AI CODING\= DAN PROJECTS\kimi-claw\online-forms"
mkdir {form-slug}
cd {form-slug}

# Create the Pages project on Cloudflare
wrangler pages project create {form-slug} --production-branch main
```

### 2.2 Write wrangler.toml

Copy the template from `online-forms/survey-app/wrangler.toml` and update `name`:

```toml
name = "{form-slug}"
compatibility_date = "2026-04-01"
pages_build_output_dir = "./public"

[[d1_databases]]
binding       = "survey_db"
database_name = "survey-db"
database_id   = "d790d359-323b-4070-9ac0-ee599f692ef1"
```

### 2.3 Create directory structure

```bash
mkdir public
mkdir functions\api
```

Final structure:
```
{form-slug}/
  wrangler.toml
  schema.sql
  public/
    index.html        ← Student-facing form
    dashboard.html    ← Teacher dashboard
    app.js            ← Form submit + language toggle
    styles.css        ← Copy from online-forms/survey-app/public/styles.css
  functions/
    api/
      submit.js       ← POST → INSERT
      list.js         ← GET → SELECT
```

### 2.4 Copy shared CSS

```bash
copy "..\survey-app\public\styles.css" "public\styles.css"
```

The CSS file (`online-forms/survey-app/public/styles.css`) is the canonical shared stylesheet. It includes the teal palette, bilingual toggle rules, form layout, and dashboard styles. **Do not fork it per form** — if you need custom styles, add them in a `<style>` block in the HTML file.

---

## Phase 3: Write the Schema

### 3.1 Create schema.sql

```sql
-- {Form Name} — Anonymous student form.
-- All question columns are nullable. Students may skip any question.

CREATE TABLE IF NOT EXISTS {form_slug} (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    submitted_at    TEXT    NOT NULL DEFAULT (datetime('now')),
    language        TEXT    NOT NULL DEFAULT 'en',

    -- Q1: ...
    q1_field_name   TEXT,
    -- Q2: ...
    q2_field_name   TEXT
    -- ... add one TEXT column per question
);

CREATE INDEX IF NOT EXISTS idx_{form_slug}_submitted_at
    ON {form_slug}(submitted_at DESC);
```

**Rules:**
- Table name = form slug (e.g., `course_registration` → `course_registration`)
- Every question column is `TEXT` (nullable)
- Always include `language TEXT NOT NULL DEFAULT 'en'`
- Index on `submitted_at DESC`

### 3.2 Apply schema to remote D1

```bash
wrangler d1 execute survey-db --remote --file=schema.sql
```

Verify:
```bash
wrangler d1 execute survey-db --remote --command="SELECT name FROM sqlite_master WHERE type='table'"
```

---

## Phase 4: Build the API

### 4.1 Write functions/api/submit.js

Copy the template from `online-forms/survey-app/functions/api/submit.js` and update:

1. **The `allowed` array** — change field names to match your questions:
   ```js
   const allowed = [
       "language",
       "q1_field_name",
       "q2_field_name",
       // ... all question field_names
   ];
   ```

2. **The SQL** — change the table name:
   ```js
   .prepare(`INSERT INTO {form_slug} (${columns.join(", ")}) VALUES (${placeholders})`)
   ```

3. Leave everything else unchanged: JSON parsing, field trimming, 5000-char cap, empty-submission check, language normalization, error handling.

### 4.2 Write functions/api/list.js

Copy the template from `online-forms/survey-app/functions/api/list.js` and update:

1. **The SQL** — change table name and list all columns:
   ```js
   .prepare(`
       SELECT id, submitted_at, language,
              q1_field_name, q2_field_name, ...
       FROM {form_slug}
       ORDER BY submitted_at DESC, id DESC
       LIMIT 1000
   `)
   ```

2. Leave everything else unchanged.

---

## Phase 5: Build the Frontend

### 5.1 Write public/index.html

Copy the template from `online-forms/survey-app/public/index.html` and replace:

1. **`<title>`** — update to your form name (EN + ZH)
2. **`.intro` sections** — update intro text in both languages
3. **Question cards** — replace each `<section class="question">` block:

```html
<section class="question">
    <div class="q-title">
        <span class="q-num">1.</span>
        <span class="en">Can you access the class website without a VPN?</span>
        <span class="zh">你能在不使用 VPN 的情况下访问课程网站吗？</span>
    </div>
    <div class="radios en">
        <label><input type="radio" name="q1_vpn_access" value="yes"> Yes, always</label>
        <label><input type="radio" name="q1_vpn_access" value="sometimes"> Sometimes</label>
        <label><input type="radio" name="q1_vpn_access" value="no"> No</label>
    </div>
    <div class="radios zh">
        <label><input type="radio" name="q1_vpn_access" value="yes"> 可以，每次都行</label>
        <label><input type="radio" name="q1_vpn_access" value="sometimes"> 有时候可以</label>
        <label><input type="radio" name="q1_vpn_access" value="no"> 不行</label>
    </div>
</section>
```

For textarea questions:
```html
<section class="question">
    <div class="q-title">
        <span class="q-num">3.</span>
        <span class="en">What did you think of the class structure?</span>
        <span class="zh">你对课程结构有什么看法？</span>
    </div>
    <textarea name="q3_class_structure" rows="4" maxlength="5000"
        data-placeholder-en="Your thoughts..."
        data-placeholder-zh="你的想法..."></textarea>
</section>
```

**Important rules:**
- Use `<section class="question">` + `<div class="q-title">` (NOT `<fieldset>` + `<legend>`)
- Radio groups: duplicate the `<div class="radios en">` / `<div class="radios zh">` block with the same `name` attribute
- Textareas: set `data-placeholder-en` and `data-placeholder-zh` — the language toggle JS syncs these
- All questions use their exact `field_name` as the `name` attribute

### 5.2 Write public/app.js

Copy `online-forms/survey-app/public/app.js` wholesale. **No changes needed.** It's form-agnostic:
- Reads language from `localStorage`
- Collects all form fields via `new FormData(form)`
- POSTs to `/api/submit`
- Shows bilingual status messages

### 5.3 Write public/dashboard.html

Copy the template from `online-forms/survey-app/public/dashboard.html` and update:

1. **`<title>`** and `.brand` text
2. **`LABELS` object** — map enum values to display labels:
   ```js
   const LABELS = {
       q1_field_name: {
           yes: "Yes, always", no: "No", sometimes: "Sometimes"
       },
       q2_field_name: {
           too_easy: "Too easy", perfect: "Perfect", ...
       }
   };
   ```

3. **`Q_HEADERS` array** — which columns to show and their display names:
   ```js
   const Q_HEADERS = [
       ["submitted_at",      "Submitted"],
       ["language",          "Lang"],
       ["q1_field_name",     "Q1 VPN"],
       ["q2_field_name",     "Q2 Quiz"],
       // ...
   ];
   ```

4. **`TEXT_KEYS` set** — which columns contain free text (for word-wrap styling)

5. **Filter dropdowns** — update `<option>` values to match your enum values

6. **CSV filename** in `downloadCsv()`:
   ```js
   a.download = `{form-slug}-${new Date().toISOString().slice(0,10)}.csv`;
   ```

---

## Phase 6: Local Dev & Test

### 6.1 Start local server

```bash
cd {form-slug}
wrangler pages dev ./public
```

Opens at `http://127.0.0.1:8788`. The local D1 binding is automatic.

### 6.2 Test the form

1. Open `http://127.0.0.1:8788/`
2. Toggle EN → 中文 → EN — verify no text leaks
3. Fill in a few fields, click Submit
4. Verify success message appears
5. Open `http://127.0.0.1:8788/dashboard.html`
6. Verify submitted data appears in table
7. Click "Download CSV" — verify file downloads with BOM, opens in Excel with correct encoding

### 6.3 Test edge cases

- Submit with all fields empty → should show "Please answer at least one question"
- Submit with only language → same error
- Submit with one radio + one textarea → success
- Toggle to 中文 mid-form → textarea placeholder should update

---

## Phase 7: Deploy

```bash
cd {form-slug}
wrangler pages deploy ./public --branch main --project-name {form-slug} --commit-dirty=true
```

The form is now live at `https://{form-slug}.pages.dev/` and also at the deployment-specific URL (e.g., `https://abc123.{form-slug}.pages.dev/`).

### Post-deploy checklist

- [ ] Form loads at production URL
- [ ] Submit a test entry on production
- [ ] Dashboard shows the entry
- [ ] CSV downloads with correct encoding
- [ ] 中文 toggle works on production
- [ ] Share the survey URL with students (not the dashboard URL)

---

## Phase 8: Maintenance

### Adding a new question to an existing form

1. **ALTER TABLE** — add the new column:
   ```bash
   wrangler d1 execute survey-db --remote --command="ALTER TABLE {form_slug} ADD COLUMN q8_new_field TEXT"
   ```

2. **Update submit.js** — add the field to the `allowed` array

3. **Update list.js** — add the column to the SELECT

4. **Update index.html** — add the new question card

5. **Update dashboard.html** — add to `Q_HEADERS`, `TEXT_KEYS`, and `LABELS` if applicable

6. Re-deploy

### Viewing raw data

```bash
# All rows
wrangler d1 execute survey-db --remote --command="SELECT * FROM {form_slug}"

# Count
wrangler d1 execute survey-db --remote --command="SELECT COUNT(*) FROM {form_slug}"

# Filtered
wrangler d1 execute survey-db --remote --command="SELECT * FROM {form_slug} WHERE language='zh'"
```

### Deleting test data

```bash
wrangler d1 execute survey-db --remote --command="DELETE FROM {form_slug} WHERE id=1"
```

---

## Templates Reference

All templates are in `online-forms/survey-app/` (the reference implementation):

| Template | Path | What to change |
|----------|------|----------------|
| wrangler.toml | `online-forms/survey-app/wrangler.toml` | `name` field only |
| Schema | `online-forms/survey-app/schema.sql` | Table name + column list |
| Submit API | `online-forms/survey-app/functions/api/submit.js` | `allowed` array + table name in SQL |
| List API | `online-forms/survey-app/functions/api/list.js` | Table name + column list in SQL |
| Form HTML | `online-forms/survey-app/public/index.html` | Questions, labels, field names |
| Form JS | `online-forms/survey-app/public/app.js` | Copy as-is (no changes) |
| Dashboard | `online-forms/survey-app/public/dashboard.html` | LABELS, Q_HEADERS, filters, CSV filename |
| Styles | `online-forms/survey-app/public/styles.css` | Copy as-is (no changes) |
