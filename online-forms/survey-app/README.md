# AI Coding Class — Student Feedback Survey

Anonymous survey for students to give feedback on the AI Coding class. Hosted on Cloudflare Pages, data stored in Cloudflare D1 (SQLite at the edge). Completely free tier.

## What's here

| Path | Purpose |
|---|---|
| `schema.sql` | D1 table schema (`submissions` table, 7 question columns, all optional) |
| `wrangler.toml` | Cloudflare Pages + D1 binding config |
| `public/index.html` | Student-facing survey form (EN / 中文 toggle) |
| `public/dashboard.html` | Teacher dashboard — table view + CSV export |
| `public/styles.css` | Shared teal-accent styling |
| `public/app.js` | Language toggle + submit handler |
| `functions/api/submit.js` | POST endpoint → INSERT row |
| `functions/api/list.js` | GET endpoint → SELECT all rows |

## Infrastructure already provisioned

- Cloudflare account: `dan.chung.tj@gmail.com`
- D1 database `survey-db` in region WNAM
  - database_id: `d790d359-323b-4070-9ac0-ee599f692ef1`
  - binding name in Worker/Functions: `survey_db`

## Run locally

```powershell
cd "e:\AI CODING\= DAN PROJECTS\kimi-claw\online-forms\survey-app"
npx wrangler pages dev ./public
```

Then open:
- Survey: http://localhost:8788/
- Dashboard: http://localhost:8788/dashboard

Local dev uses a separate local D1 instance, so your remote data won't be affected.

## Apply schema to remote D1 (one-time, already done)

```powershell
wrangler d1 execute survey-db --remote --file=schema.sql
```

## Deploy to Cloudflare Pages

Two options:

### Option A — Connect to Git (recommended for auto-deploy on every push)

1. Push this folder to a GitHub repo.
2. Cloudflare dashboard → Workers & Pages → Create application → Pages → Connect to Git.
3. Build settings: leave build command empty, output directory = `public`.
4. Deploy. Every `git push` auto-rebuilds.

### Option B — Direct deploy via Wrangler

```powershell
npx wrangler pages deploy ./public --project-name=ai-coding-survey
```

## Free-tier limits (you're nowhere near these)

- Pages: unlimited bandwidth, unlimited static requests
- Pages Functions: 100,000 requests/day
- D1: 5 GB storage, 5 million row reads/day, 100,000 row writes/day
- D1 row limit per database: 10 GB / 50,000 databases per account

## Anonymity guarantees

- No IP, user-agent, or cookie is ever read or stored.
- Form fields are all optional — students can submit a partial response.
- The dashboard fetches via server-side Pages Function only — never exposes any token.

## CSV export

The dashboard's "Download CSV" button produces a UTF-8 BOM CSV that opens correctly in Excel. It includes all current submissions with all columns.

## Future: Chromium extension

The `/api/list` endpoint returns clean JSON shaped for an MV3 extension to fetch and use with `chrome.scripting.executeScript({ world: "MAIN" })` for auto-filling webpage forms.