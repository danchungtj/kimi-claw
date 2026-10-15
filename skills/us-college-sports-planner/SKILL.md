---
name: "us-college-sports-planner"
description: "Builds US college plan sections including application systems (Common App/UC), ED/EA/RD strategy, SAT/IELTS policies, CSS Profile financial aid, and NCAA sports scholarship research (D1/D2/D3 divisions, UTR ratings, coach contacts, recruiting rules). Invoke when student targets US universities or needs athletic scholarship analysis."
---

# US College & Sports Scholarship Planner

## Purpose

This skill handles two specialized areas that the general `college-plan-builder` skill does not cover in depth:

1. **US-specific application logistics** — Common App, UC system, CSU, ApplyTexas, institutional apps; ED/EA/RD/RA strategy; SAT/ACT optional policies; IELTS waiver verification; CSS Profile for international financial aid
2. **NCAA sports scholarship research** — Division classification (D1/D2/D3), conference identification, head coach verification, UTR rating requirements, recruiting timeline, scholarship rules (equivalency vs headcount, House v. NCAA settlement, roster limits), and a mandatory link/email audit

## When to Invoke

- User says "research US colleges" or "add US schools to [student]'s plan"
- User says "can [student] get a sports scholarship?"
- User says "research tennis teams" or "athletic scholarships" or "NCAA eligibility"
- User says "find coaches' emails" or "contact coaches"
- User says "verify tennis links" or "audit sources"
- User asks about ED/EA/RD deadlines or Common App vs UC system
- User asks about CSS Profile or financial aid for international students
- User asks about SAT optional policies at US schools

## Relationship to Other Skills

- **`college-plan-builder`** — Use for the overall 12-section HTML page structure. This skill provides the US-specific content blocks that feed INTO sections of a college plan built with that skill.
- **`admissions-evidence-page`** — Use separately if user needs primary-source evidence pages for specific claims.

## Part 1: US Application Systems

### Application Platforms by School Type

| Platform | Schools | Key Points |
|---|---|---|
| **Common App** | Most private + some public US schools | Single app, up to 20 schools. Supplements vary. Essay prompts change yearly. |
| **UC Application** | All UC campuses (Berkeley, UCLA, UCSD, Davis, Irvine, SB, etc.) | Separate system. PIQ essays (8 prompts, choose 4). No letters of rec (except optional). |
| **CSU Cal State Apply** | Cal State system | Separate system. Simpler than UC. |
| **ApplyTexas** | Texas public + some private | Separate system. |
| **Coalition App** | Some private schools | Similar to Common App but fewer schools. |
| **Institutional app** | Some schools (e.g., Georgetown) | Unique to that school. |

**For a student targeting both Common App and UC schools:** they need TWO separate application systems. Plan accordingly.

### Decision Plan Types

| Plan | Binding? | When to apply | When notified | Strategy |
|---|---|---|---|---|
| **ED I** (Early Decision) | Yes | Nov 1-15 | Mid-Dec | First-choice school only. Higher acceptance rates. Must attend if accepted. |
| **ED II** (Early Decision II) | Yes | Jan 1-5 | Feb | Second chance at binding if deferred/rejected from ED I. |
| **EA** (Early Action) | No | Nov 1-15 | Mid-Dec-Jan | Apply early, hear early, no obligation. Good for safety schools. |
| **REA/SCEA** (Restrictive/Single-Choice EA) | No, but restrictive | Nov 1 | Mid-Dec | Cannot apply ED to other schools. Harvard, Yale, Stanford, Princeton. |
| **RD** (Regular Decision) | No | Jan 1-5 | Late Mar | Standard timeline. Most competitive pool. |
| **RA** (Rolling Admission) | No | Varies | Rolling | First-come first-served. Apply early. |

### SAT/ACT Policies (2025-2026)

Most US universities are now **test-optional** (SAT/ACT not required but considered if submitted). Key exceptions and nuances:

- **University of California system:** Test-blind. SAT/ACT NOT considered at all.
- **Some private schools reinstated test requirements** (check each school's current policy).
- **NCAA eligibility:** SAT/ACT no longer required for D1/D2 initial eligibility (removed Jan 2023). But individual schools may still require them for admission.
- **International students:** IELTS/TOEFL/Duolingo required by most schools regardless of test-optional SAT policy.

**Rule:** Always verify each school's current SAT policy on their official admissions page. Do not assume from last year.

### IELTS Requirements

- Most US universities require IELTS 6.5 or 7.0 overall for international students
- Some require band minimums (e.g., no band below 6.0 or 6.5)
- **IB English B does NOT waive IELTS at most top US universities** (unlike some UK/HK schools). Always verify.
- Always include an inline link to the official IELTS requirement page for each school

### CSS Profile / Financial Aid

- **CSS Profile** (`cssprofile.collegeboard.org`) — used by ~400 mostly private US schools for institutional financial aid
- International students CAN file CSS Profile
- Requires family financial information (income, assets, expenses)
- Opens October 1 each year; deadlines vary by school (often Nov 15 for ED, Feb 1 for RD)
- Some schools require IDOC (Institutional Documentation Service) for document upload
- **FAFSA** — federal aid; international students are NOT eligible for federal aid but may still need to file for some school-based aid

## Part 2: NCAA Sports Scholarship Research

### NCAA Division Structure

| Division | Athletic Scholarships? | Scholarships Type | Academic Level |
|---|---|---|---|
| **D1** | Yes | Headcount (full rides) or Equivalency (partial) | Highest competition |
| **D2** | Yes | Equivalency only (partial) | Moderate |
| **D3** | No athletic scholarships | N/A — academic/need aid only | Strong academics focus |

### Key Scholarship Rules (2025-26 and Beyond)

**House v. NCAA Settlement (effective 2025-26):**
- D1 schools can share up to ~$20.5M/year in revenue with athletes across all sports
- Roster limits replace per-sport scholarship caps (e.g., men's tennis: 10 roster spots)
- Schools must "opt in" to revenue sharing
- Partial scholarships remain common — full rides are rare outside football/basketball

**Men's Tennis (D1) — Equivalency Sport:**
- Roster limit: 10 players per program
- Coaches split scholarship pool among roster — most players get 30-80%
- Full rides reserved for top recruits
- Walk-on spots are fewer under new roster limits

**NLI Elimination (D1, 2024):**
- Division I eliminated the National Letter of Intent in 2024
- Commitments now formalized via school's own financial aid agreement
- Signing windows still exist (Nov early period, April regular period)
- D2 may still use NLI

**NCAA Eligibility Center:**
- Current URL: `https://web3.ncaa.org/ecwr3/` (NOT ecwr2 — that is 404)
- Alternative: `https://eligibilitycenter.org/`
- Registration fee: ~$100
- International students must submit transcripts for core-course evaluation
- SAT/ACT no longer required for D1/D2 eligibility (removed Jan 2023)

### UTR (Universal Tennis Rating)

- Global 1.00-16.50 scale — the metric every college tennis coach uses
- Free profile at `utrsports.net`
- Available in 130+ countries including mainland China
- **Verified UTR** (blue checkmark) requires UTR-sanctioned events or ITF junior results
- Manual match results create non-verified UTR (still useful but less authoritative)
- Division-specific UTR benchmarks:
  - D1 top programs: UTR 13-14+ (men)
  - D1 mid-major: UTR 11-13
  - D3 competitive: UTR 9-12
  - D3 academic-elite: UTR 8-10 (coach support can still boost admissions)

### China-Specific: CTJ vs UTR

For China-based players, there is a critical gap:

| System | What It Is | Who Uses It |
|---|---|---|
| **CTJ** (China Tennis Junior) | China's official CTA junior ranking, U12-U18 | Chinese coaches/tournaments only |
| **CTN** (China Tennis Number) | CTA's 10-level skill rating | Domestic skill assessment |
| **UTR** | Global rating | US/international coaches |

**Critical gap:** CTJ results do NOT auto-flow to UTR. A player ranked highly in China's city/provincial CTJ system is invisible to US coaches unless they have a UTR profile.

**Action for China-based players:**
1. Search for existing UTR profile first (may auto-populate from ITF events)
2. Create free UTR profile at utrsports.net
3. Play UTR-sanctioned events (exist in Shanghai and other major cities)
4. Play ITF Junior tournaments (results auto-feed UTR)
5. Mention CTJ city ranking in coach emails as supporting context only, not as primary metric

### Recruiting Timeline (Tennis, D1/D2)

| When | What |
|---|---|
| Anytime | Athlete can email coaches, send video, visit campus unofficially |
| June 15 after sophomore year | D1/D2 coaches may begin initiating contact |
| Aug 1 before senior year | Official visits (school-paid) may begin |
| Sept-Dec senior year | Live period — coaches watch recruits at UTR/ITF events |
| Nov 10-17 | Early signing period (financial aid agreements) |
| April onward | Regular signing period |

### D3 Recruited Athlete Advantage

D3 schools cannot offer athletic money, but a "recruited athlete" designation meaningfully improves admission odds at academically elite D3 schools. Coaches submit support lists to admissions. For a borderline academic applicant, coach support can be the difference between acceptance and rejection.

## Part 3: Link and Email Audit (MANDATORY)

### The Problem

URLs change frequently. During the Max college plan build (Sep 2026), we found:

| Issue Type | Example | Root Cause |
|---|---|---|
| NCAA URL version change | `ecwr2` → `ecwr3` (404) | NCAA updated their system |
| School athletics domain change | `bearsports.wustl.edu` → `washubears.com` | WashU rebranded athletics site |
| Sport URL path change | `/sports/mens-tennis` → `/sports/mten` | Vanderbilt uses abbreviated path |
| School athletics domain change | `athletics.rochester.edu` → `uofrathletics.com` | Rochester uses different domain |
| NCAA.org restructure | `ncaa.org/sports/2023/1/11/...` → homepage redirect | NCAA restructured entire site |
| NLI program eliminated | NLI page gone, URL redirects | D1 eliminated NLI in 2024 |

### Audit Workflow

See `workflow.md` Step 7 for the full link/email audit procedure.

**Summary:**
1. After building the sports section, extract ALL URLs from the HTML
2. WebFetch each URL to verify it loads correctly (not 404, not redirect to homepage)
3. For school athletics pages: if `/sports/mens-tennis` fails, try `/sports/mten` (abbreviated)
4. For NCAA.org pages: if old `/sports/YYYY/M/D/...` URLs redirect to homepage, search for current path at `ncaa.org/eligibility-center/` or `ncaa.org/student-athletes/`
5. For coach verification: WebSearch `[school] men's tennis head coach 2026` then WebFetch the school's official athletics staff directory
6. Verify coach email format matches the school's domain (e.g., `@wustl.edu`, `@vanderbilt.edu`, `@athletics.wisc.edu`)
7. Fix all broken URLs in BOTH the content table AND the Sources table
8. Fix display text (monospace URL text) to match the actual href
9. Run a final Grep for all old URL patterns to confirm zero remain

### Coach Email Verification Tips

- Head coaches at major programs stay for many years (5-20+ seasons), so emails are relatively stable
- Always verify via the school's OFFICIAL athletics staff directory page, not third-party sites
- Email formats vary by school: `firstname.lastname@`, `initials@`, `firstinitiallastname@`
- If a coaching change happened, search `[school] men's tennis new head coach [year]`
- Assistant coaches change more frequently — only list head coaches in the plan

## Output

This skill produces content blocks that integrate into a college plan built with `college-plan-builder`. The output is NOT a separate HTML file but rather:

1. **US application systems table** — which platforms each school uses, deadlines
2. **ED/EA/RD strategy** — decision plan for each school with rationale
3. **SAT/IELTS verification table** — with inline links to official policy pages
4. **CSS Profile section** — schools requiring it, deadlines, international student notes
5. **Tennis/aquatics/sports program table** — school, division, conference, coach, email, athletic money?
6. **UTR/NCAA eligibility section** — with China-specific callout if applicable
7. **Coach email template** — customizable per school
8. **All sources verified** — every URL WebFetch-confirmed, every coach WebSearch-confirmed

## Quality Checklist

- [ ] Every school's application system identified (Common App, UC, institutional, etc.)
- [ ] ED/EA/RD plan with rationale for each school
- [ ] SAT policy verified for each school with inline link
- [ ] IELTS requirement verified for each school with inline link
- [ ] CSS Profile deadline listed for each school that requires it
- [ ] NCAA division and conference identified for each school with a sports program
- [ ] Head coach name and email verified via official athletics staff directory
- [ ] UTR profile creation instructions included
- [ ] China-specific CTJ/UTR gap callout included (if student is China-based)
- [ ] Recruiting timeline included
- [ ] All URLs in content AND sources table WebFetch-verified
- [ ] No 404 URLs remain in the final HTML
- [ ] Display text (monospace) matches actual href for all source links
- [ ] NCAA Eligibility Center URL is `ecwr3` (not `ecwr2`)
- [ ] NLI references updated to "financial aid agreements" (D1 eliminated NLI 2024)

## Lessons Learned

1. **NCAA URLs break silently** — old paths redirect to homepage instead of showing 404, making them harder to detect. Always WebFetch and verify the page content matches the expected topic.
2. **School athletics domains differ from main university domains** — always search for the athletics site separately (e.g., `washubears.com` not `bearsports.wustl.edu`, `uofrathletics.com` not `athletics.rochester.edu`).
3. **Sport URL paths vary by school** — some use `/sports/mens-tennis`, others use `/sports/mten`. If one fails, try the other.
4. **NCAA.org restructured in 2024-2025** — old `/sports/YYYY/M/D/title.aspx` paths are dead. New paths are at `/eligibility-center/` or `/student-athletes/` or `/news/YYYY/M/D/`.
5. **The NLI is dead (for D1)** — Division I eliminated it in 2024. Commitments are now financial aid agreements. D2 may still use NLI.
6. **Coach emails are stable** — head coaches at US universities typically serve 5-20+ years. Email verification via athletics staff directory is reliable.
7. **UTR is the universal language** — no matter what domestic ranking a player has, US coaches ask for UTR first. China's CTJ system is invisible to them.
8. **IB English B does not waive IELTS at most US schools** — unlike some UK/HK universities, US schools generally require IELTS/TOEFL regardless of IB English level.
