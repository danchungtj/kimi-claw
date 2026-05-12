# Memory: Genesis Mission Research & AGENTS.md Setup

**Date:** 2026-05-12
**Session Duration:** Afternoon

---

## What Was Researched

### Genesis Mission Investigation
- **China Social Credit System → Israel Biometric Surveillance**
  - Original text incorrectly referenced China's social credit system in Scenario 2
  - Debunked: Israel operates biometric surveillance infrastructure in Gaza/West Bank (proven, in place for years)
  - Replaced with accurate reference to Israel's population databases, movement tracking, algorithmic risk scoring

- **Most Likely Near-Term Application**
  - Added to executive summary as standalone paragraph
  - Connects Genesis Mission to Israeli surveillance model as template

- **Ellison Connection**
  - Larry Ellison: Oracle founder, 2nd richest person, largest private IDF donor ($26M+)
  - Oracle runs "Sovereign Cloud" for Israeli government/defense
  - Palantir: Genesis Mission partner, signed Strategic Partnership with Israeli MoD Jan 2024 for "war-related missions"
  - Oracle + Palantir joint defense ecosystem (Palantir AI runs on Oracle Cloud Infrastructure)
  - Key argument: Genesis Mission IS that infrastructure scaled to US population

### Sources Used
- MintPress News: "Israel's Biggest US Donor Now Owns CBS"
- Libertarian Institute: "Zionist Billionaire Larry Ellison is Colonizing the Corridors of Power"
- OpenIntel UK: "Palantir and the Israeli State"

---

## What Was Created

1. **research/genesis-mission.html** — Updated with Israel surveillance reference in exec summary + Scenario 2
2. **AGENTS.md** — New repository guidelines file (canonical, at repo root)
3. **skills/** — Merged all skills from `.agent/skills/` → `/skills/` (single canonical location)
4. **Asset generation skills** — Updated ai-image-generator, ai-audio-generator, ai-video-generator with `.env` loading pattern

---

## What Was Learned (Dan's Preferences Revealed)

### Hard Rules Established
1. **No CDNs** — Use `/libs` folder for all JS/CSS dependencies
2. **Don't push unless asked** — Work locally, push on command
3. **Progress updates during long tasks** — Dan doesn't want to think it's hung
4. **Sources required in research** — Every factual claim needs citation
5. **Invoke skills before specialized work** — Use Skill tool, not manual instructions
6. **Codify rules immediately** — When Dan states a rule/preference, add to AGENTS.md right away

### Workflow Preferences
1. **Question-driven research** — Clarify before diving, confirm direction, iterate in stages
2. **Post-MVP checklist** — After push, ask about: (1) memory artifacts, (2) new skills, (3) codify rules
3. **Memory system** — Log after each MVP push to `/memories/`
4. **Check memories at project start** — Avoid duplication, build on previous work
5. **Ask before creating skills** — Don't create unilaterally

### Repository Structure Established
- Single skills folder: `/skills/` (merged from `.agent/skills/`)
- Memory logs: `/memories/` (new)
- Dependencies: `/libs/` (local, never CDN)
- AGENTS.md at root for Trae IDE context

### API Key Management
- All API keys in `.env` at project root
- Asset generation skills load env vars before using API keys
- Keys: SILICON_FLOW_API_KEY, WAVESPEED_API_KEY, DEEPSEEK_API_KEY, ZAI_API_KEY, OPENROUTER_API_KEY

---

## Next Steps / Unresolved Threads

- [ ] Create `/memories/` folder structure
- [ ] Potential follow-up: Oracle's role in MHS GENESIS migration to NSA
- [ ] Potential follow-up: Palantir's "Immigration OS" contract ($30M) — connects to domestic surveillance
- [ ] Potential follow-up: David Ellison (Larry's son) now controls CBS — media consolidation angle

---

## Dan's Profile Summary (Updated)

| Attribute | Value |
|-----------|-------|
| Role | Administrator & Teacher, Tianjin Experimental High School |
| Location | Tianjin, China (behind GFW) |
| Communication | Direct, no fluff, data-driven |
| VPN | Has VPN; students do NOT |
| Content Type | Research (sourced), educational (IB), posts |
| Tech Stack | Static HTML, vanilla JS, local deps in `/libs/` |
| Skills | 28 skills in `/skills/` (single canonical folder) |