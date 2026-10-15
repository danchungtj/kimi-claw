# US College & Sports Scholarship Planner — Workflow

## Step 1: Gather Student Information

Collect from the user or existing files:

- **Student name** and entry year
- **Predicted IB score** (or range)
- **HL/SL subjects**
- **IELTS score** (or "not yet taken")
- **SAT score** (or "not yet taken" / "test-optional plan")
- **Target US schools** (or ask user for preferences)
- **Sport and position/level** (tennis, swimming, etc. — current ranking, tournament results)
- **City/country of residence** (affects UTR availability, CTJ context)
- **Financial aid needed?** (determines CSS Profile section)
- **Any existing coach contacts?**

## Step 2: Research Application Systems

For each US school on the list:

1. **Identify the application platform:**
   - Search `[school name] application requirements 2027` or check `[school].edu/admissions/apply`
   - Common App member list: `commonapp.org/explore-colleges`
   - UC system: all use `apply.universityofcalifornia.edu`
   - If unsure, WebFetch the school's "How to Apply" page

2. **Identify decision plans available:**
   - Search `[school] early decision early action 2027`
   - ED (binding), EA (non-binding), REA/SCEA (restrictive), RD (regular), RA (rolling)
   - Note deadlines for each

3. **Build the application systems table:**
   ```
   | School | Platform | Decision Plan | Deadline | Binding? |
   ```

## Step 3: Verify SAT and IELTS Policies

For each school, find the **official admissions page** stating the policy:

1. **SAT/ACT policy:**
   - WebSearch `[school] SAT requirement 2027 admission`
   - WebFetch the admissions page to confirm: test-optional, test-required, or test-blind
   - Record the official URL for inline linking
   - UC system is test-blind (SAT/ACT NOT considered)

2. **IELTS/TOEFL policy:**
   - WebSearch `[school] IELTS requirement international students 2027`
   - WebFetch the international admissions page
   - Record: minimum overall score, minimum band scores, accepted alternatives
   - **Verify inline link** — the URL must point to the official school page, not a third-party summary
   - Note: IB English B does NOT waive IELTS at most US schools

3. **Build the SAT/IELTS verification table:**
   ```
   | School | SAT Policy | IELTS Minimum | Source Link |
   ```

## Step 4: Research CSS Profile / Financial Aid

1. **Check which schools require CSS Profile:**
   - WebFetch `cssprofile.collegeboard.org` for the current list of participating schools
   - Most private universities require it; most public universities do not

2. **For each school requiring CSS Profile:**
   - Find the deadline (ED: usually Nov 15, RD: usually Feb 1-15)
   - Check if IDOC is also required
   - Note any school-specific financial aid forms

3. **Write the CSS Profile section:**
   - What it is, who needs it, when to file
   - International student notes (can file, need family financial info)
   - FAFSA note (international students NOT eligible for federal aid)

## Step 5: Research Sports Programs

For each school, research whether the student's sport exists:

1. **Check if the school sponsors the sport:**
   - WebSearch `[school] men's tennis` (or women's, or swimming, etc.)
   - If no results from official athletics site, the school may not have the program
   - Some schools cut sports (e.g., Rutgers cut men's tennis in 2006) — note the reason

2. **Identify NCAA division and conference:**
   - WebFetch the school's athletics homepage
   - Division (D1/D2/D3) and Conference (SEC, Big Ten, ACC, UAA, etc.)
   - Verify via the athletics site, not Wikipedia

3. **Find the head coach:**
   - Navigate to the athletics site → staff directory → head coach
   - Record: full name, email, seasons at school
   - **Verify email format** matches school domain (e.g., `@wustl.edu`, `@berkeley.edu`)
   - If staff directory page is not obvious, WebSearch `[school] men's tennis head coach 2026`

4. **Determine scholarship availability:**
   - D1: Yes (headcount or equivalency depending on sport)
   - D2: Yes (equivalency only)
   - D3: No athletic scholarships (but recruited athlete boosts admissions)

5. **Build the sports program table:**
   ```
   | School | Sport? | NCAA Div | Conference | Head Coach & Email | Athletic $? |
   ```

## Step 6: Research UTR / NCAA Eligibility

1. **UTR section:**
   - Explain what UTR is (global 1.00-16.50 scale)
   - Include link: `utrsports.net`
   - Division-specific benchmarks for the student's sport
   - If student is China-based: add the CTJ vs UTR callout (see SKILL.md Part 2)

2. **NCAA Eligibility Center:**
   - Current URL: `https://web3.ncaa.org/ecwr3/` (verify this has not changed)
   - Fee: ~$100
   - Note: SAT/ACT no longer required for D1/D2 eligibility (removed Jan 2023)
   - International students: submit transcripts for core-course evaluation

3. **NCAA scholarship rules:**
   - House v. NCAA settlement (2025-26): roster limits, revenue sharing
   - Equivalency vs headcount sports
   - NLI eliminated in D1 (2024) — now financial aid agreements

4. **Recruiting timeline:**
   - June 15 after sophomore year: coaches can initiate contact
   - Aug 1 before senior year: official visits begin
   - Nov: early signing period
   - April: regular signing period

5. **Coach email template:**
   - Provide a customizable template for the student to email coaches
   - Include: introduction, academic stats, athletic ranking/UTR, tournament schedule, video link

## Step 7: Link and Email Audit (MANDATORY)

**This step is non-negotiable. Every URL and coach email must be verified before the plan is published.**

### 7a: Extract All URLs

1. Grep the HTML file for all `href="` patterns
2. Create a checklist of every URL in the sports/US sections
3. Include URLs in BOTH the content tables AND the Sources table at the bottom

### 7b: WebFetch Each URL

For each URL, use WebFetch to verify:

- **Page loads** (not 404, not connection error)
- **Page content matches expected topic** (not redirect to homepage)
- **Display text matches href** (the monospace URL shown to user matches the actual link)

### 7c: Fix Broken URLs

Common patterns discovered during the Max plan build:

| If this fails... | Try this instead... | Why |
|---|---|---|
| `web3.ncaa.org/ecwr2/` | `web3.ncaa.org/ecwr3/` | NCAA updated system version |
| `ncaa.org/sports/YYYY/M/D/title.aspx` | Search `ncaa.org` for current path | NCAA restructured site in 2024-2025 |
| `ncaa.org/sports/2023/1/11/initial-eligibility.aspx` | `ncaa.org/eligibility-center/initial-eligibility-requirements/division-i/` | Old path redirects to homepage |
| `ncaa.org/sports/2024/4/9/national-letter-of-intent.aspx` | `ncaa.org/student-athletes/scholarships-and-financial-aid/` | NLI eliminated in D1 (2024) |
| `ncaa.org/sports/2024/10/10/...house-settlement...` | `ncaa.org/news/2025/6/23/media-center-di-board-of-directors-formally-adopts-changes-to-roster-limits.aspx` | Old path redirects to homepage |
| `[school]/sports/mens-tennis` (404) | `[school]/sports/mten` | Some schools use abbreviated sport codes |
| `bearsports.wustl.edu` | `washubears.com` | School athletics domains can differ from main university |
| `athletics.rochester.edu` | `uofrathletics.com` | Same issue — different athletics domain |

**General fix pattern:**
1. If a school athletics URL fails, WebSearch `[school name] athletics official website`
2. If an NCAA.org URL redirects to homepage, WebSearch the topic name + `site:ncaa.org`
3. If a sport page 404s, try abbreviations: `/mten`, `/mtenc`, `/mens-tennis`, `/m-tennis`

### 7d: Verify Head Coaches

For each school with a sports program:

1. **WebSearch** `[school] [sport] head coach 2026`
2. **WebFetch** the school's official athletics staff directory page
3. **Confirm:**
   - Coach name matches what's in the HTML
   - Coach is still at the school (not retired, fired, or transferred)
   - Email address matches the school's email domain
   - Email format is consistent with other staff at that school
4. **If coaching change found:** update name, email, and add a note about when they started

### 7e: Final Grep Sweep

After all fixes are applied:

1. Grep for all known-bad URL patterns:
   ```
   ecwr2|bearsports\.wustl|athletics\.rochester\.edu/sports|ncaa\.org/sports/2023|ncaa\.org/sports/2024
   ```
2. Grep for the old display text in monospace tags
3. Confirm zero matches remain

### 7f: Document Verification

In the Sources table or a verification note at the bottom of the sports section, add:

```
Sources: Each school's official athletics staff directory (verified [Month Year]).
```

This tells the reader when the last verification was done and that it was done via official sources.

## Step 8: Integrate into College Plan

If the student's plan is being built with `college-plan-builder`:

1. **Application systems table** → goes into the "Application Logistics" section
2. **ED/EA/RD strategy** → goes into the "Application Strategy" section
3. **SAT/IELTS table** → goes into the "University Application List" or "Program Deep Dive"
4. **CSS Profile section** → goes into "Application Logistics" (after deadlines/costs)
5. **Sports program table** → becomes its own section (e.g., "Section 12: Tennis/Sports Scholarship Analysis")
6. **UTR/NCAA eligibility** → part of the sports section
7. **Coach email template** → part of the sports section, after the program table
8. **Sources** → add to the Sources table at the bottom

## Step 9: Summary Update

Add US-specific and sports-specific items to the email-ready summary box:

- Application systems needed (Common App + UC, etc.)
- ED/EA/RD plan summary
- IELTS status vs requirements
- CSS Profile deadline
- Sports: which schools have programs, which offer athletic money, coach contact status
- UTR profile creation status
- NCAA Eligibility Center registration status
- For China-based students: CTJ vs UTR gap reminder
