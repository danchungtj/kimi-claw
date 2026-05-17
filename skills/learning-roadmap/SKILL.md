---
name: learning-roadmap
description: Generate a personalized, research-backed HTML learning roadmap for any topic. Based on Barbara Oakley's learning science. Asks clarifying questions before building. Automatically suggests and generates AI infographics via WaveSpeed/Replicate. Outputs a dark-theme HTML page with chunked learning path, study rhythm, recall schedule, custom images, and resource links.
trigger: "learn", "learning plan", "roadmap", "how to learn", "study plan", "I want to learn", "teach me", "learning infographic", "study infographic"
---

# Learning Roadmap Skill

Inspired by Barbara Oakley's *Learning How to Learn*. Generates a personalized HTML roadmap that tells you exactly how to learn any topic — chunked, spaced, and designed for your timeframe.

---

## Oakley Principles Embedded

This skill bakes in eight learning-science principles. The agent must respect them throughout:

| Principle | What It Means for the Roadmap |
|-----------|------------------------------|
| **Chunking** | Break topic into 3-7 key chunks. Each chunk is a standalone mental model. |
| **Focused/Diffuse** | Every session alternates 25min focused blocks with genuine diffuse breaks. |
| **Spaced Repetition** | Revisit each chunk at 1d, 3d, 7d, 14d intervals. Schedule into the plan. |
| **Interleaving** | Mix chunk practice, don't block it. Day 3 revisits Chunk 1 while learning Chunk 3. |
| **Working Memory (4 slots)** | Never present more than 4 new concepts per chunk. Offload to external tools. |
| **Metaphor & Analogy** | For every chunk, provide at least one analogy from a familiar domain. |
| **Illusions of Competence** | Build recall checkpoints. "Close the book and explain it back" tests. |
| **Einstellung Trap** | Warn about prior-knowledge blind spots specific to this topic. |

---

## Phase 1: Clarify — MANDATORY GATE

**⛔ DO NOT skip this phase. DO NOT start researching until user answers all 6 questions.**

Present these questions as a numbered list, not all at once in a wall of text. Use AskUserQuestion when possible, otherwise present them inline. Wait for answers before proceeding.

### Q1: Topic Scope
> "What exactly do you want to learn? Be specific — not 'MCP' but 'How to set up an MCP server with SSE transport and tool registration'."

Why: Scope defines chunk boundaries. Vague topics produce useless roadmaps.

### Q2: Current Knowledge Level
> "What do you already know about this? Rate yourself: Beginner (no prior exposure) / Intermediate (familiar concepts, no hands-on) / Advanced (can build, want mastery)."

Why: Determines prerequisite filtering and chunk starting depth.

### Q3: Timeframe
> "What's your timeframe? 1 day (crash course, 4-8hrs) / 1 week (intensive, daily sessions) / 1 month (deep learning, spaced)."

Why: Dictates granularity of chunks, spacing intervals, and depth per chunk.

### Q4: End-Goal
> "After finishing, what should you be able to DO? Be concrete — 'Deploy a working MCP server that responds to tool calls' not 'understand MCP'."

Why: Goals determine practice exercises, recall test design, and success criteria.

### Q5: Daily Time Commitment
> "How many hours per day can you realistically commit? And what time of day has your best focus?"

Why: Dictates Pomodoro count per day and session structure. Morning vs evening focus changes diffuse-break design.

### Q6: Learning Mode
> "How do you learn best? Hands-on projects first / Theory then practice / Mix of both. Any constraints? (no YouTube, text-only, need interactive exercises, etc.)"

Why: Determines resource selection and practice exercise format.

---

## Phase 2: Research & Chunk the Topic

Once all 6 answers are received, the agent researches the topic. Steps:

### 2a. Identify Key Chunks (The 20%)

For any topic, find the 3-7 chunks that deliver 80% of the capability. These are NOT subtopics — they are **functional mental models** that let you DO something.

**Chunk naming rule**: Name chunks as capabilities, not nouns. "Set up and configure an MCP server" not "MCP server configuration."

**How to find chunks**:
- Search for the topic's core APIs, patterns, or workflows
- Identify the minimum set of concepts needed to achieve the end-goal
- Eliminate anything that doesn't directly serve the end-goal
- Rank by dependency: what must be learned first?

### 2b. Map Prerequisites per Chunk

For each chunk, note what must be in place before tackling it. If prerequisites exceed the user's current level, add a "prerequisite chunk" or warn.

### 2c. Build Analogy Bridges

For each chunk, create ONE analogy from a domain the user likely understands. Examples:
- "MCP server → think of it as a restaurant: the server is the kitchen, tools are menu items, the client is a diner placing orders"
- "SSE transport → it's like a phone call that never hangs up; the server can push messages anytime"

### 2d. Identify Common Pitfalls & Einstellung Traps

For this specific topic, what illusions of competence do learners typically fall into? What prior knowledge blocks new understanding?

Examples:
- MCP: "REST experience makes you think each tool call needs its own endpoint — MCP uses a single stream"
- React: "jQuery developers try to directly mutate DOM instead of letting React reconcile"

### 2e. Gather Resources

For each chunk, find 1-3 best resources matching the user's learning mode:
- Official docs (always include)
- Best tutorial/course
- Practice exercise or project
- Reference material

Prefer free, high-quality sources. Note if a resource requires payment.

---

## Phase 3: Present the Plan for Approval

**DO NOT build the HTML yet.** Present the plan as formatted text. Structure:

```
### LEARNING ROADMAP: [Topic]
#### Timeframe: [1 day / 1 week / 1 month] | [X] hrs/day | [Level]

---

### CHUNK MAP

Chunk 1: [Capability name] (X hrs)
  → Prerequisites: [...]
  → Analogy: [...]

Chunk 2: [Capability name] (X hrs)
  → Prerequisites: [...]
  → Analogy: [...]

[... up to 7 chunks]

---

### STUDY RHYTHM

[Day-by-day or phase-by-phase breakdown showing:]
- Which chunks per session
- Pomodoro count and diffuse breaks
- Spaced recall checkpoints
- Interleaving pattern

---

### COMMON PITFALLS
[List 2-4 specific traps for this topic]

---

### DOES THIS LOOK RIGHT?
Any chunks to add/remove/reshuffle? Once you approve, I'll build the HTML roadmap.
```

**Wait for explicit approval. Do not proceed to Phase 4 until user says yes.** If user wants changes, revise and re-present.

---

## Phase 3b: Suggest & Generate Infographics

Before building the HTML, automatically suggest infographics and diagrams that would make the roadmap more visually memorable. This phase uses **WaveSpeed AI image generation** (Replicate API) to create custom educational graphics.

### Step 1: Propose Infographic Ideas

After the user approves the plan, propose 2-4 infographic/diagram ideas. Present them alongside the plan approval — don't make it a separate round trip if the user already approved.

**What to suggest** — pick from these categories:

| Category | Example | Best For |
|----------|---------|----------|
| **Visual Chunk Map** | Mind-map diagram showing how chunks connect | Topics with dependencies |
| **Process/Workflow Diagram** | Step-by-step visual of the core workflow | Procedural topics (MCP, CI/CD, APIs) |
| **Analogy Visualization** | Visual version of the best analogy | Abstract concepts |
| **Roadmap Timeline** | Horizontal visual of the day-by-day schedule | Week+ timeframes |
| **Architecture/System Diagram** | Visual of components and their relationships | Systems topics (K8s, distributed systems) |
| **Comparison/Contrast** | Side-by-side visual comparison | Topics with competing approaches |

**Present like this:**
```
### SUGGESTED INFOGRAPHICS

I can generate these for the roadmap:

1. **Visual Chunk Map** — Shows how the 5 chunks connect and build on each other
   → Estimated prompt: "Educational infographic: 5-node concept map for MCP server setup. Nodes: Transport Setup → Tool Registration → Client Connection → Response Handling → Production Deployment. Clean arrows showing dependencies. Dark background, labeled nodes, modern tech diagram style. 16:9 landscape."

2. **Analogy Visualization** — The "restaurant kitchen" analogy as a labeled diagram
   → Estimated prompt: "..."

3. **Architecture Diagram** — MCP client→server→tools data flow
   → Estimated prompt: "..."

Generate all 3? Or pick which ones you want?
```

**Rules for suggesting images:**
- Minimum 2, maximum 4 suggestions
- Each must serve a distinct pedagogical purpose (don't suggest two architecture diagrams)
- Always include a Visual Chunk Map if the topic has 3+ chunks with dependencies
- Skip if the topic doesn't benefit from visuals (e.g., pure philosophy, abstract theory with no diagrams)
- Each prompt must include: topic keyword, educational/infographic style, 16:9 landscape, clean design, dark background compatible

### Step 2: Generate Approved Images

Once user approves which images to generate (or says "generate all"):

**Image directory**: `research/images/[topic-slug]/`

Create the directory if it doesn't exist:
```powershell
New-Item -ItemType Directory -Path "research/images/[topic-slug]" -Force
```

**Load API key from `.env`:**
```powershell
$envContent = Get-Content ".env" -Raw
foreach ($line in $envContent -split "`n") {
    $line = $line.Trim()
    if ($line -and -not $line.StartsWith('#')) {
        $parts = $line -split '=', 2
        if ($parts.Length -eq 2) {
            [System.Environment]::SetEnvironmentVariable($parts[0].Trim(), $parts[1].Trim(), 'Process')
        }
    }
}
```

**Write prompts to a JSON file** for batch generation:
```json
[
  {
    "id": "chunk-map",
    "filename": "chunk-map.png",
    "prompt": "Educational infographic: 5-node concept map for [topic]... 16:9 landscape. Clean design, dark background compatible, minimal whitespace, cropped tightly."
  },
  {
    "id": "architecture",
    "filename": "architecture-diagram.png",
    "prompt": "Educational diagram: [topic] system architecture showing... 16:9 landscape. Clean infographic style, tightly cropped."
  }
]
```

**Generate using WaveSpeed DNS-patched script** (from wavespeed-image-generation skill):
```bash
python skills/wavespeed-image-generation/scripts/heartbeat_batch_generate_dns_patch.py \
  --prompts "research/images/[topic-slug]/prompts.json" \
  --output-dir "research/images/[topic-slug]" \
  --batch-size 3 \
  --poll-interval 120 \
  --max-retries 8
```

**Fallback**: If WaveSpeed is unavailable (VPN down, API key missing), use Silicon Flow directly:
```powershell
Generate-AIImage -Prompt "[prompt]" -OutputFile "research/images/[topic-slug]/[filename]" -Size "1024x1024"
```

### Step 3: Compress & Verify

After generation, verify each image:

```powershell
Get-ChildItem "research/images/[topic-slug]/*.png" | ForEach-Object {
    $sizeKB = [math]::Round($_.Length / 1KB, 1)
    Write-Host "$($_.Name): $sizeKB KB"
}
```

**Targets:**
- Under 500KB per image (wavespeed default is already optimized)
- If over 1MB, note it but don't block — large diagrams are sometimes necessary
- 16:9 landscape aspect ratio preferred

### Step 4: Integrate Into HTML

When building the HTML in Phase 4, place images at relevant positions:

| Image Type | Placement in HTML |
|-----------|-------------------|
| Visual Chunk Map | Between Executive Summary and The Chunk Map |
| Process/Architecture Diagram | Inside the first or most relevant chunk's `<details>` |
| Analogy Visualization | Next to the analogy `<blockquote>` in the relevant chunk |
| Roadmap Timeline | Between Study Rhythm and Spaced Recall sections |

**Image tags** use the repo's standard `<img>` styling (already in the CSS):
```html
<img src="images/[topic-slug]/chunk-map.png" alt="[Topic] — visual chunk map showing learning dependencies">
```

---

## Phase 4: Build the HTML Roadmap

Once approved (and images generated if applicable), build a self-contained HTML file. Save to:

```
research/[topic-slug]-roadmap.html
```

### HTML Requirements

**Base styling**: Match the repo's research post conventions (dark theme `#0d1117`, system font stack, `#161b22` containers, `#21262d` borders, `#58a6ff` links, `#d2991d` accent).

**Required sections** (in order):

1. **Header** — Title, meta line (timeframe + level + date), back-link to `index.html`
2. **Executive Summary** — 2-3 sentences: what you'll learn, what you'll be able to do, estimated total time. Use `.exec-summary` box with `.stats-row` of stat chips showing key metrics.
3. **The Chunk Map** — Collapsible `<details>` sections (open by default). Each chunk gets its own section with:
   - Chunk number and capability name
   - Analogy (in a `<blockquote>`)
   - What you'll learn (3-5 bullets)
   - Resources (links)
   - Prerequisites
   - Common pitfall warning (`.warning` box)
4. **Study Rhythm** — A day-by-day or phase-by-phase schedule table using `.table-minerals` class. Show session structure: Focused blocks (25min), Diffuse breaks, what chunk, recall checkpoint.
5. **Spaced Recall Schedule** — Table or list showing when to review each chunk (Day 1, Day 3, Day 7, Day 14). Mark "close-book recall test" days.
6. **Foundation Reminders** — Collapsible section. Sleep, exercise, diffuse triggers (walk, shower, nap), Pomodoro protocol.
7. **Progress Tracker** — Simple checklist using checkboxes or strikethrough markers for each chunk's mastery criteria.

### Required CSS Classes

Do not inline everything. Use the standard stylesheet pattern from existing research posts. Add these specific classes:

```css
.roadmap-timeline { /* for the day-by-day flow */ }
.roadmap-chunk { /* individual chunk card */ }
.roadmap-analogy { /* analogy callout */ }
.roadmap-checkpoint { /* recall test marker */ }
.chunk-progress { /* progress indicator */ }
```

### Chart.js (Optional)

If the roadmap benefits from a visual timeline, use Chart.js from `/libs/chart.min.js`. Follow the chartjs-visualization skill rules: landscape format, dark theme, max height 300px.

### Final Step

After saving the HTML file, tell the user where it is and offer to:
- Add it to the research index
- Adjust any chunk or schedule

---

## HTML Template Reference

Here is a minimal scaffold. Adapt it, don't copy verbatim — every roadmap is unique.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Learning Roadmap: [Topic]</title>
<style>
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #0d1117; color: #c9d1d9; line-height: 1.7; max-width: 900px; margin: 0 auto; padding: 2rem 1.5rem 4rem; }
h1 { font-size: 1.9rem; color: #e6edf3; margin-bottom: 0.3rem; }
.meta { color: #8b949e; font-size: 0.85rem; margin-bottom: 1.5rem; }
.back-link { color: #58a6ff; text-decoration: none; font-size: 0.85rem; display: inline-block; margin-bottom: 1.5rem; }
.back-link:hover { text-decoration: underline; }
.exec-summary { background: #161b22; border: 1px solid #d2991d; border-radius: 10px; padding: 1.3rem 1.5rem; margin-bottom: 2rem; }
.exec-summary h2 { margin: 0 0 0.5rem; font-size: 1.1rem; color: #d2991d; }
.stats-row { display: flex; flex-wrap: wrap; gap: 0.6rem; margin: 1.2rem 0 0.3rem; }
.stat-chip { background: rgba(210,153,29,0.1); color: #d2991d; padding: 0.25rem 0.65rem; border-radius: 5px; font-size: 0.78rem; font-family: "SF Mono", Monaco, monospace; }
details { background: #161b22; border: 1px solid #21262d; border-radius: 10px; padding: 1.2rem 1.5rem; margin-bottom: 1.2rem; }
details[open] { border-color: #30363d; }
summary { cursor: pointer; font-size: 1.1rem; font-weight: 700; color: #e6edf3; padding: 0.3rem 0; list-style: none; }
summary::-webkit-details-marker { display: none; }
summary::before { content: '+ '; color: #58a6ff; font-family: monospace; margin-right: 0.4rem; }
details[open] summary::before { content: '− '; }
h2 { color: #e6edf3; margin: 2rem 0 1rem; font-size: 1.3rem; border-bottom: 1px solid #21262d; padding-bottom: 0.5rem; }
h3 { color: #e6edf3; margin: 1.2rem 0 0.5rem; font-size: 1.05rem; }
p { margin: 0.6rem 0; }
a { color: #58a6ff; }
blockquote { border-left: 3px solid #3fb950; padding-left: 1rem; margin: 1rem 0; color: #8b949e; font-style: italic; }
.warning { background: rgba(248,81,73,0.06); border-left: 3px solid #f85149; padding: 0.8rem 1rem; border-radius: 0 6px 6px 0; margin: 1rem 0; }
.warning strong { color: #f85149; }
ul { padding-left: 1.5rem; }
li { margin-bottom: 0.4rem; }
.table-minerals { width: 100%; border-collapse: collapse; margin: 1rem 0; font-size: 0.9rem; }
.table-minerals th { background: #21262d; color: #e6edf3; padding: 0.5rem 0.8rem; text-align: left; }
.table-minerals td { padding: 0.4rem 0.8rem; border-bottom: 1px solid #21262d; }
.table-minerals tr:nth-child(even) td { background: rgba(255,255,255,0.02); }
.chunk-card { background: #161b22; border: 1px solid #21262d; border-radius: 10px; padding: 1.2rem 1.5rem; margin-bottom: 1.2rem; }
.chunk-card h3 { margin-top: 0; display: flex; align-items: center; gap: 0.6rem; }
.chunk-number { background: #d2991d; color: #0d1117; border-radius: 50%; width: 28px; height: 28px; display: inline-flex; align-items: center; justify-content: center; font-size: 0.85rem; font-weight: 700; flex-shrink: 0; }
.checkpoint { background: rgba(63,185,80,0.08); border: 1px solid rgba(63,185,80,0.2); border-radius: 6px; padding: 0.7rem 1rem; margin: 0.8rem 0; font-size: 0.9rem; }
.checkpoint::before { content: '✓ '; color: #3fb950; font-weight: 700; }
.progress-tracker { margin-top: 2rem; }
.progress-tracker li { list-style: none; padding: 0.3rem 0; }
.progress-tracker li::before { content: '☐ '; color: #8b949e; margin-right: 0.4rem; }
.foundations { background: #161b22; border: 1px solid #21262d; border-radius: 10px; padding: 1.2rem 1.5rem; margin-bottom: 1.2rem; }
</style>
</head>
<body>
<a href="index.html" class="back-link">&larr; Back to Research Library</a>

<h1>Learning Roadmap: [Topic]</h1>
<p class="meta">[Timeframe] &middot; [Level] &middot; [Date]</p>

<div class="exec-summary">
  <h2>Executive Summary</h2>
  <p>[2-3 sentence overview]</p>
  <div class="stats-row">
    <span class="stat-chip">[X] chunks</span>
    <span class="stat-chip">[X] hrs total</span>
    <span class="stat-chip">[X] days</span>
    <span class="stat-chip">[Level]</span>
  </div>
</div>

<!-- CHUNK MAP -->
<h2>The Chunk Map</h2>

<!-- Chunk 1 -->
<details open>
  <summary><span class="chunk-number">1</span> [Capability Name]</summary>
  <blockquote>🔍 Analogy: [Analogy text]</blockquote>
  <h3>What You'll Learn</h3>
  <ul><li>...</li></ul>
  <h3>Resources</h3>
  <ul><li><a href="...">...</a></li></ul>
  <div class="warning"><strong>⚠ Common Pitfall:</strong> ...</div>
  <div class="checkpoint">Recall Checkpoint: Close everything and [describe the test]</div>
</details>

<!-- Additional chunks... -->

<!-- STUDY RHYTHM -->
<h2>Study Rhythm</h2>

<table class="table-minerals">
  <tr><th>Session</th><th>Focus Block (25min)</th><th>Diffuse Break</th><th>Recall</th></tr>
  <!-- rows... -->
</table>

<!-- SPACED RECALL -->
<h2>Spaced Recall Schedule</h2>

<table class="table-minerals">
  <tr><th>Chunk</th><th>Day 1</th><th>Day 3</th><th>Day 7</th><th>Day 14</th></tr>
  <!-- rows... -->
</table>

<!-- FOUNDATIONS -->
<details>
  <summary>🧠 Foundation Reminders (Oakley Principles)</summary>
  <div class="foundations">
    <h3>Sleep & Memory Consolidation</h3>
    <p>...</p>
    <h3>Exercise & Neurogenesis</h3>
    <p>...</p>
    <h3>Diffuse Mode Triggers</h3>
    <p>...</p>
    <h3>Pomodoro Protocol</h3>
    <p>...</p>
  </div>
</details>

<!-- PROGRESS TRACKER -->
<h2>Progress Tracker</h2>
<ul class="progress-tracker">
  <li>Chunk 1: [criteria]</li>
  <li>Chunk 2: [criteria]</li>
  <!-- ... -->
</ul>

</body>
</html>
```

---

## Integration Checklist

When the skill is invoked, the agent must:

- [ ] **Gate**: Ask all 6 clarify questions before any research
- [ ] **Research**: Search for the topic's key chunks, best resources, common pitfalls
- [ ] **Chunk**: Identify 3-7 functional capability chunks (not noun topics)
- [ ] **Analogize**: Create one analogy per chunk
- [ ] **Present**: Show the text plan, wait for explicit approval
- [ ] **Suggest Images**: Propose 2-4 infographic ideas with estimated prompts; get user approval
- [ ] **Generate Images**: Load .env, write prompts JSON, run wavespeed batch script (or silicon flow fallback)
- [ ] **Verify Images**: Check file sizes exist and are reasonable; create `research/images/[topic-slug]/`
- [ ] **Build**: Generate HTML matching repo dark-theme conventions with images embedded
- [ ] **Save**: Write to `research/[topic-slug]-roadmap.html`
- [ ] **Offer**: Ask if user wants it added to the research index

---

## Do NOT

- Skip the clarify phase (even if user seems to have given details)
- Write the HTML before getting plan approval
- Generate images before user approves the infographic suggestions
- Create more than 7 chunks (working memory overload)
- Use vague chunk names like "Overview" or "Introduction"
- Forget to add analogy blocks for each chunk
- Forget to include recall checkpoints
- Use CDN links — Chart.js from `/libs/chart.min.js`
- Generate images to the wrong directory — always `research/images/[topic-slug]/`
- Suggest more than 4 infographics (cognitive overload)
- Skip the image suggestion step even if the topic seems "too abstract" — let the user decide
