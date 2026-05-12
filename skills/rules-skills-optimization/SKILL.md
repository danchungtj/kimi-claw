---
name: rules-skills-optimization
description: Quarterly audit of .agent setup. Finds duplicate rules, phantom references, bloated files, and conflicts. Run every ~3 months to keep instructions lean.
trigger: manual
schedule: quarterly
last_audit: 2026-03-24
---

# Rules & Skills Optimization

> **Quarterly maintenance.** Run this audit every ~3 months to keep `.agent/` lean and accurate.
>
> **Trigger:** User says "audit my rules", "clean up skills", "optimize my setup", or it's been 3+ months since last audit.

---

## Audit Checklist

### Step 1: Inventory Check

**Verify ARCHITECTURE.md matches reality:**

```
1. Count actual agent files:     .agent/agents/*.md
2. Count actual skill folders:   .agent/skills/*/SKILL.md
3. Count actual workflow files:  .agent/workflows/*.md
4. Compare counts against ARCHITECTURE.md
5. Flag any discrepancies
```

**Report format:**
```
| Category  | ARCHITECTURE.md Claims | Actually Exists | Gap |
|-----------|----------------------|-----------------|-----|
| Agents    | X                    | Y               | Z   |
| Skills    | X                    | Y               | Z   |
| Workflows | X                    | Y               | Z   |
```

---

### Step 2: Broken Reference Scan

**Search all .md files for references to things that don't exist:**

- `@[skills/...]` → Does that skill folder exist?
- `@[agent-name]` → Does that agent file exist?
- `scripts/*.py` → Does that script file exist?
- Agent names in routing tables → Do those agents exist?

**How to scan:**
```
1. Grep all .md files in .agent/ for @[skills/ and @[agents/
2. Grep for agent names referenced in tables
3. Grep for script paths
4. Cross-reference against actual filesystem
5. List all broken references
```

---

### Step 3: Rule-by-Rule Evaluation

**For each rule/instruction found, evaluate against 5 criteria:**

| # | Question | If YES → |
|---|----------|----------|
| 1 | Is this something the AI already does by default? | **CUT** — restating default behavior adds noise |
| 2 | Does this contradict another rule elsewhere? | **FLAG CONFLICT** — pick one, delete the other |
| 3 | Does this repeat something covered by another file? | **CONSOLIDATE** — keep one canonical location |
| 4 | Was this added to fix one specific bad output? | **EVALUATE** — is it still relevant? |
| 5 | Is this so vague the AI would interpret it differently each time? | **REWRITE or CUT** |

---

### Step 4: Duplication Detection

**Common duplication patterns to check:**

| Pattern | Where to Look |
|---------|--------------|
| Socratic Gate / "ask before coding" | GEMINI.md, brainstorming skill, orchestrator, project-planner |
| Purple Ban / color restrictions | user-profile, frontend-specialist, frontend-design |
| "Ask before assuming" | frontend-specialist, frontend-design |
| Clean code rules | GEMINI.md, clean-code skill |
| Project type routing | user-profile, GEMINI.md, project-planner |

**Rule:** Each rule should exist in exactly ONE canonical location. Other files may reference it but not redefine it.

---

### Step 5: Bloat Assessment

**Flag files over these line counts:**

| File Type | Healthy | Bloated | Action |
|-----------|---------|---------|--------|
| GEMINI.md | < 150 | > 200 | Trim — move details to skills |
| Agent files | < 150 | > 250 | Trim — cut irrelevant expertise areas |
| Skill SKILL.md | < 200 | > 400 | Split or trim — separate reference docs |
| ARCHITECTURE.md | < 120 | > 200 | Trim — inventory only, no explanations |
| user-profile | < 500 | > 800 | Trim — move API docs to reference file |

---

### Step 6: Platform Compatibility Check

**Verify instructions match the actual IDE/environment:**

- References to Claude Code Agent Tool? → **Remove** (not in Antigravity)
- References to MCP tools (Context7, LiteLLM)? → **Remove** (not available)
- References to `WebSearch` tool? → **Remove** (use `search_web` or `read_url_content`)
- References to tools by wrong names? → **Fix**

---

## Output Format

After completing the audit, produce a report with these sections:

```markdown
## Audit Report — [Date]

### 📊 Inventory
[Step 1 table]

### 🔴 Broken References
[Step 2 findings]

### 🔀 Conflicts Found
[Step 3 conflicts between files]

### ✂️ Recommended Cuts
| # | What | Reason |
[Numbered list with one-line reasons]

### 📏 Bloat Check
[Step 5 — files over healthy thresholds]

### ⚙️ Platform Issues
[Step 6 — incompatible references]

### ✅ Summary
- Total lines before: X
- Total lines after (estimated): Y
- Reduction: Z%
```

---

## Execution Rules

1. **Read every file** — Don't skip any .md file in `.agent/`
2. **Don't auto-fix** — Present the report to the user first, get approval
3. **Preserve critical rules** — The batch HTML edit ban (GEMINI.md §6), Purple Ban, and China/GFW constraints must never be removed
4. **Update ARCHITECTURE.md** — After cleanup, ensure inventory is accurate
5. **One canonical location** — When consolidating duplicates, pick the most natural home for each rule

---

## Schedule

| When | Action |
|------|--------|
| Every 3 months | Full audit (all 6 steps) |
| After adding new skills | Quick inventory check (Step 1 only) |
| After switching IDE/platform | Platform compatibility check (Step 6 only) |

> **Last full audit:** March 2026
