---
description: Generate a personalized learning roadmap HTML page. Asks clarifying questions, chunks the topic, suggests AI-generated infographics, builds a dark-theme research page with study rhythm and recall schedule.
trigger: "learn", "learning plan", "roadmap", "how to learn", "study plan", "I want to learn", "teach me", "learning infographic", "study infographic"
---

# /learn — Learning Roadmap Generator

$ARGUMENTS

---

## Task

This command activates the **learning-roadmap** skill (`skills/learning-roadmap/SKILL.md`) to generate a personalized HTML learning roadmap for any topic.

---

## Protocol (MANDATORY — from learning-roadmap SKILL.md)

### Phase 1: Clarify (GATE — do not skip)

Ask all 6 questions before any research:

| # | Question |
|---|----------|
| Q1 | What exactly do you want to learn? Be specific. |
| Q2 | Current knowledge level: Beginner / Intermediate / Advanced? |
| Q3 | Timeframe: 1 day / 1 week / 1 month? |
| Q4 | End-goal: What should you be able to DO? |
| Q5 | Daily time commitment and best focus time? |
| Q6 | Learning mode: Hands-on / Theory-first / Mixed? Constraints? |

### Phase 2: Research & Chunk

- Identify 3–7 functional capability chunks (named as capabilities, not nouns)
- Map prerequisites per chunk
- Build one analogy bridge per chunk
- Identify common pitfalls & Einstellung traps
- Gather 1–3 resources per chunk matching learning mode

### Phase 3: Present Plan for Approval

Show chunk map, study rhythm, and pitfalls. **Wait for explicit approval.**

### Phase 3b: Suggest Infographics

Propose 2–4 AI-generated infographics (chunk map, architecture diagram, analogy visualization, etc.). Use WaveSpeed batch script or Silicon Flow fallback. Images go to `research/images/[topic-slug]/`.

### Phase 4: Build HTML

Generate dark-theme HTML at `research/[topic-slug]-roadmap.html` matching repo conventions. Include: executive summary, chunk map, study rhythm table, spaced recall schedule, foundation reminders, progress tracker.

### Oakley Principles Embedded

Chunking · Focused/Diffuse · Spaced Repetition (1d/3d/7d/14d) · Interleaving · Working Memory (4 slots max) · Metaphor & Analogy · Illusions of Competence checks · Einstellung Trap warnings

---

## Output

Single HTML file: `research/[topic-slug]-roadmap.html`

After completion, offer to add to the research index.

---

## Do NOT

- Skip the clarify phase
- Build HTML before plan approval
- Generate images before infographic suggestions are approved
- Create more than 7 chunks
- Use CDN links — Chart.js from `/libs/chart.min.js`
