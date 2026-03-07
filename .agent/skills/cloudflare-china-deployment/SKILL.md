---
name: cloudflare-china-deployment
description: Battle-tested Cloudflare deployment for China accessibility. Frontend on Pages, backend Workers with custom domain routing. Complete workflow, common pitfalls, DNS conflicts, testing expectations. Based on real production deployment.
allowed-tools: Read, Glob, Grep, Bash
---

# Cloudflare China Deployment

> **Production-tested workflow for deploying to China**
> **Frontend:** Cloudflare Pages | **Backend:** Workers with Routes

---

## ⚠️ CRITICAL: The China Problem

### What Actually Happens in China

| Service | China Accessibility | Why |
|---------|---------------------|-----|
| `*.workers.dev` | ❌ **BLOCKED** | Great Firewall blocks this domain |
| `*.pages.dev` | ❌ **BLOCKED/Unreliable** | Intermittently blocked |
| Custom domain on Cloudflare | ✅ **WORKS** | Not on blocklist, CDN acceleration |
| SiliconFlow API (`*.siliconflow.cn`) | ✅ **WORKS** | Chinese company, local servers |

**Key Insight from Real Testing:**
- Pages sites work fine without custom domain (intermittent access)
- **Workers REQUIRE custom domain** to be accessible from China
- Without custom domain, Worker APIs return connection errors from China

**Never use `*.workers.dev` or `*.pages.dev` for production in China!**

---

## The Correct Architecture

```
User in China (No VPN)
    ↓
https://your-domain.com
    ↓
Cloudflare Edge (China)
    ├→ Frontend (/) → Cloudflare Pages
    └→ Backend (/api/*) → Cloudflare Worker (via Route)
```

**Critical Pattern:**
- **Pages owns the custom domain**
- **Worker uses Routes, NOT Custom Domain**
- Both services share the same domain through routing

---

## Complete Deployment Workflow

> **This is the battle-tested process that WORKS**

### Prerequisites

1. **A domain on Cloudflare** (e.g., `tjaihackathon.org`)
2. **Cloudflare account** with Workers and Pages enabled
3. **Git repository** with your code

### Phase 1: Deploy Worker (Backend)

**Step 1 - Clean wrangler.toml:**

```toml
name = "your-worker-name"
main = "index.js"
compatibility_date = "2024-01-01"

# DO NOT add routes or custom_domain here!
# Routes will be configured via dashboard

[vars]
ENVIRONMENT = "production"
```

**Step 2 - Deploy Worker:**

```bash
cd worker
npx wrangler deploy
```

**Step 3 - Set Secrets:**

```bash
npx wrangler secret put YOUR_API_KEY
# Paste key when prompted
```

✅ **Worker is now live** (but only accessible at `*.workers.dev` - blocked in China)

---

### Phase 2: Deploy Frontend (Pages)

**Step 1 - Update API Configuration:**

```javascript
// app.js or config file
const isDev = window.location.hostname === 'localhost';
const CONFIG = {
    apiBase: isDev 
        ? 'http://localhost:8787/api'  // Local dev
        : 'https://your-domain.com/api',  // Production with custom domain!
};
```

**Step 2 - Deploy to Pages:**

```bash
# From project root
npx wrangler pages deploy . --project-name=your-project-name
```

**When prompted:**
- "Create new project?" → **Yes**
- "Production branch?" → **main**

✅ **Frontend is now live** (at `*.pages.dev`)

---

### Phase 3: Configure Custom Domain

> ⚠️ **CRITICAL: This is where most mistakes happen!**

**DO NOT add custom domain to Worker - only to Pages!**

**Step 1 - Add Custom Domain to Pages:**

1. Go to: https://dash.cloudflare.com/pages
2. Click your project: `your-project-name`
3. Go to: **Custom domains** tab
4. Click: **"Set up a custom domain"**
5. Enter: `subdomain.yourdomain.com` (e.g., `ielts.tjaihackathon.org`)
6. Click: **"Continue"** → **"Activate domain"**

**Wait 2-3 minutes for:**
- DNS to update
- SSL certificate to provision
- Status to show: ✅ **Active** with **SSL enabled**

---

### Phase 4: Configure Worker Route

> **This makes `/api/*` requests go to your Worker**

**Step 1 - Add Worker Route:**

1. Go to: https://dash.cloudflare.com/workers-and-pages  
2. Click your worker: `your-worker-name`
3. Go to: **Settings** → **Domains & Routes**
4. Click: **"Add route"** or **"Add"**
5. **Fill in:**
   - **Zone:** Select your domain (`yourdomain.com`)
   - **Route:** `subdomain.yourdomain.com/api/*`
   - **Worker:** `your-worker-name`
6. Click: **"Add route"** or **"Save"**

✅ **Worker is now accessible through custom domain!**

---

## ⏰ CRITICAL: Wait for DNS Propagation!

> **DO NOT test immediately after completing the setup above!**

**Required waiting period:** 15-20 minutes minimum

**Why this is critical:**
- DNS changes need to propagate globally
- Cloudflare edge servers need to sync configuration
- SSL certificates need to be fully activated
- Worker routes need to be deployed to edge locations

**What happens if you test too early:**
- `ERR_NAME_NOT_RESOLVED` errors
- Connection timeouts
- 404 errors on API calls
- SSL certificate warnings

**Recommended approach:**
1. Complete all setup steps above
2. **Take a 20-minute break** ☕
3. Come back and test
4. If still failing, wait another 10 minutes and retry

**Your first test WILL likely fail** - this is normal! Wait and try again.

---

### Phase 5: Test Without VPN

> **Real-world testing expectations**

**Step 1 - Initial Test (With VPN):**

1. Visit: `https://subdomain.yourdomain.com`
2. Test all features
3. Verify everything works with VPN

**Step 2 - China Test (Without VPN):**

1. **Disconnect VPN**
2. **Wait 5-15 minutes** (first time only - DNS propagation)
3. Visit: `https://subdomain.yourdomain.com`

**Expected Behavior:**
- **First attempt:** Might fail or timeout (DNS not propagated)
- **Second attempt (5-10 min later):** Should load!
- **After that:** Works consistently

**Test Full Flow:**
- ✅ Frontend loads
- ✅ API calls work (`/api/*` endpoints)
- ✅ All features functional

---

## Common Mistakes & How to Fix Them

### ❌ Mistake #1: Adding Custom Domain to Both Pages AND Worker

**What happens:**
```
Error: "Unable to edit this record as it has been configured as read only"
```

**Why:** Worker Custom Domain creates DNS records that conflict with Pages.

**Fix:**
1. Go to: Worker → Settings → Domains & Routes
2. **Delete** the custom domain from Worker
3. Go back to: Pages → Custom domains
4. Try activating domain again - should work now!

**Remember:** Pages owns domain, Worker uses Routes!

---

### ❌ Mistake #2: Adding `routes` to wrangler.toml

**What happens:**
```
Error: "Invalid Routes: your-domain.com/*"
```

**Why:** Custom domains and routes are configured via dashboard, not wrangler.toml.

**Fix:**
Remove any `routes` or `custom_domain` entries from wrangler.toml:

```toml
# ❌ WRONG
routes = [
  { pattern = "domain.com/*", custom_domain = true }
]

# ✅ CORRECT
# (nothing - configure via dashboard)
```

---

### ❌ Mistake #3: Testing Too Soon After Deployment

**What happens:**
- DNS errors (`ERR_NAME_NOT_RESOLVED`)
- Connection timeouts
- 404 errors

**Why:** DNS propagation and edge server sync take 5-15 minutes.

**Fix:**
- **Wait 10-15 minutes** after activating custom domain
- Test multiple times
- First failure is NORMAL - try again in 5 minutes

---

### ❌ Mistake #4: Wrong Route Pattern

**What happens:**
- Frontend loads, but API calls fail (404)

**Why:** Route pattern doesn't match API endpoints.

**Fix:**
Make sure route matches your API path:

```
✅ CORRECT:
Route: subdomain.yourdomain.com/api/*
API calls: https://subdomain.yourdomain.com/api/endpoint

❌ WRONG:
Route: subdomain.yourdomain.com/*  (too broad, conflicts with Pages)
Route: subdomain.yourdomain.com/api  (missing /*, won't match /api/endpoint)
```

---

## Troubleshooting Guide

### Frontend Loads, But API Fails

**Symptoms:**
- Page loads fine
- API requests fail with 404 or network error

**Diagnosis:**
```bash
# Test Worker route directly
curl https://your-domain.com/api/health

# Expected: 200 OK with JSON response
# If 404: Route not configured correctly
```

**Fix:**
1. Check Worker Route is configured: `your-domain.com/api/*`
2. Verify route is under correct zone (domain)
3. Wait 5 minutes and test again (edge sync)

---

### "ERR_HTTP2_PROTOCOL_ERROR" on File Uploads

**Symptoms:**
- Question generation works
- File upload/transcription fails

**Possible Causes:**
1. SiliconFlow API timeout
2. Large file size over HTTP/2

**Fix:**
- **Wait and retry** - often resolves itself after edge sync
- Test with VPN to confirm API works
- Check Worker logs for actual error

---

### Domain Shows "Verifying" Status Forever

**Symptoms:**
- Custom domain stuck on "Verifying" or "Pending"

**Fix:**
1. Check DNS records in domain DNS settings
2. Verify CNAME points to correct target
3. Ensure Proxy (orange cloud) is ENABLED
4. Wait 10-15 minutes more
5. Contact Cloudflare support if >1 hour

---

## Testing Checklist

### Before Announcing to Users

- [ ] **With VPN:**
  - [ ] Frontend loads at custom domain
  - [ ] All pages accessible
  - [ ] All API endpoints work
  - [ ] File uploads work
  - [ ] No console errors

- [ ] **Without VPN (China):**
  - [ ] Frontend loads (may take multiple attempts initially)
  - [ ] Question generation works
  - [ ] Audio recording works
  - [ ] Transcription works
  - [ ] Grading/results work
  - [ ] Test 3-5 full user flows

- [ ] **After 24 hours:**
  - [ ] Retest without VPN
  - [ ] Should be stable and consistent
  - [ ] Check uptime/errors in Cloudflare analytics

---

## Architecture Patterns

### Pattern 1: Static Frontend + API Backend

**Best for:** SPAs, web apps with API

```
your-domain.com → Cloudflare Pages
your-domain.com/api/* → Cloudflare Worker
```

**Example:** IELTS speaking app

---

### Pattern 2: Multiple Subdomains

**Best for:** Multiple apps on one domain

```
app1.yourdomain.com → Pages Project 1
app2.yourdomain.com → Pages Project 2
api.yourdomain.com/v1/* → Worker 1
api.yourdomain.com/v2/* → Worker 2
```

---

### Pattern 3: Same Subdomain, Multiple Workers

**Best for:** Microservices architecture

```
app.yourdomain.com → Pages
app.yourdomain.com/api/auth/* → Auth Worker
app.yourdomain.com/api/data/* → Data Worker
```

---

## Environment Variables & Secrets

### Local Development

**worker/.dev.vars** (git-ignored):
```env
SILICONFLOW_API_KEY=sk-xxxxxxx
DATABASE_URL=postgres://...
```

### Production Secrets

**Option 1 - CLI:**
```bash
cd worker
npx wrangler secret put SILICONFLOW_API_KEY
npx wrangler secret put DATABASE_URL
```

**Option 2 - Dashboard:**
1. Worker → Settings → Variables
2. Click "Add variable"
3. Select "Encrypt" for secrets
4. Save

**Verify secrets:**
```bash
npx wrangler secret list
```

---

## GitHub Actions (Optional)

### Auto-Deploy Backend

**.github/workflows/deploy-worker.yml:**

```yaml
name: Deploy Worker

on:
  push:
    branches: [main]
    paths: ['worker/**']

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Deploy to Cloudflare Workers
        uses: cloudflare/wrangler-action@v3
        with:
          apiToken: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          accountId: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
          workingDirectory: worker
          secrets: |
            SILICONFLOW_API_KEY
        env:
          SILICONFLOW_API_KEY: ${{ secrets.SILICONFLOW_API_KEY }}
```

### Auto-Deploy Frontend

**.github/workflows/deploy-pages.yml:**

```yaml
name: Deploy Pages

on:
  push:
    branches: [main]
    paths-ignore: ['worker/**']

jobs:
  deploy:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      deployments: write
    steps:
      - uses: actions/checkout@v4
      
      - name: Deploy to Cloudflare Pages
        uses: cloudflare/wrangler-action@v3
        with:
          apiToken: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          accountId: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
          command: pages deploy . --project-name=your-project
```

---

## Cost Considerations

| Service | Free Tier | Typical App Cost |
|---------|-----------|------------------|
| Cloudflare Workers | 100,000 requests/day | Free (most apps) |
| Cloudflare Pages | Unlimited static hosting | Free |
| Custom Domain | N/A | $10-15/year |
| GitHub Actions | 2,000 minutes/month | Free |

**Total:** ~$10-15/year (domain only!)

---

## Quick Reference

### Deploy Commands

```bash
# Backend
cd worker
npx wrangler deploy

# Frontend  
npx wrangler pages deploy . --project-name=your-project

# Secrets
npx wrangler secret put SECRET_NAME
npx wrangler secret list
```

### Useful URLs

- **Dashboard:** https://dash.cloudflare.com
- **Workers:** https://dash.cloudflare.com/workers-and-pages
- **Pages:** https://dash.cloudflare.com/pages
- **DNS:** https://dash.cloudflare.com/dns
- **Analytics:** https://dash.cloudflare.com/analytics

---

## Real-World Deployment Timeline

**Based on actual production deployment:**

- **00:00** - Deploy Worker → 2 minutes
- **00:02** - Deploy Pages → 3 minutes
- **00:05** - Add custom domain to Pages → 2 minutes
- **00:07** - Add Worker route → 1 minute
- **00:08** - First test with VPN → ✅ Works
- **00:10** - First test without VPN → ❌ Fails (DNS not propagated)
- **00:15** - Second test without VPN → ❌ Fails (edge still syncing)
- **00:20** - Third test without VPN → ✅ **WORKS!**
- **00:25** - Full user flow test → ✅ Everything works

**Total time to production:** ~25 minutes (including DNS propagation)

---

> **Key Takeaway:** Pages work fine without custom domain (intermittent). Workers REQUIRE custom domain for China accessibility. Use Pages Custom Domain + Worker Routes pattern. Allow 10-15 minutes for DNS propagation. Test multiple times!


