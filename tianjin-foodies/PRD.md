# PRD — Tianjin Foodies "Best Of" Restaurant Rankings

**Status:** Draft v0.3 · **Owner:** QQ (admin) · **Date:** 2026-08-23
**Stack:** Cloudflare Pages (static UI) + Cloudflare Workers (API) + Cloudflare KV (data)

**Changelog v0.3:** vote scale locked to **1–5 in 0.5 increments** (9 options); comments are **collapsed by default** with a caret toggle; **admin identified by PIN** (not a token field) with full admin capabilities; **DeepSeek AI integration removed from v1** (future feature); seed categories locked to **burgers, pizza, hotpot**; PRD made verbose with code snippets.

---

## 1. Goal

A shareable, ranked list of the group's favorite restaurants per food category. Members add a restaurant **manually or by pasting a Dianping share card**; the system parses it into structured fields; **anyone can edit an entry, add a comment, and vote 1–5 (0.5 steps)**; the list is **auto-ranked by average vote** and persists across reloads. An **admin PIN** unlocks moderation tools (delete comments, reset votes, delete entries, manage categories).

**Non-goals (v1):** user accounts/login, photos, WeChat bot integration, DeepSeek AI parsing, anti-abuse beyond basics.

---

## 2. Architecture

```
┌──────────────────────────────────────────────────────────┐
│  Cloudflare Pages (static HTML/CSS/JS)                    │
│  index.html  → category cards                             │
│  category.html?c=burgers  → add form + ranked list        │
│     (reused for ALL categories — see §4)                  │
│  admin.html  → manage categories/entries (PIN-gated)      │
└───────────────────────────┬──────────────────────────────┘
                            │ fetch() — CORS restricted to own origin
┌───────────────────────────▼──────────────────────────────┐
│  Cloudflare Worker (single, bound to Pages)               │
│  /api/categories          GET  → list of categories       │
│  /api/restaurants         GET  → ranked list for a cat    │
│  /api/restaurants         POST → add entry (paste/manual) │
│  /api/restaurants/:id     PUT  → edit entry fields        │
│  /api/restaurants/:id/vote   POST → cast 1–5 vote         │
│  /api/restaurants/:id/comment POST → add comment          │
│  /api/restaurants/:id     DELETE → admin only (PIN)       │
│  /api/restaurants/:id/comment/:cid DELETE → admin (PIN)   │
│  /api/restaurants/:id/votes DELETE → admin (PIN)          │
│  /api/admin/category      POST/DELETE → admin only (PIN)  │
│                                                           │
│  Parse pipeline: regex only (no AI in v1)                 │
│  ADMIN_PIN: Cloudflare Secret (NEVER in client)           │
└───────────────────────────┬──────────────────────────────┘
                            │
┌───────────────────────────▼──────────────────────────────┐
│  Cloudflare KV                                            │
│  keys: "cats"                → category registry (JSON)   │
│        "cat:{slug}"          → { meta, list: [entries] }  │
└───────────────────────────────────────────────────────────┘
```

**Why a Worker, not pure static:** browsers cannot write files on a server. All writes (add, edit, vote, comment, admin) go through the Worker, which owns the JSON in KV and holds the admin PIN.

---

## 3. Data Model

### 3.1 Category registry — KV key `cats`

```json
{
  "burgers": {
    "slug": "burgers",
    "name": "Burgers 汉堡",
    "nameZh": "汉堡",
    "icon": "🍔",
    "description": "Best burgers in Tianjin",
    "createdBy": "admin",
    "createdAt": "2026-08-23T00:00:00Z",
    "lastActivityBy": "Alice",
    "lastActivityAt": "2026-08-23T14:30:00Z"
  }
}
```

Order of categories = insertion order of this object. `lastActivityBy/At` powers the "Recent activity by…" banner on the index.

### 3.2 Category list — KV key `cat:{slug}`

```json
{
  "meta": { "slug": "burgers", "name": "Burgers 汉堡", "createdAt": "…" },
  "list": [
    {
      "id": "e1a2b3c4",
      "name": "炸酱不败(奥城店)",
      "rating": 4.6,
      "price": "¥52/人",
      "subCategory": "韩式料理",
      "area": "时代奥城",
      "address": "宾水西道奥城商业广场C7栋107室",
      "url": "https://m.dianping.com/shopinfo/H8GF01om1sUp3FxU?...",
      "dishes": "炸酱面, 冷面",
      "note": "",
      "addedBy": "Bob",
      "createdAt": "2026-08-23T10:00:00Z",
      "lastEditedBy": "Carol",
      "lastEditedAt": "2026-08-23T12:00:00Z",
      "votes": [ { "by": "Alice", "score": 4.5, "at": "…" } ],
      "comments": [ { "id": "c1", "by": "Carol", "text": "必点炸酱面", "at": "…" } ]
    }
  ]
}
```

**Ranking is computed, not stored.** Display order = `avg(votes.score)` descending; entries with **no votes sink to the bottom** (order among them = newest first). No `rank` field anywhere.

---

## 4. Pages vs Categories — one template, not 15 files

**Decision: a single `category.html?c=burgers` template, not 15 static files.**

Why:
- The admin can create a new category **instantly** (just writes KV). 15 static files would require a new file + **redeploy of Pages** for each category — admin "create page" becomes impossible without a build step.
- One template = one place to maintain the form, list, voting, and comment logic.

The 3-category seed (burgers, pizza, hotpot) still holds: index.html shows a card per category; each card opens the same template with its slug. Users can bookmark `category.html?c=burgers` if they want a "dedicated page."

---

## 5. User Flows

### 5.1 Add a restaurant — two paths

**Path A — paste a Dianping share card:**
1. User opens `category.html?c={cat}` → add form at top.
2. User pastes the Dianping share text (the whole clipboard block, incl. URL).
3. **Client-side regex parse** (instant, free) extracts:
   - `【name】` → name
   - `★` count / `4.6` → rating
   - `¥52/人` → price
   - line matching known cuisine words → subCategory
   - `m.dianping.com/shopinfo/…` or `www.dianping.com/shop/…` → url
   - remaining text → address/area (best-effort)
4. Parsed fields fill the form (editable). Fields missing/ambiguous are left blank.
5. User enters their **name** (required) + optional note → Save.
6. `POST /api/restaurants` → Worker validates → appends to `cat:{slug}` → returns updated list.
7. Page reloads → new entry appears at the **bottom** (no votes yet) with a "NEW" badge.

**Path B — manual entry:**
- Same form, user types name/price/area/address/url directly. No paste needed. All fields editable before save.

### 5.2 Vote

1. Each entry row shows a **dropdown: 1–5 in 0.5 increments** (1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5) + a "Vote" button.
2. User picks a score, enters their **name** (required), clicks Vote.
3. `POST /api/restaurants/:id/vote` with `{ score, by }`.
4. Worker validates score ∈ {1,1.5,…,5}, name non-empty → appends to `votes[]` → returns updated entry.
5. **Same name re-votes = update their existing vote** (not a duplicate) — keeps averages honest.
6. List **re-sorts immediately** by new average; unvoted entries stay at the bottom.

### 5.3 Comment

1. Each entry has a **collapsed comment section** by default. A caret (▸/▾) toggles it open.
2. Inside: a text box (max 300 chars) + **name** (required) → Add.
3. `POST /api/restaurants/:id/comment` → appends to `comments[]`.
4. Comments render under the entry (newest first), each with author + timestamp.
5. Collapsed state shows a count badge, e.g. "💬 3".

### 5.4 Edit an entry

1. Anyone clicks "Edit" on an entry → fields become editable → enters their **name** → Save.
2. `PUT /api/restaurants/:id` → Worker validates → updates fields → logs `lastEditedBy`/`lastEditedAt` on the entry.
3. Edit history is not versioned in v1 (last-write-wins).

### 5.5 Browse

- Ranked list: # / name / avg score (★) + vote count / price / area / note / addedBy / link (opens Dianping in new tab).
- **Dynamic re-sort:** after any vote, the list re-orders by average; entries with no votes at the bottom.
- Column headers sortable (client-side); category name + count in header.
- Mobile: stacked cards instead of a table.

---

## 6. Parse Logic — regex only (no AI in v1)

### 6.1 Regex rules (client-side, synchronous)

```javascript
const RE = {
  name:    /【([^】]+)】/,
  rating:  /★+?\s*([\d.]+)/,
  price:   /¥\s*([\d.]+)\s*\/\s*人/,
  shopIdM: /m\.dianping\.com\/shopinfo\/([A-Za-z0-9]+)/,
  shopIdW: /www\.dianping\.com\/shop\/(\d+)/
};

function parseDianping(text) {
  const out = { name:'', rating:'', price:'', subCategory:'', area:'', address:'', url:'' };
  const m1 = text.match(RE.name);    if (m1) out.name = m1[1].trim();
  const m2 = text.match(RE.rating);  if (m2) out.rating = m2[1];
  const m3 = text.match(RE.price);   if (m3) out.price = '¥' + m3[1] + '/人';
  const m4 = text.match(RE.shopIdM); if (m4) out.url = 'https://www.dianping.com/shop/' + m4[1];
  const m5 = text.match(RE.shopIdW); if (m5) out.url = 'https://www.dianping.com/shop/' + m5[1];
  // subCategory: keyword match against known cuisine list
  const cuisines = ['汉堡','烤鸭','火锅','披萨','烧烤','拉面','韩式','日式','川菜','粤菜','咖啡','甜点'];
  for (const c of cuisines) if (text.includes(c)) { out.subCategory = c; break; }
  // address: best remaining line after removing known fields
  const lines = text.split('\n').map(s=>s.trim()).filter(Boolean);
  out.address = lines.find(l => !RE.name.test(l) && !RE.rating.test(l) && !RE.price.test(l) && !l.includes('dianping.com')) || '';
  return out;
}
```

**All regex output is editable** — user confirms before save, so regex mistakes are non-fatal.

---

## 7. Admin — PIN-gated capabilities

### 7.1 How admin auth works

- The admin opens `admin.html` and enters a **PIN** (4–6 digits).
- The PIN is sent as `X-Admin-Pin` header on every admin API call.
- The Worker compares it against the `ADMIN_PIN` Cloudflare Secret using `crypto.timingSafeEqual`.
- The PIN is stored in `sessionStorage` for the session only — never in localStorage, never in the URL.

```javascript
// Worker — admin check
function isAdmin(request, env) {
  const pin = request.headers.get('X-Admin-Pin') || '';
  const expected = env.ADMIN_PIN || '';
  if (pin.length !== expected.length) return false;
  return crypto.subtle.timingSafeEqual(
    new TextEncoder().encode(pin),
    new TextEncoder().encode(expected)
  );
}
```

### 7.2 Admin capabilities (v1)

| Action | Endpoint | Notes |
|---|---|---|
| **Create category** | `POST /api/admin/category` | name (bilingual), slug (auto from English/translit), icon emoji, description → writes `cats` entry → card appears on index instantly |
| **Delete category** | `DELETE /api/admin/category` | removes `cats` entry + `cat:{slug}` KV key (confirm dialog) |
| **Edit any entry** | `PUT /api/restaurants/:id` | correct address/rating/subCategory — same as user edit but no name prompt |
| **Delete any entry** | `DELETE /api/restaurants/:id` | e.g. spam/duplicates |
| **Delete any comment** | `DELETE /api/restaurants/:id/comment/:cid` | spam moderation |
| **Reset votes** | `DELETE /api/restaurants/:id/votes` | clears `votes[]` on an entry |
| **Reset all votes in category** | `DELETE /api/admin/category/:slug/votes` | clears all votes in a category |

**Future:** moderation queue (approve before publish), merge duplicates, import/export CSV, rename slugs, vote history view.

---

## 8. Concurrency, Security, Rate Limits

| Concern | Design |
|---|---|
| Concurrent writes | KV is last-write-wins. For a small group, read-modify-write in the Worker is acceptable; add an optimistic `version` field on `cat:{slug}` later if collisions appear. |
| Admin PIN | Cloudflare Secret; `crypto.subtle.timingSafeEqual` comparison; rate-limited (5 attempts/min/IP). |
| CORS | Worker allows only the Pages origin. |
| XSS | All user strings (name, note, dishes, comments) rendered with `textContent` / escaped — never `innerHTML`. |
| Abuse | Per-IP rate limit on POST (add/vote/comment). Note: Chinese mobile users share NAT IPs, so keep limits generous (e.g. 20 actions/hour/IP). Name is self-reported, not identity — accepted limitation in v1. |
| Input caps | name ≤ 60 chars, note ≤ 200, comment ≤ 300, paste ≤ 2000 chars. |
| Vote integrity | One vote per name per entry (re-vote updates). No device fingerprinting in v1. |

---

## 9. Risks & Known Limitations

1. **China access:** Cloudflare Pages is acceptable per owner direction. No ICP备案 needed for v1.
2. **KV consistency:** eventual; a fresh add/vote may take a moment to appear globally. Fine at this scale.
3. **No real accounts:** anyone with the link can add/edit/vote/comment as anyone else. Accepted for a private group; a WeChat-OAuth layer is a future option (needs a mini-program or OAuth domain).
4. **Vote gaming:** a user can vote as different names to skew averages. Accepted for a private group; future option = require WeChat nickname via OAuth.
5. **Admin PIN brute-force:** mitigated by rate limiting + timing-safe comparison. PIN should be 6 digits.

---

## 10. MVP Checklist (v1 scope)

- [ ] Cloudflare Pages project + Worker binding + KV namespace + 1 secret (ADMIN_PIN)
- [ ] Worker routes: categories GET · restaurants GET/POST · edit PUT · vote POST · comment POST · admin endpoints (PIN-gated)
- [ ] Regex parser + editable form preview (paste path) + manual entry path
- [ ] Ranked list computed from vote averages; unvoted at bottom; "NEW" badge
- [ ] Vote dropdown (1–5, 0.5 steps) + name prompt + same-name re-vote update
- [ ] Per-entry comments (collapsed by default, caret toggle, count badge, 300-char limit)
- [ ] Edit entry flow (name required, last-write-wins)
- [ ] Admin PIN gate + all admin endpoints
- [ ] index.html category cards + category.html?c= template + admin.html
- [ ] Basic rate limiting + input caps + XSS-safe rendering
- [ ] Seed data: 3 categories (Burgers, Pizza, Hotpot) with 3–4 entries each

## 11. Future Features (not in v1)

- **DeepSeek AI parsing** — fallback when regex fails to extract fields from a messy paste. Server-side only, key in Cloudflare Secret.
- **WeChat OAuth** — real identity for votes/comments.
- **Moderation queue** — new entries require admin approval before going live.
- **Import/export CSV** — bulk add or backup.
- **Vote history view** — see who voted what over time.

## 12. Seed Categories (locked)

| Slug | Name | Icon |
|---|---|---|
| `burgers` | Burgers 汉堡 | 🍔 |
| `pizza` | Pizza 披萨 | 🍕 |
| `hotpot` | Hotpot 火锅 | 🍲 |
