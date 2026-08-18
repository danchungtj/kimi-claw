# School Online Forms — PRD

**Version:** 1.0
**Date:** 2026-07-08
**Author:** Daniel Chung, TEHS Head Counselor
**Stack:** Cloudflare Pages + Pages Functions + D1 (SQLite at the edge)

---

## 1. Problem Statement

TEHS needs a frictionless way to collect structured data from students (and eventually parents/staff) without:
- Paid survey platforms (Google Forms is blocked in China; SurveyMonkey costs money)
- Login/auth overhead — surveys must be accessible behind the GFW
- Storing PII — names, emails, IPs must never touch the database
- Infrastructure overhead — no servers, no databases to maintain

**Core insight:** Cloudflare Pages (free unlimited bandwidth) + D1 (free 5 GB / 5M reads/day / 100k writes/day) provides everything needed at $0 for TEHS-scale traffic (~26 students/cohort, a few dozen forms/year).

---

## 2. Current Purpose (Phase 1 — Built)

### 2.1 AI Coding Class Student Feedback Survey

A bilingual (EN/中文) anonymous survey for ~26 students to give feedback on their AI coding class.

**Features delivered:**
- 7-question survey with radio buttons and free-text fields
- EN | 中文 language toggle (CSS-driven, no i18n library)
- Every question optional — no required fields
- Zero PII collected: no name, email, IP, user-agent, or cookie stored
- Dashboard with stats, text/language/Q2/Q6 filters, auto-refresh (30s), CSV export with UTF-8 BOM
- Deployed to `https://ai-coding-survey.pages.dev`

**Architecture reference (working, in repo):**
```
online-forms/survey-app/
  wrangler.toml          → Pages config + D1 binding
  schema.sql             → D1 table definition
  public/
    index.html           → Student-facing form (bilingual)
    dashboard.html       → Teacher dashboard (table + filters + CSV)
    app.js               → Form submit + language toggle
    styles.css           → Shared CSS (teal palette, matches research.css)
  functions/
    api/submit.js        → POST handler → INSERT into D1
    api/list.js          → GET handler → SELECT * FROM D1, returns JSON
```

---

## 3. Future Purpose (Phase 2+ — Platform Vision)

The same D1 + Pages pattern generalizes to any school form. Instead of building one-off forms each time, the platform should support **form-as-configuration**: define a form in a JSON file, and the tooling generates the HTML, API, and schema.

### 3.1 Forms we will build

| Form | Audience | Field types | Priority |
|------|----------|-------------|----------|
| AI Coding feedback (done) | ~26 students | radio, textarea | P0 |
| Course registration | ~26 students | checkbox (multi-select), radio, text | P1 |
| Parent satisfaction survey | ~30 parents | Likert 1-5, textarea | P1 |
| Event RSVP | students + parents | radio (yes/no), text | P2 |
| Teacher evaluation (end-of-semester) | ~26 students | Likert matrix, textarea | P2 |
| IB Extended Essay topic preference | ~10 students | radio, textarea | P2 |
| Chromium MV3 autofill extension | browser | fetch JSON → fill webpage forms | P3 |

### 3.2 Reusable components to extract

Every new form needs the same building blocks. Phase 2 should produce:

1. **JSON form definition schema** — a single `.json` file that describes:
   - Form title (EN + ZH)
   - All questions: type, field name, options (for radio/checkbox/dropdown), bilingual labels
   - Dashboard filters (which fields get dropdown filters)
   - Stats cards (which queries to count)

2. **CLI generator** — `scripts/generate-form.py` that reads `form-definition.json` and outputs:
   - `schema.sql` (CREATE TABLE statement)
   - `functions/api/submit.js` (INSERT handler with field whitelist)
   - `functions/api/list.js` (SELECT handler)
   - `public/index.html` (bilingual form scaffold)
   - `public/dashboard.html` (table + filters + CSV scaffold)

3. **Shared dashboard** — one dashboard page that reads a form-definition at load time and renders any form's data. No per-form dashboard HTML.

4. **Shared CSS** — `/online-forms/shared/styles.css` used by all form projects.

5. **Rate limiting** — optional Turnstile or simple token-bucket in Pages Functions for public-facing forms.

---

## 4. D1 Database Architecture

### 4.1 Database

**Single D1 database (`survey-db`)** with one table per form.

```
Cloudflare Account: dan.chung.tj@gmail.com
Account ID:         6ab60985640a8d770b9f99d0f551232e
D1 Database Name:   survey-db
Database ID:        d790d359-323b-4070-9ac0-ee599f692ef1
Region:             WNAM
```

### 4.2 Table-per-form pattern

Every form gets its own table. Schema conventions:

```sql
CREATE TABLE IF NOT EXISTS {form_slug} (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    submitted_at    TEXT    NOT NULL DEFAULT (datetime('now')),
    language        TEXT    NOT NULL DEFAULT 'en',  -- 'en' | 'zh'

    -- Question columns: all nullable. Students may skip any question.
    q1_field_name   TEXT,     -- radio/checkbox: stored as snake_case value
    q2_field_name   TEXT,     -- text/textarea: raw text, capped at 5000 chars
    q3_field_name   TEXT,     -- checkbox multi-select: JSON array as text
    -- ... one column per question
);

CREATE INDEX IF NOT EXISTS idx_{form_slug}_submitted_at
    ON {form_slug}(submitted_at DESC);
```

**Design rules:**
- No foreign keys, no joins — each form is self-contained
- All question columns are `TEXT` (nullable) — D1 SQLite, keep it simple
- `language` column always present for bilingual forms
- No `CHECK` constraints on question columns — validation lives in the API layer
- Index on `submitted_at DESC` only — D1 queries are fast enough without per-column indexes at TEHS scale
- Max 1000 rows returned by `list` endpoint (teacher-facing, not public)

### 4.3 Current table (AI Coding Survey)

```sql
CREATE TABLE submissions (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    submitted_at        TEXT NOT NULL DEFAULT (datetime('now')),
    language            TEXT NOT NULL DEFAULT 'en',
    q1_vpn_access       TEXT,
    q2_quiz_difficulty  TEXT,
    q3_class_structure  TEXT,
    q4_teaching_pages   TEXT,
    q5_trae_training    TEXT,
    q6_lecture_vs_doing TEXT,
    q7_suggestions_for_dan TEXT
);
```

### 4.4 What we NEVER store

- IP address
- User-Agent string
- Cookies or session IDs
- Timestamps beyond submission time
- Email or name (even if a field asks for it — the API strips it)
- Any HTTP header that could identify the user

**Enforcement:** The `submit.js` Pages Function uses a whitelist — only explicitly listed column names are accepted. Everything else is discarded silently.

---

## 5. API Design (Pages Functions)

### 5.1 Endpoints (per form project)

| Method | Path | Purpose | Auth |
|--------|------|---------|------|
| POST | `/api/submit` | Insert one anonymous row | None (rate-limit later) |
| GET | `/api/list` | Return all rows as JSON (newest first, max 1000) | None (dashboard is semi-private via obscure URL) |

### 5.2 POST /api/submit contract

**Request:**
```json
{
  "language": "en",
  "q1_field_name": "yes",
  "q3_text_field": "Some free text answer..."
}
```

**Rules:**
- `language` is always sent (determined client-side from toggle state)
- Only whitelisted fields are accepted; unknown keys are silently dropped
- Each string value is trimmed and capped at 5000 characters
- At least one question field must be non-empty (besides `language`)
- `language` is normalized to `"en"` or `"zh"` only

**Response (success):**
```json
{ "ok": true, "id": 42 }
```

**Response (error):**
```json
{ "error": "Please answer at least one question." }
```

### 5.3 GET /api/list contract

**Response:**
```json
{
  "submissions": [
    {
      "id": 1,
      "submitted_at": "2026-07-08 14:20:00",
      "language": "en",
      "q1_field_name": "yes",
      ...
    }
  ]
}
```

- No pagination (TEHS scale — max a few hundred rows total)
- `Cache-Control: no-store` so dashboard always gets fresh data
- All columns returned — dashboard decides which to display

---

## 6. JSON Form Definition Schema (Phase 2)

The form definition is the single source of truth from which everything is generated.

```json
{
  "form_slug": "ai-coding-feedback",
  "title": {
    "en": "AI Coding Class — Student Feedback",
    "zh": "AI 编程课 — 学生反馈问卷"
  },
  "intro": {
    "en": "Help me improve the class. Takes about 10 minutes. All questions optional.",
    "zh": "帮我把课教得更好。大约需要 10 分钟。所有问题都可跳过。"
  },
  "questions": [
    {
      "id": "q1",
      "field_name": "vpn_access",
      "type": "radio",
      "label": {
        "en": "Can you access the class website without a VPN?",
        "zh": "你能在不使用 VPN 的情况下访问课程网站吗？"
      },
      "options": [
        { "value": "yes", "label_en": "Yes, always", "label_zh": "可以，每次都行" },
        { "value": "sometimes", "label_en": "Sometimes", "label_zh": "有时候可以" },
        { "value": "no", "label_en": "No, always need VPN", "label_zh": "不行，每次都要 VPN" }
      ]
    },
    {
      "id": "q3",
      "field_name": "class_structure",
      "type": "textarea",
      "max_length": 5000,
      "label": {
        "en": "What did you think of the class structure? How would you change it?",
        "zh": "你对课程结构有什么看法？你会怎么调整？"
      },
      "placeholder": {
        "en": "Your thoughts...",
        "zh": "你的想法..."
      }
    }
  ],
  "dashboard": {
    "stats": [
      { "label_en": "Total", "label_zh": "总计", "query": "COUNT(*)" },
      { "label_en": "Using VPN", "label_zh": "使用 VPN", "query": "COUNT(*) WHERE q1_vpn_access = 'no'" }
    ],
    "filters": [
      { "field": "q2_quiz_difficulty", "label_en": "Quiz difficulty", "options_from": "q2" },
      { "field": "language", "label_en": "Language", "options_from": "language" }
    ],
    "csv_filename": "ai-coding-feedback"
  }
}
```

**Generator reads this JSON and produces:**
1. `schema.sql` — `CREATE TABLE` with columns matching `field_name` values
2. `functions/api/submit.js` — whitelist built from `field_name` array
3. `functions/api/list.js` — SELECT columns built from `field_name` array
4. `public/index.html` — form with bilingual labels, placeholders, radio groups
5. `public/dashboard.html` — stats cards, filters, CSV export mapped to `dashboard` config

---

## 7. Dan's Preferences (Codified)

### JSON structure
- **Flat rows, no nesting** — each submission is one row, one object. Dashboard reads it straight.
- **snake_case field names** — `q1_vpn_access`, not `q1VpnAccess` or `Q1_Vpn_Access`
- **Enum values also snake_case** — `too_easy`, `a_bit_hard`, `more_lectures`
- **Bilingual labels in the JSON definition**, not inline in HTML

### D1
- **One database, many tables** — not one database per form. Simpler wrangler config.
- **All TEXT columns** — D1 is SQLite. Don't overthink types. TEXT works for everything.
- **No ORM** — raw SQL via `env.survey_db.prepare().bind().run()`. Readable, portable, zero deps.
- **Schema applied via `wrangler d1 execute --remote --file=schema.sql`** — always remote-first for production.

### Dashboard
- **Teal accent bar on stat cards** — matches `research.css` signature style (5px left border + gradient bg + shadow)
- **CSV with UTF-8 BOM** — so Excel opens Chinese text correctly without manual encoding selection
- **Auto-refresh every 30 seconds** — teacher leaves dashboard open during class, sees live results
- **No login wall** — dashboard URL is "security through obscurity" (not publicized). For TEHS internal use, a password gate is overkill.

### Bilingual
- **CSS-driven toggle**, no i18n library — `data-lang` attribute on `<body>`, all `.en`/`.zh` hidden by default, active language shown via `!important` overrides
- **Persist language choice** in `localStorage` so returning students see their last language
- **Textarea placeholders also bilingual** — stored in `data-placeholder-en` / `data-placeholder-zh` attributes, synced via JS

### Deployment
- **No CDNs** — all CSS/JS inline or local files (consistent with kimi-claw AGENTS.md rule)
- **No build step** — vanilla HTML/CSS/JS. Wrangler serves `./public` directly.
- **Deploy via `wrangler pages deploy`** — no GitHub CI needed for these small projects

---

## 8. Wrangler CLI Quick Reference

```bash
# Authenticate (done once)
set CLOUDFLARE_API_TOKEN=xxx

# Create a new form project
mkdir my-form && cd my-form
wrangler pages project create my-form --production-branch main

# Init wrangler.toml (copy from template, update D1 binding)

# Apply schema to remote D1
wrangler d1 execute survey-db --remote --file=schema.sql

# Local dev (includes D1 binding)
wrangler pages dev ./public

# Deploy
wrangler pages deploy ./public --branch main --project-name my-form --commit-dirty=true
```

---

## 9. Phase 3: Chromium MV3 Autofill Extension

**Goal:** A Chrome/Edge extension that:
1. Fetches a JSON array of submissions from `/api/list` (or a filtered endpoint)
2. Reads a target webpage form's field names
3. Maps survey fields to webpage fields (via a mapping config)
4. Fills and submits the webpage form

**Use case:** Student submits course preferences via survey → Dan opens the school's internal registration page → extension fetches survey data → one-click fills the registration form.

**Architecture (planned):**
- MV3 service worker fetches from Pages API
- Content script injects into target page
- Popup UI: dropdown to select which submission to autofill
- Field mapping stored in extension storage (per-domain config)

**Not started.** This is Phase 3. Get Phase 1-2 stable first.

---

## 10. File Map

```
kimi-claw/
  online-forms/                ← Platform docs (this file + workflow)
    prd.md                     ← This document
    workflow.md                ← Step-by-step workflow for creating new forms
    form-definition.schema.json ← JSON Schema for form definitions (Phase 2)

  survey-app/                  ← First deployed form (Phase 1 — reference implementation)
    wrangler.toml
    schema.sql
    public/
    functions/api/

  alumni-survey/               ← Second deployed form (Alumni Spotlight Survey)
    wrangler.toml
    schema.sql
    public/
    functions/api/

  skills/
    school-online-forms/       ← Skill definition
      SKILL.md

  scripts/
    generate-form.py           ← Form generator from JSON definition (Phase 2)
```
