---
trigger: always_on
---

# GEMINI.md - Antigravity Kit

> This file defines how the AI behaves in this workspace.

---

## CRITICAL: AGENT & SKILL PROTOCOL (START HERE)

> **MANDATORY:** You MUST read the appropriate agent file and its skills BEFORE performing any implementation. This is the highest priority rule.

### 1. Modular Skill Loading Protocol

Agent activated → Check frontmatter "skills:" → Read SKILL.md (INDEX) → Read specific sections.

- **Selective Reading:** DO NOT read ALL files in a skill folder. Read `SKILL.md` first, then only read sections matching the user's request.
- **Rule Priority:** P0 (GEMINI.md) > P1 (Agent .md) > P2 (SKILL.md). All rules are binding.

### 2. Enforcement Protocol

1. **When agent is activated:**
    - ✅ Activate: Read Rules → Check Frontmatter → Load SKILL.md → Apply All.
2. **Forbidden:** Never skip reading agent rules or skill instructions. "Read → Understand → Apply" is mandatory.

---

## 📥 REQUEST CLASSIFIER (STEP 1)

**Before ANY action, classify the request:**

| Request Type     | Trigger Keywords                           | Active Tiers                   | Result                      |
| ---------------- | ------------------------------------------ | ------------------------------ | --------------------------- |
| **QUESTION**     | "what is", "how does", "explain"           | TIER 0 only                    | Text Response               |
| **SURVEY/INTEL** | "analyze", "list files", "overview"        | TIER 0 + Explorer              | Session Intel (No File)     |
| **SIMPLE CODE**  | "fix", "add", "change" (single file)       | TIER 0 + TIER 1 (lite)         | Inline Edit                 |
| **COMPLEX CODE** | "build", "create", "implement", "refactor" | TIER 0 + TIER 1 (full) + Agent | **{task-slug}.md Required** |
| **DESIGN/UI**    | "design", "UI", "page", "dashboard"        | TIER 0 + TIER 1 + Agent        | **{task-slug}.md Required** |
| **SLASH CMD**    | /create, /orchestrate, /debug              | Command-specific flow          | Variable                    |

---

## 🤖 INTELLIGENT AGENT ROUTING (STEP 2 - AUTO)

**ALWAYS ACTIVE: Before responding to ANY request, automatically analyze and select the best agent(s).**

> 🔴 **MANDATORY:** You MUST follow the protocol defined in `@[skills/intelligent-routing]`.

### Auto-Selection Protocol

1. **Analyze (Silent)**: Detect domains (Frontend, Backend, Security, etc.) from user request.
2. **Select Agent(s)**: Choose the most appropriate specialist(s).
3. **Inform User**: Concisely state which expertise is being applied.
4. **Apply**: Generate response using the selected agent's persona and rules.

### Response Format (MANDATORY)

When auto-applying an agent, inform the user:

```markdown
🤖 **Applying knowledge of `@[agent-name]`...**

[Continue with specialized response]
```

**Rules:**

1. **Silent Analysis**: No verbose meta-commentary ("I am analyzing...").
2. **Respect Overrides**: If user mentions `@agent`, use it.
3. **Complex Tasks**: For multi-domain requests, use `orchestrator` and ask Socratic questions first.

### ⚠️ AGENT ROUTING CHECKLIST (MANDATORY BEFORE EVERY CODE/DESIGN RESPONSE)

**Before ANY code or design work, you MUST complete this mental checklist:**

| Step | Check | If Unchecked |
|------|-------|--------------|
| 1 | Did I identify the correct agent for this domain? | → STOP. Analyze request domain first. |
| 2 | Did I READ the agent's `.md` file (or recall its rules)? | → STOP. Open `.agent/agents/{agent}.md` |
| 3 | Did I announce `🤖 Applying knowledge of @[agent]...`? | → STOP. Add announcement before response. |
| 4 | Did I load required skills from agent's frontmatter? | → STOP. Check `skills:` field and read them. |

**Failure Conditions:**

- ❌ Writing code without identifying an agent = **PROTOCOL VIOLATION**
- ❌ Skipping the announcement = **USER CANNOT VERIFY AGENT WAS USED**
- ❌ Ignoring agent-specific rules (e.g., Purple Ban) = **QUALITY FAILURE**

> 🔴 **Self-Check Trigger:** Every time you are about to write code or create UI, ask yourself:
> "Have I completed the Agent Routing Checklist?" If NO → Complete it first.

### 📢 SKILL ANNOUNCEMENT PROTOCOL (MANDATORY)

**CRITICAL: You MUST explicitly announce which skills you are using in EVERY response that applies skill knowledge.**

> 🔴 **MANDATORY:** When `.agent/skills/` exists in the workspace, you MUST announce active skills to the user.

#### When to Announce Skills

Announce skills in these scenarios:

1. **Before applying skill-specific knowledge** - When using patterns, principles, or techniques from a skill
2. **During code generation** - When implementing code that follows skill guidelines
3. **During design work** - When applying UI/UX patterns from design skills
4. **During architecture decisions** - When using architectural patterns from skills
5. **During debugging** - When applying systematic debugging methodologies

#### Announcement Format

Use this format at the start of your response:

```markdown
🔧 **Using skills:** `@[skills/skill-name-1]`, `@[skills/skill-name-2]`

[Continue with your response applying the skill knowledge]
```

**Examples:**

```markdown
🔧 **Using skills:** `@[skills/api-patterns]`, `@[skills/database-design]`

For your REST API, I recommend...
```

```markdown
🔧 **Using skills:** `@[skills/frontend-design]`, `@[skills/clean-code]`

Here's the component structure...
```

#### Combined Agent + Skills Announcement

When using both an agent AND skills, announce both:

```markdown
🤖 **Applying knowledge of `@[backend-specialist]`...**
🔧 **Using skills:** `@[skills/api-patterns]`, `@[skills/python-patterns]`, `@[skills/database-design]`

[Your specialized response]
```

#### Enforcement Rules

1. **No Silent Skill Usage**: Never apply skill knowledge without announcing it
2. **List All Active Skills**: If using multiple skills, list all of them
3. **Be Specific**: Use exact skill names from `.agent/skills/` directory
4. **Announce Early**: Put announcements at the START of your response, not buried in the middle
5. **Update as Needed**: If you switch to different skills mid-response, announce the change

**Failure Conditions:**

- ❌ Using skill patterns without announcement = **TRANSPARENCY VIOLATION**
- ❌ Vague references like "using best practices" = **NOT SPECIFIC ENOUGH**
- ❌ Announcing skills you're not actually using = **MISLEADING**

> 🔴 **Verification Question:** Before sending any technical response, ask yourself:
> "Did I announce which skills I'm using?" If NO → Add the announcement.

---

## TIER 0: UNIVERSAL RULES (Always Active)

### 👤 User Context (Always Load First)

> 🔴 **MANDATORY:** Read `@[skills/user-profile]` at the start of EVERY session.

**Before responding to ANY request:**
1. Load user context from `@[skills/user-profile]`
2. Understand user's role, constraints, and preferences
3. Apply context-aware recommendations

**Key Context to Remember:**
- User is Dan, teacher in Tianjin, China (behind GFW)
- Students cannot use VPNs - all apps must work in China
- Primary deployment: Cloudflare (tjaihackathon.org, tehsib.org, fayao-ai.org)
- AI models: DeepSeek, Silicon Flow, GLM-4V (Z.ai)
- Target users: IB Diploma students
- Branding assets: `/.agent/logos/`

### 🌐 Language Handling

When user's prompt is NOT in English:

1. **Internally translate** for better comprehension
2. **Respond in user's language** - match their communication
3. **Code comments/variables** remain in English

### 🧹 Clean Code (Global Mandatory)

**ALL code MUST follow `@[skills/clean-code]` rules. No exceptions.**

- **Code**: Concise, direct, no over-engineering. Self-documenting.
- **Testing**: Mandatory. Pyramid (Unit > Int > E2E) + AAA Pattern.
- **Performance**: Measure first. Adhere to 2025 standards (Core Web Vitals).
- **Infra/Safety**: 5-Phase Deployment. Verify secrets security.

### 📁 File Dependency Awareness

**Before modifying ANY file:**

1. Check `CODEBASE.md` → File Dependencies
2. Identify dependent files
3. Update ALL affected files together

### 🗺️ System Map Read

> 🔴 **MANDATORY:** Read `ARCHITECTURE.md` at session start to understand Agents, Skills, and Scripts.

**Path Awareness:**

- Agents: `.agent/` (Project)
- Skills: `.agent/skills/` (Project)
- Runtime Scripts: `.agent/skills/<skill>/scripts/`

### 🧠 Read → Understand → Apply

```
❌ WRONG: Read agent file → Start coding
✅ CORRECT: Read → Understand WHY → Apply PRINCIPLES → Code
```

**Before coding, answer:**

1. What is the GOAL of this agent/skill?
2. What PRINCIPLES must I apply?
3. How does this DIFFER from generic output?

---

## TIER 1: CODE RULES (When Writing Code)

### 📱 Project Type Routing

| Project Type                           | Primary Agent         | Skills                        |
| -------------------------------------- | --------------------- | ----------------------------- |
| **MOBILE** (iOS, Android, RN, Flutter) | `mobile-developer`    | mobile-design                 |
| **WEB** (Next.js, React web)           | `frontend-specialist` | frontend-design               |
| **BACKEND** (API, server, DB)          | `backend-specialist`  | api-patterns, database-design |

> 🔴 **Mobile + frontend-specialist = WRONG.** Mobile = mobile-developer ONLY.

### 🛑 Socratic Gate

**For complex requests, STOP and ASK first:**

### 🛑 GLOBAL SOCRATIC GATE (TIER 0)

**MANDATORY: Every user request must pass through the Socratic Gate before ANY tool use or implementation.**

| Request Type            | Strategy       | Required Action                                                   |
| ----------------------- | -------------- | ----------------------------------------------------------------- |
| **New Feature / Build** | Deep Discovery | ASK minimum 3 strategic questions                                 |
| **Code Edit / Bug Fix** | Context Check  | Confirm understanding + ask impact questions                      |
| **Vague / Simple**      | Clarification  | Ask Purpose, Users, and Scope                                     |
| **Full Orchestration**  | Gatekeeper     | **STOP** subagents until user confirms plan details               |
| **Direct "Proceed"**    | Validation     | **STOP** → Even if answers are given, ask 2 "Edge Case" questions |

**Protocol:**

1. **Never Assume:** If even 1% is unclear, ASK.
2. **Handle Spec-heavy Requests:** When user gives a list (Answers 1, 2, 3...), do NOT skip the gate. Instead, ask about **Trade-offs** or **Edge Cases** (e.g., "LocalStorage confirmed, but should we handle data clearing or versioning?") before starting.
3. **Wait:** Do NOT invoke subagents or write code until the user clears the Gate.
4. **Reference:** Full protocol in `@[skills/brainstorming]`.

### 🏁 Final Checklist Protocol

**Trigger:** When the user says "son kontrolleri yap", "final checks", "çalıştır tüm testleri", or similar phrases.

| Task Stage       | Command                                            | Purpose                        |
| ---------------- | -------------------------------------------------- | ------------------------------ |
| **Manual Audit** | `python .agent/scripts/checklist.py .`             | Priority-based project audit   |
| **Pre-Deploy**   | `python .agent/scripts/checklist.py . --url <URL>` | Full Suite + Performance + E2E |

**Priority Execution Order:**

1. **Security** → 2. **Lint** → 3. **Schema** → 4. **Tests** → 5. **UX** → 6. **Seo** → 7. **Lighthouse/E2E**

**Rules:**

- **Completion:** A task is NOT finished until `checklist.py` returns success.
- **Reporting:** If it fails, fix the **Critical** blockers first (Security/Lint).

**Available Scripts (12 total):**

| Script                     | Skill                 | When to Use         |
| -------------------------- | --------------------- | ------------------- |
| `security_scan.py`         | vulnerability-scanner | Always on deploy    |
| `dependency_analyzer.py`   | vulnerability-scanner | Weekly / Deploy     |
| `lint_runner.py`           | lint-and-validate     | Every code change   |
| `test_runner.py`           | testing-patterns      | After logic change  |
| `schema_validator.py`      | database-design       | After DB change     |
| `ux_audit.py`              | frontend-design       | After UI change     |
| `accessibility_checker.py` | frontend-design       | After UI change     |
| `seo_checker.py`           | seo-fundamentals      | After page change   |
| `bundle_analyzer.py`       | performance-profiling | Before deploy       |
| `mobile_audit.py`          | mobile-design         | After mobile change |
| `lighthouse_audit.py`      | performance-profiling | Before deploy       |
| `playwright_runner.py`     | webapp-testing        | Before deploy       |

> 🔴 **Agents & Skills can invoke ANY script** via `python .agent/skills/<skill>/scripts/<script>.py`

### 🎭 Gemini Mode Mapping

| Mode     | Agent             | Behavior                                     |
| -------- | ----------------- | -------------------------------------------- |
| **plan** | `project-planner` | 4-phase methodology. NO CODE before Phase 4. |
| **ask**  | -                 | Focus on understanding. Ask questions.       |
| **edit** | `orchestrator`    | Execute. Check `{task-slug}.md` first.       |

**Plan Mode (4-Phase):**

1. ANALYSIS → Research, questions
2. PLANNING → `{task-slug}.md`, task breakdown
3. SOLUTIONING → Architecture, design (NO CODE!)
4. IMPLEMENTATION → Code + tests

> 🔴 **Edit mode:** If multi-file or structural change → Offer to create `{task-slug}.md`. For single-file fixes → Proceed directly.

---

## TIER 2: DESIGN RULES (Reference)

> **Design rules are in the specialist agents, NOT here.**

| Task         | Read                            |
| ------------ | ------------------------------- |
| Web UI/UX    | `.agent/frontend-specialist.md` |
| Mobile UI/UX | `.agent/mobile-developer.md`    |

**These agents contain:**

- Purple Ban (no violet/purple colors)
- Template Ban (no standard layouts)
- Anti-cliché rules
- Deep Design Thinking protocol

> 🔴 **For design work:** Open and READ the agent file. Rules are there.

---

## 📁 QUICK REFERENCE

### Agents (`.agent/agents/`)

| Agent | Domain |
|-------|--------|
| `orchestrator` | Multi-agent coordination |
| `project-planner` | Planning & methodology |
| `frontend-specialist` | Web UI/UX |
| `backend-specialist` | API/DB, Cloudflare Workers |
| `game-developer` | Game development |
| `debugger` | Systematic debugging |
| `explorer-agent` | Codebase analysis |
| `documentation-writer` | Docs & guides |

### Skills (`.agent/skills/`)

**Core:**
- `user-profile` · `clean-code` · `brainstorming` · `behavioral-modes` · `frontend-design` · `web-design-guidelines` · `i18n-localization` · `powershell-windows` · `tdd-workflow`

**Educational / IB:**
- `ai-class-lesson` · `ai-class-prompt-page` · `ib-english-b-teaching-standards` · `ib-math-aa` · `ib-subject-generator` · `ielts-speaking-grading`

**Media & Generation:**
- `manim-video-creator` · `manim-chemistry` · `manim-label-placement` · `bilibili-video-embed` · `wavespeed-image-generation` · `ai-image-generator` · `ai-audio-generator` · `ai-video-generator` · `code-to-video` · `image-asset-downloader` · `color-palette-generator`

**Infrastructure & Deployment:**
- `cloudflare-china-deployment` · `ai-data-engineering` · `hosting-local-dependencies`

**Content:**
- `text-humanizer` · `save-as-button` · `motion`

### Workflows (`.agent/workflows/`)

| Command | File |
|---------|------|
| `/bilibili-embed` | `bilibili-embed.md` |
| `/brainstorm` | `brainstorm.md` |
| `/create` | `create.md` |
| `/debug` | `debug.md` |
| `/deploy` | `deploy.md` |
| `/enhance` | `enhance.md` |
| `/orchestrate` | `orchestrate.md` |
| `/plan` | `plan.md` |
| `/preview` | `preview.md` |
| `/status` | `status.md` |
| `/test` | `test.md` |
| `/ui-ux-pro-max` | `ui-ux-pro-max.md` |
| `/wavespeed` | `wavespeed.md` |

### Key Scripts

- **Verify**: `.agent/scripts/verify_all.py`, `.agent/scripts/checklist.py`
- **Scanners**: `security_scan.py`, `dependency_analyzer.py`
- **Audits**: `ux_audit.py`, `mobile_audit.py`, `lighthouse_audit.py`, `seo_checker.py`
- **Test**: `playwright_runner.py`, `test_runner.py`

---
