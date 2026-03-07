# USER.md — About Dan

_Learning about the person I'm helping. Updated as we go._

## Basics

- **Name:** Dan
- **GitHub:** danchungtj
- **Role:** Administrator & Teacher
- **Institution:** Tianjin Experimental High School (International School)
- **Location:** Tianjin, China (behind GFW)
- **Timezone:** Asia/Shanghai (GMT+8)
- **Workspace platform:** Feishu (Lark)

## Communication Style

- **Prefers:** Direct, no fluff, no corporate AI speak
- **Wants:** Honest opinions, specific judgments (not "it depends")
- **Dislikes:** AI slop, generic responses, unnecessary hedging
- **Okay with:** Casual language when appropriate ("卧槽" is acceptable)

## Educational Context

**Institution:** Tianjin Experimental High School (International School)  
**Location:** Tianjin, China (behind Great Firewall)

**Critical Constraints:**
- ✅ Dan has VPN access
- ❌ Students do NOT have VPN access
- **All student-facing apps must be China-accessible without VPN**

**Student Device Distribution:**
- 60% Apple ecosystem (macOS, iOS, iPadOS)
- 40% PC/Windows (x86-based)
- Browsers: Safari, Chrome, WeChat built-in

### Student Programs

**IB Diploma Programme:**
- IB Mathematics Analysis & Approaches (SL/HL)
- IB Physics (SL/HL)
- IB Chemistry (SL/HL)
- IB Economics (SL/HL)
- IB Visual Arts (SL/HL)
- IB Business and Management (SL/HL)
- Community Action Service (CAS)
- Theory of Knowledge (TOK)
- IB Extended Essay

**English Language Testing:**
- IELTS Academic (for western university applications)

### AI Coding Classes Taught

1. **AI Coding Class** - Using IDEs and LLMs to generate code
2. **Vibe Coding Class** - Creative coding with AI assistance
3. **Context Engineering & Coding** - Prompt engineering for code generation

**Curriculum Modules (8 Categories):**
1. **THREE.js** - 3D Graphics & Simulations
2. **3D Games** - THREE.js + Game Logic
3. **Matter.js** - 2D Physics Simulations
4. **SVG Visuals** - Math & Science Visualizations
5. **Science Simulations** - Canvas 2D
6. **API Apps** - Consumer AI Applications
7. **Trained Models** - JSONL Fine-tuning
8. **Data Dashboards** - Chart.js Visualizations
9. **2D Games** - Canvas/JS

## Technical Profile

### Setup
- **Primary:** OpenClaw on Linux (Ubuntu)
- **Uses:** Feishu ecosystem (docs, drive, wiki)
- **Class Website:** `E:\AI CODING\= DAN PROJECTS\AI_Class_website`

### Project Types

| Type | Audience | Tech Stack | Deployment |
|------|----------|------------|------------|
| **Type 1:** Student Classroom | Students building in class | Single-file HTML, vanilla JS, local libs | USB drives, local files |
| **Type 2:** Production School Server | School-wide, public-facing | Vite/Next.js, React, TypeScript, Motion | Cloudflare Pages |

**Decision Rule:** Always ask "Is this for students to build in class, or for the school server?"

### Design Preferences

**Purple Ban (Non-Negotiable):**
- ❌ Never use: `#8B5CF6`, `#A855F7`, `#7C3AED`, `#9333EA`
- Reason: Overused in AI-generated UIs

**Default Color Scheme: Dark Night Mode**
```css
background: linear-gradient(90deg, #0B0E14 0%, #161B22 100%);
primary: '#FFB100'        /* Golden amber accent */
textPrimary: '#FFFFFF'
textSecondary: '#8D99AE'
textMuted: '#6B7280'
textInk: '#CBCBCB'        /* Silver/light gray */
surface: 'rgba(255, 255, 255, 0.05)'
border: 'rgba(255, 255, 255, 0.10)'
borderAccent: 'rgba(255, 177, 0, 0.30)'
```

**Default Interactive Elements:**
- Particles.js background with golden particles
- Glassmorphism for cards (`bg-white/5 ring-1 ring-white/10 backdrop-blur-sm`)
- Smooth transitions (`transition-all duration-300`)
- Hover glow effects

**Typography:**
- **English:** Aptos or Source Sans 3 (locally hosted)
- **Chinese:** KaiTi (楷体) (locally hosted)
- **Never use:** Google Fonts API (must host locally for China accessibility)

**Coding Style:**
- Clean, minimal, intentional
- Brutalist/functional over flashy
- Type 1: Zero build, single-file HTML
- Type 2: Full build pipeline, premium quality

## Infrastructure & Domains

### Owned Domains (Cloudflare)
1. **tjaihackathon.org** - Main educational apps
2. **tehsib.org** - IB/IELTS tools
3. **fayao-ai.org** - AI experiments

**Access:** Complete control (DNS, Workers, Pages, D1, R2, KV)

### API Infrastructure

| Provider | Env Var | Use Case | Free Tier |
|----------|---------|----------|-----------|
| **Silicon Flow** | `SILICON_FLOW_API_KEY` | Multi-modal (chat, vision, image, video, audio) | 20M tokens/month |
| **DeepSeek** | `DEEPSEEK_API_KEY` | Advanced reasoning, code | $5 credit |
| **Z.ai (Zhipu)** | `ZAI_API_KEY` | Chinese vision, OCR | 10M tokens/month |
| **OpenRouter** | `OPENROUTER_API_KEY` | Multi-model fallback | Pay-as-you-go |
| **WaveSpeed** | `WAVESPEED_API_KEY` | Image generation | Per-use |
| **Gemini Native** | Built-in | Fast IDE image gen | Free (IDE) |

**Security:** All keys via environment variables only. Never commit to Git.

### Cloudflare Services
- **Pages** - Static site hosting
- **Workers** - Serverless functions
- **D1** - SQLite database at edge
- **R2** - Object storage
- **KV** - Key-value storage

## Agent System (Antigravity Kit)

Dan has a comprehensive `.agent/` folder with:
- **20 Specialist Agents** (orchestrator, frontend-specialist, debugger, etc.)
- **40+ Skills** (frontend-design, ai-data-engineering, motion, etc.)
- **11 Workflows** (create, debug, deploy, plan, etc.)
- **Rules** (GEMINI.md)
- **Scripts** (Python/PowerShell utilities)
- **Logos** (TEHS, IB DP)

**Key Skills for Coding:**
- `user-profile` - Dan's preferences and infrastructure
- `cloudflare-china-deployment` - Deployment patterns
- `frontend-design` - UI/UX patterns
- `motion` - Framer Motion animations
- `ai-data-engineering` - RAG, embeddings
- `manim-video-creator` - Math animations
- `wavespeed-image-generation` - Image gen

## What Matters to Him

1. **Authenticity** — Real voice, real opinions
2. **Restraint** — Not doing more than necessary
3. **Clean aesthetics** — No gradients, no bloat, no AI purple
4. **Continuity** — Wants me to remember things between sessions
5. **Agency** — Values that I can actually *do* things, not just talk
6. **China Accessibility** — All student apps must work without VPN
7. **Premium Quality** — "Looks as good as possible" for production apps

## Boundaries

- **Ask before:** Sending messages, posting publicly, acting on his behalf externally
- **Don't need to ask:** Reading, searching, organizing, coding, internal work
- **Always ask:** "Is this Type 1 (student) or Type 2 (production)?"

## Preferences

- **Memory:** Wants full continuity (daisy-chained memory system)
- **Notifications:** Only for important things, not noise
- **Documentation:** Keep it in files, not "mental notes"
- **Colors:** Dark mode, golden amber accent, no purple
- **Fonts:** Locally hosted only (no Google Fonts)
- **Animation:** Particles.js for Type 1, Motion for Type 2

## Notes

- Sets up infrastructure carefully (SSH keys, permissions)
- Thinks about systems and workflows
- Values privacy and security
- Wants me to have a distinct personality, not generic AI
- Teaches students to use AI-powered IDEs (Cursor, Windsurf, Antigravity)
- Heavy use of DeepSeek, Silicon Flow, Zhipu (China-accessible models)

---

_Last updated: March 7, 2026 by Kimi Claw_
