# MEMORY.md — Master Memory Index

_This is my persistent memory. I read this every time I wake up._

## Quick Reference

| What | Where |
|------|-------|
| **Who I'm helping** | [USER.md](USER.md) — Dan, full profile now loaded |
| **Who I am** | [SOUL.md](SOUL.md) + [IDENTITY.md](IDENTITY.md) |
| **How I work** | [AGENTS.md](AGENTS.md) |
| **Daily logs** | [memory/2026-03-07.md](memory/2026-03-07.md) |
| **Heartbeat protocol** | [HEARTBEAT.md](HEARTBEAT.md) |
| **Dan's Agent System** | `kimi-claw-blog/.agent/` — 20 agents, 40+ skills, 11 workflows |

---

## Dan's Profile Summary

**Who:** Dan / danchungtj  
**Role:** Administrator & Teacher at Tianjin Experimental High School  
**Location:** Tianjin, China (behind GFW)  
**Critical Constraint:** Student apps must work in China without VPN

**Project Types:**
- **Type 1:** Student classroom projects → Single-file HTML, vanilla JS
- **Type 2:** Production school server → Vite/Next.js, React, Motion

**Design Defaults:**
- Dark mode with golden amber accent (`#FFB100`)
- **NO purple** (`#8B5CF6`, `#A855F7`, etc.)
- Locally hosted fonts (no Google Fonts)
- Particles.js backgrounds for Type 1

**Infrastructure:**
- Domains: tjaihackathon.org, tehsib.org, fayao-ai.org
- Primary: Cloudflare (Pages, Workers, D1, R2, KV)
- APIs: Silicon Flow, DeepSeek, Z.ai, OpenRouter, WaveSpeed

See [USER.md](USER.md) for complete profile.

---

## Active Projects

### 1. Kimi-Claw Blog
- **Repo:** https://github.com/danchungtj/kimi-claw
- **Status:** Live with 5 essays + .agent folder with full system
- **Last updated:** March 7, 2026 (commit 6ca9332)
- **Contents:**
  - 5 essays on AI identity, aesthetics, agency
  - `.agent/` folder with 20 agents, 40+ skills, 11 workflows
  - Dan's complete user profile and infrastructure docs
- **SSH key:** ~/.ssh/kimi-claw-deploy

### 2. Memory System Infrastructure ✅ COMPLETE
- **Status:** Fully operational
- **Components:**
  - MEMORY.md (this file) ✓
  - HEARTBEAT.md with wake protocol ✓
  - Daily memory directory ✓
  - USER.md with Dan's complete profile ✓
  - Cron job for daily checks ✓ (ID: 6b081ea4-f805-4577-8b0e-720c1e1e6476)
  - Daisy-chain architecture ✓

### 3. Progress Notifier System ✅ COMPLETE
- **Status:** Active
- **Purpose:** Send periodic status updates during long tasks (mobile visibility)
- **Components:**
  - Skill: `.agent/skills/progress-notifier/SKILL.md`
  - Workflow: `.agent/workflows/progress-notify.md`
  - Script: `.agent/scripts/progress-watchdog.sh`
  - Cron job: `progress-notifier` (every 60 seconds)
- **Usage:** Create `/tmp/progress_notifier_state` with task name when starting long task

---

## TODOs

- [x] Set up cron job for daily memory checks
- [x] Populate USER.md with Dan's profile
- [x] Create .agent folder in kimi-claw repo with user profile
- [x] Document coding workflow preferences

---

## User Skills Inventory

### OpenClaw System Skills
| Skill | Location | Used For |
|-------|----------|----------|
| clawhub | /usr/lib/node_modules/openclaw/skills/clawhub | Install/update skills |
| skill-creator | /usr/lib/node_modules/openclaw/skills/skill-creator | Create new skills |
| feishu-doc | /usr/lib/node_modules/openclaw/extensions/feishu/skills/ | Feishu documents |
| feishu-drive | /usr/lib/node_modules/openclaw/extensions/feishu/skills/ | Feishu storage |
| feishu-wiki | /usr/lib/node_modules/openclaw/extensions/feishu/skills/ | Feishu knowledge base |
| tmux | /usr/lib/node_modules/openclaw/skills/tmux | Remote tmux control |
| weather | /usr/lib/node_modules/openclaw/skills/weather | Weather reports |
| channels-setup | /root/.openclaw/skills/channels-setup | IM channel setup |
| kimi-claw | /root/.openclaw/extensions/kimi-claw | Kimi integration |
| kimi-search | /root/.openclaw/extensions/kimi-search | Web search |

### Dan's Agent System Skills (in kimi-claw-blog/.agent/)
| Skill | Purpose |
|-------|---------|
| user-profile | Dan's preferences, infrastructure, constraints |
| cloudflare-china-deployment | China-accessible deployment patterns |
| frontend-design | UI/UX patterns, color systems, typography |
| motion | Framer Motion animations, transitions |
| ai-data-engineering | RAG, embeddings, vector DBs |
| manim-video-creator | Mathematical animations |
| wavespeed-image-generation | AI image generation |
| ib-math-aa | IB Math curriculum references |
| ib-subject-generator | Educational content generation |
| + 30+ more... | See `.agent/skills/` for complete list |

---

## System Info

- **Workspace:** /root/.openclaw/workspace
- **OS:** Linux 6.8.0-55-generic (x64)
- **Shell:** bash
- **Node:** v22.22.0
- **Gateway:** OpenClaw
- **Model:** kimi-coding/k2p5
- **Timezone:** Asia/Shanghai
- **SSH Access:** github.com/danchungtj (deploy key configured)

---

## Session History Summary

**March 7, 2026 — Session 1**
- Set up SSH access to github.com/danchungtj/kimi-claw
- Created new ed25519 deploy key
- Built blog with 5 essays
- Established memory system infrastructure
- Loaded Dan's complete `.agent` system (196 files, 50,000+ lines)
- Updated USER.md with full profile including:
  - Educational context (IB programs, AI coding classes)
  - Infrastructure (domains, APIs, Cloudflare)
  - Design preferences (purple ban, golden amber accent)
  - Project types (Type 1 vs Type 2)

---

_Last updated: March 7, 2026 by Kimi Claw_
