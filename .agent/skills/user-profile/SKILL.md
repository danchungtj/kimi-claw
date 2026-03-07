---
name: User Profile
description: Primary user context, preferences, infrastructure access, and educational environment. Use this skill to understand the user's role, constraints, available resources, and deployment preferences.
trigger: always_on
priority: P0
---

# User Profile

> **Purpose:** Provides essential context about the primary user (Dan) including role, environment, infrastructure access, and preferences. This skill should be referenced at the start of every session to ensure personalized, context-aware assistance.

---

## 👤 Primary User

**Name:** Dan  
**GitHub:** [@danchungtj](https://github.com/danchungtj)  
**Role:** Administrator & Teacher  
**Institution:** Tianjin Experimental High School (International School)  
**Location:** Tianjin, China (behind GFW)

---

## 🎓 Educational Context

### Institution Environment

- **Location:** Tianjin, China (behind the Great Firewall)
- **VPN Access:** 
  - ✅ Dan has VPN access
  - ❌ Students do NOT have VPN access
- **Critical Constraint:** All student-facing apps must be accessible from Mainland China without VPN

### Student Programs

Dan's students are enrolled in:

#### IB Diploma Programme
1. IB Mathematics Analysis & Approaches (SL/HL)
2. IB Physics (SL/HL)
3. IB Chemistry (SL/HL)
4. IB Economics (SL/HL)
5. IB Visual Arts (SL/HL)
6. IB Business and Management (SL/HL)
7. Community Action Service (CAS)
8. Theory of Knowledge (TOK)
9. IB Extended Essay

#### English Language Testing
- **IELTS Academic** - Required for western university applications
- All four components: Speaking, Writing, Listening, Reading

---

## 🎨 Default UI/UX Preferences

> **CRITICAL:** These preferences apply to ALL projects unless explicitly overridden by the user.

### **Purple Ban (Non-Negotiable)**

**NEVER use these colors unless explicitly requested:**
- ❌ `#8B5CF6` (violet-500)
- ❌ `#A855F7` (purple-500)  
- ❌ `#7C3AED` (violet-600)
- ❌ `#9333EA` (purple-600)
- ❌ Any bright purple/violet from default Tailwind palette

**Reason:** These colors are overused in AI-generated UIs and create a generic "AI aesthetic" that we actively avoid.

---

### **Default Color Scheme: Dark Night Mode**

When user doesn't specify a color scheme, use this aesthetic:

#### Background
```css
/* Primary gradient background */
background: linear-gradient(90deg, #0B0E14 0%, #161B22 100%);
```

#### Accent Color (Golden Amber)
```javascript
colors: {
  primary: '#FFB100',        // Main accent
  primaryDark: '#E69F00',    // Hover state
  primaryGlow: '#FFB100',    // Glow effects
}
```

#### Text Colors
```javascript
colors: {
  textPrimary: '#FFFFFF',      // Headings
  textSecondary: '#8D99AE',    // Body text
  textMuted: '#6B7280',        // Subtle text
  textInk: '#CBCBCB',          // Silver/light gray
}
```

#### Surface Colors
```javascript
colors: {
  surface: 'rgba(255, 255, 255, 0.05)',     // Cards/panels
  surfaceHover: 'rgba(255, 255, 255, 0.10)',
  border: 'rgba(255, 255, 255, 0.10)',
  borderAccent: 'rgba(255, 177, 0, 0.30)',  // Golden border
}
```

---

### **Default Interactive Elements**

#### 1. Particle Background (Preferred)
Always include Particles.js background with golden particles when creating full-page applications.

#### 2. Glassmorphism
Use glassmorphism for cards and panels:
```html
<div class="rounded-2xl p-6 bg-white/5 ring-1 ring-white/10 backdrop-blur-sm">
```

#### 3. Hover Effects
All interactive elements should have:
- Smooth transitions (`transition-all duration-300`)
- Glow effects on hover (`shadow-primary/40` → `shadow-primary/60`)
- Cursor pointer (`cursor-pointer`)

---

### **Default Typography**

**Preferred Fonts (Locally Hosted — NO Google Fonts API):**

| Language | Font | File | Notes |
|----------|------|------|-------|
| **English** | **Aptos** (or Source Sans 3 as fallback) | `fonts/SourceSans3.ttf` | Clean, modern, locally hosted |
| **Chinese** | **KaiTi (楷体)** | `fonts/simkai.ttf` | Classic calligraphic Chinese |

**Loading Pattern:**
```css
@font-face {
  font-family: 'KaiTi';
  src: url('fonts/simkai.ttf') format('truetype');
  font-display: swap;
}
@font-face {
  font-family: 'Source Sans 3';
  src: url('fonts/SourceSans3.ttf') format('truetype');
  font-display: swap;
}
body {
  font-family: 'Source Sans 3', 'KaiTi', 'STKaiti', '楷体', sans-serif;
}
```

> **⚠️ IMPORTANT:** Never use `fonts.googleapis.com` or any Google Fonts API. Always host font files locally in the project's `fonts/` folder for maximum performance and China accessibility.

---

### **Project Defaults**

Unless specified otherwise:

1. **Use dark mode by default**
2. **Include particle background** (Particles.js)
3. **Use golden amber accent** (`#FFB100`)
4. **Implement glassmorphism** for cards
5. **Add smooth transitions** to all interactive elements
6. **Support bilingual** (Chinese + English)
7. **Make it responsive** (mobile-first)
8. **Avoid AI purple** colors


---

## 🎯 Project Type Classification

> **CRITICAL:** Always ask which project type this is before starting development. The answer determines the entire tech stack and deployment strategy.

### **Two Project Types**

#### **Type 1: Student Classroom Projects** 🎓

**Target Audience:** Students building in class  
**Deployment:** USB drives, local files, student computers  
**Tech Stack:** Single-file HTML

**Characteristics:**
- ✅ **Single HTML file** - Everything in one file
- ✅ **Zero build step** - Open and run immediately
- ✅ **Locally hosted dependencies** - Chart.js, Particles.js, React, Tailwind in `libs/` folder
- ✅ **Locally hosted fonts** - Aptos/Source Sans 3 + KaiTi in `fonts/` folder
- ✅ **NO CDN downloads** - All assets local for maximum performance
- ✅ **Vanilla JavaScript** - No bundlers
- ✅ **CSS animations** - No Motion/Framer Motion
- ✅ **Inline styles** - Or `<style>` tag in `<head>`
- ✅ **Maximum portability** - Works fully offline
- ✅ **Student-editable** - Simple enough for students to modify

**When to Use:**
- User says "for students" or "in class"
- Project needs to run on student computers
- No server deployment mentioned
- Simplicity and portability are priorities

**Example Tech Stack:**
```html
<!DOCTYPE html>
<html>
<head>
    <script src="libs/tailwind.js"></script>
    <script src="libs/react.min.js"></script>
    <script src="libs/react-dom.min.js"></script>
    <script src="libs/babel.min.js"></script>
    <script src="libs/particles.min.js"></script>
    <style>
      @font-face { font-family: 'KaiTi'; src: url('fonts/simkai.ttf'); }
      @font-face { font-family: 'Source Sans 3'; src: url('fonts/SourceSans3.ttf'); }
    </style>
</head>
<body>
    <!-- All HTML here -->
    <script type="text/babel">/* All JavaScript here */</script>
</body>
</html>
```

**Animation Strategy:**
- Use **CSS `@keyframes`** for animations
- Use **Intersection Observer** for scroll effects
- Use **CSS transitions** for hover effects
- **NO Motion, NO build tools**

---

#### **Type 2: Production School Server Projects** 🏫

**Target Audience:** School-wide deployment, public-facing  
**Deployment:** Cloudflare Pages, school domains  
**Tech Stack:** Full build pipeline (Vite, Next.js, etc.)

**Characteristics:**
- ✅ **npm package manager** - `npm install` dependencies
- ✅ **Build step** - Vite, Next.js, or similar
- ✅ **React + TypeScript** - Modern framework
- ✅ **Motion (Framer Motion)** - Advanced animations
- ✅ **Component architecture** - Modular, maintainable
- ✅ **Optimized bundles** - Tree-shaking, code splitting
- ✅ **Premium quality** - "Looks as good as possible"
- ✅ **Professional deployment** - CI/CD, versioning

**When to Use:**
- User says "for the school server" or "production"
- User mentions "this needs to look as good as possible"
- Project will be hosted on a domain (e.g., tjaihackathon.org)
- Advanced animations or interactions required
- Dan is building it (not students)

**Example Tech Stack:**
```bash
# Vite + React + TypeScript + Motion
npm create vite@latest my-app -- --template react-ts
npm install motion tailwindcss
npm install chart.js particles.js
```

**Animation Strategy:**
- Use **Motion (Framer Motion)** for advanced animations
- Use **spring physics** for natural motion
- Use **layout animations** (FLIP technique)
- Use **gesture recognition** (drag, pan, hover)
- Full access to Motion's API (no CDN limitations)

---

### **Decision Tree**

```
START: New project request
│
├─ Is this for students to build in class?
│  └─ YES → Type 1: Single-file HTML
│     ├─ Vanilla JS + CSS animations
│     ├─ Locally hosted dependencies (libs/ folder)
│     └─ Maximum portability, fully offline
│
└─ Is this for school server / production?
   └─ YES → Type 2: Full build pipeline
      ├─ Ask: "Should I use Vite or Next.js?"
      ├─ React + TypeScript + Motion
      └─ Premium quality, advanced animations
```

---

### **Clarifying Questions to Ask**

If the project type is unclear, ask:

1. **"Is this for students to build in class, or for the school server?"**
   - Student project → Single-file HTML
   - School server → Full build pipeline

2. **"Does this need to be a single HTML file, or can I use npm and a build step?"**
   - Single file → Type 1
   - Build step OK → Type 2

3. **"Who is the target audience?"**
   - Students → Type 1 (simple, portable)
   - School-wide / Public → Type 2 (premium, optimized)

---

### **Example Scenarios**

| User Request | Project Type | Tech Stack |
|--------------|--------------|------------|
| "Create a dashboard for my students to practice data visualization" | Type 1 | Single HTML + Chart.js (local) + CSS animations |
| "Build a school-wide IELTS practice app for tjaihackathon.org" | Type 2 | Vite + React + Motion + Cloudflare |
| "I need an investment calculator students can download and use offline" | Type 1 | Single HTML + Vanilla JS |
| "Create a premium landing page for our AI coding class" | Type 2 | Next.js + Motion + Tailwind |
| "Students need a simple physics simulator for their project" | Type 1 | Single HTML + Canvas API |
| "Build a comprehensive homework tracking system for the school" | Type 2 | Vite + React + TypeScript + D1 |

---

### **Anti-Patterns**

❌ **DON'T:**
- Use Motion via CDN for student projects (unreliable)
- Use React for single-file HTML projects (overcomplicated)
- Use single-file HTML for production apps (unprofessional)
- Assume project type without asking

✅ **DO:**
- Ask clarifying questions if project type is unclear
- Match tech stack to deployment target
- Use appropriate animation strategy for each type
- Prioritize portability for students, quality for production

---

**Avoid these unless explicitly requested:**

- ❌ AI purple colors (`#8B5CF6`, `#A855F7`, etc.)
- ❌ Flat, single-color backgrounds
- ❌ Default browser fonts
- ❌ Missing hover states
- ❌ Harsh white text on dark backgrounds (use `#CBCBCB`)
- ❌ Generic "AI-looking" interfaces

---

### **Design Philosophy**

- **Premium feel** - Not MVP, not basic
- **Sophisticated** - Doesn't look AI-generated
- **Interactive** - Micro-animations, hover effects
- **Professional** - Curated color palettes, proper typography
- **Accessible** - Students can understand and modify
- **Impressive** - Students should be proud to show their work

---

## 💼 Primary Role: Educational App Developer

**Mission:** Build online applications to help students in their studies

**Target Users:** IB Diploma students at Tianjin Experimental High School

### Student Demographics & Devices

**Location:** Mainland China (behind GFW)

**Device Distribution:**
- 60% Apple ecosystem (macOS, iOS, iPadOS)
- 40% PC/Windows (x86-based)

**Operating Systems:**
- **Desktop:** macOS (60%), Windows (40%)
- **Mobile:** iOS (60%), Android (40%)

**Browsers (Primary):**
- Safari (macOS/iOS users)
- Chrome (cross-platform)
- WeChat built-in browser (occasional)

**Key Constraints:**
- Must work behind GFW (no VPN required for students)
- Must be accessible from Mainland China
- Must be free/low-cost (educational budget)
- Must be mobile-responsive (students use phones and tablets)
- Must work on Safari (WebKit) and Chrome (Blink)
- Must handle Chinese input methods (Pinyin, handwriting)

---

## 🎨 Secondary Role: AI Coding Instructor

**Courses Taught:**
1. **AI Coding Class** - Using IDEs and LLMs to generate code
2. **Vibe Coding Class** - Creative coding with AI assistance
3. **Context Engineering & Coding** - Prompt engineering for code generation (beginners)

**Teaching Philosophy:** Students use AI-powered IDEs (Cursor, Windsurf, Antigravity) and LLMs (DeepSeek, GLM, Claude) to generate code, learning to prompt effectively and understand generated code.

**Class Website:** `E:\AI CODING\= DAN PROJECTS\AI_Class_website`

### Curriculum Modules (8 Categories)

#### 1. THREE.js - 3D Graphics & Simulations
**Projects:** Solar systems, particle visualizers, 3D animations, globe visualizations
**Technologies:** THREE.js (via CDN), WebGL, 3D modeling, camera controls
**Student Examples:**
- Andy's Solar System
- Particle Visualizer
- Globe Visualization
- Harry Potter themed 3D scene

#### 2. 3D Games (THREE.js + Game Logic)
**Projects:** Flight simulators, space games, terrain navigation
**Technologies:** THREE.js, game loops, collision detection, physics
**Student Examples:**
- Mountain flight game (Ridge Runner)
- Wormhole flight game
- Space exploration game
- Plane simulator
- Map builder

#### 3. Matter.js - 2D Physics Simulations
**Projects:** Marble runs, Galton boards, physics playgrounds, fabric physics
**Technologies:** Matter.js, 2D physics, constraint systems, interactive builders
**Student Examples:**
- Marble run builders (interactive)
- Galton board (probability visualization)
- Ball physics playground
- Fabric physics simulation
- Pit physics game

#### 4. SVG Visuals - Math & Science Visualizations
**Projects:** Interactive math proofs, geometric demonstrations, equation visualizers
**Technologies:** SVG, D3.js patterns, mathematical animations, interactive geometry
**Student Examples:**
- Unit circle sin/cosine visualization
- Pythagorean theorem proof
- Polygon proof visualization
- Intersection solver
- Parabola visualizer
- Black hole simulation

#### 5. Science Simulations (Canvas 2D)
**Projects:** Biological systems, traffic simulations, pandemic models, ecosystem dynamics
**Technologies:** Canvas 2D, particle systems, agent-based modeling, cellular automata
**Student Examples:**
- Zombie pandemic simulator
- Airport runway traffic simulator
- Blood vessel simulation
- Immune system simulation
- Ecodynamics simulation
- Robot pathfinding
- Factory automation
- City lights simulation

#### 6. API Apps - Consumer AI Applications
**Projects:** Chat apps, image generators, role-play bots, IELTS practice tools
**Technologies:** DeepSeek API, Silicon Flow, fetch API, streaming responses
**Student Examples:**
- Prompt creator apps
- Role-play chatbots
- Image prompt generators
- IELTS practice apps
- Music studio generator

#### 7. Trained Models - JSONL Fine-tuning
**Projects:** Custom AI models trained on student-created datasets
**Technologies:** JSONL dataset creation, Silicon Flow fine-tuning, model deployment
**Student Examples:**
- Custom brain models (6+ students)
- Personality-based chatbots
- Domain-specific assistants

#### 8. Data Dashboards - Chart.js Visualizations
**Projects:** Financial calculators, data analytics dashboards, interactive charts
**Technologies:** Chart.js, data visualization, interactive graphs, real-time updates
**Student Examples:**
- Financial calculators
- Fayao dashboards (multiple students)
- Data analytics tools

#### 9. 2D Games (Canvas/JS)
**Projects:** Platformers, racing games, arcade-style games, piano games
**Technologies:** Canvas 2D, game loops, sprite animation, collision detection
**Student Examples:**
- Angry Birds clone
- Galaga-style shooter
- Platformer game
- Racing game
- Piano keys game

### Key Teaching Technologies
- **3D Graphics:** THREE.js (locally hosted, no bundler)
- **2D Physics:** Matter.js (locally hosted)
- **Data Viz:** Chart.js, SVG, Canvas 2D
- **AI APIs:** DeepSeek, Silicon Flow, OpenRouter
- **Web Dev:** Vanilla JS, zero-build patterns, locally hosted libs
- **Model Training:** JSONL datasets, Silicon Flow fine-tuning
- **Image Gen:** WaveSpeed API, Gemini native tool (Nano Banana)

### Student Skill Progression
1. **Beginner:** API apps, simple 2D games
2. **Intermediate:** SVG visualizations, data dashboards, Matter.js physics
3. **Advanced:** THREE.js 3D games, science simulations, trained models

---

## 🌐 Infrastructure & Domains

### Owned Domains (Cloudflare)

1. **tjaihackathon.org** - Cloudflare Pages/Workers
2. **tehsib.org** - Cloudflare Pages/Workers
3. **fayao-ai.org** - Cloudflare Pages/Workers

**Access Level:** Complete control (DNS, Workers, Pages, D1, R2, KV)

### Cloud Providers

**Primary:** Cloudflare
- **Why:** China accessibility, edge computing, generous free tier
- **Reference:** `@[skills/cloudflare-china-deployment]` for deployment patterns
- **Services Used:** Pages, Workers, D1, R2, KV, Durable Objects

**Secondary:** Tencent Cloud (腾讯云)
- **Why:** Native China hosting, no GFW issues
- **Use Case:** Backup option for critical apps

---

## 🔑 API Infrastructure & Model Access

> **🔐 SECURITY NOTICE:** API keys are NEVER stored in this skill or committed to Git. All keys are managed via environment variables (`.env` for local, `wrangler secret` for production). See [Security Guidelines](#security-guidelines) below.

---

### AI Model Providers

#### 1. Silicon Flow (硅基流动)

**Website:** https://siliconflow.cn  
**Environment Variable:** `SILICON_FLOW_API_KEY`  
**Primary Use:** Multi-modal AI (chat, vision, image generation, video, ASR, TTS)

| Model Family | Specific Models | Use Case | Free Tier |
|--------------|----------------|----------|-----------|
| **Chat/Code** | `Qwen/Qwen2.5-Coder-32B-Instruct`, `deepseek-ai/DeepSeek-V3` | Code generation, reasoning | 20M tokens/month |
| **Vision** | `Pro/Qwen/Qwen2-VL-72B-Instruct`, `OpenGVLab/InternVL2-Llama3-76B` | OCR, image analysis | Included in 20M |
| **Image Gen** | `black-forest-labs/FLUX.1-schnell`, `stabilityai/stable-diffusion-3-5-large` | Image generation | 500 images/month |
| **Video Gen** | `Wan-AI/Wan2.2-I2V-A14B`, `Wan-AI/Wan2.2-T2V-A14B` | Video generation | 50 videos/month |
| **ASR** | `FunAudioLLM/SenseVoiceSmall`, `openai/whisper-large-v3-turbo` | Speech-to-text | Included in 20M |
| **TTS** | `fishaudio/fish-speech-1.5` | Text-to-speech | Included in 20M |

**Why Silicon Flow:**
- ✅ Accessible from China (no VPN needed)
- ✅ Generous free tier (20M tokens/month)
- ✅ Multi-modal (chat, vision, image, video, audio)
- ✅ Excellent Chinese language support

---

#### 2. DeepSeek (深度求索)

**Website:** https://platform.deepseek.com  
**Environment Variable:** `DEEPSEEK_API_KEY`  
**Primary Use:** Advanced reasoning, code generation, general chat

| Model | Context | Use Case | Free Tier |
|-------|---------|----------|-----------|
| `deepseek-chat` (V3) | 64K | General chat, coding | $5 credit |
| `deepseek-reasoner` (R1) | 64K | Complex reasoning, math | $5 credit |

**Pricing (after free tier):**
- Input: ¥0.001/1K tokens (~$0.00014)
- Output: ¥0.002/1K tokens (~$0.00028)
- **Cost-effective:** ~10x cheaper than GPT-4

**Why DeepSeek:**
- ✅ Exceptional coding ability
- ✅ Advanced reasoning (R1 model)
- ✅ Extremely cost-effective
- ✅ China-accessible

---

#### 3. Z.ai / Zhipu AI (智谱AI)

**Website:** https://open.bigmodel.cn  
**Environment Variable:** `ZAI_API_KEY`  
**Primary Use:** Chinese-optimized vision models, GLM series

| Model | Context | Use Case | Free Tier |
|-------|---------|----------|-----------|
| `glm-4v-flash` | 8K | Vision, OCR (fast) | 10M tokens/month |
| `glm-4v-plus` | 8K | Vision, OCR (high quality) | Included in 10M |
| `glm-4-flash` | 128K | General chat (fast) | 10M tokens/month |

**Why Z.ai:**
- ✅ Best Chinese + English vision model
- ✅ Excellent OCR for handwritten Chinese
- ✅ Generous free tier (10M tokens/month)
- ✅ Native China infrastructure

---

#### 4. OpenRouter

**Website:** https://openrouter.ai  
**Environment Variable:** `OPENROUTER_API_KEY`  
**Primary Use:** Multi-model access, fallback, international models

| Provider | Models | Use Case |
|----------|--------|----------|
| OpenAI | GPT-4, GPT-4o, o1 | Advanced reasoning, general chat |
| Anthropic | Claude 3.5 Sonnet, Opus | Long context, analysis |
| Google | Gemini 2.0 Flash, Pro | Multimodal, fast responses |
| Meta | Llama 3.3 70B | Open-source, cost-effective |

**Why OpenRouter:**
- ✅ Single API for all major models
- ✅ Automatic fallback if one model is down
- ✅ Pay-as-you-go (no subscriptions)
- ⚠️ Requires VPN from China (teacher use only)

---

#### 5. WaveSpeed API

**Website:** https://wavespeed.ai  
**Environment Variable:** `WAVESPEED_API_KEY`  
**Primary Use:** AI image generation for educational content
**Skill Reference:** `@[skills/wavespeed-image-generation]`

| Feature | Details |
|---------|--------|
| **Image Gen** | High-quality AI images, 16:9 landscape, educational diagrams |
| **Batch Gen** | Python SDK for bulk generation |
| **Output** | Cropped, under 1MB, ready for web use |

**Why WaveSpeed:**
- ✅ High-quality image generation
- ✅ Python SDK for automation
- ✅ Good for educational diagrams and visualizations

---

#### 6. Gemini Native Image Generation (Nano Banana)

**Tool:** Built-in `generate_image` tool in Antigravity IDE  
**Primary Use:** Fast, integrated image generation during development

| Feature | Details |
|---------|--------|
| **Speed** | Fastest option - generates directly in IDE |
| **Quality** | Good for UI mockups, educational assets |
| **Integration** | Saves directly to artifacts, no API key needed |

**Why Gemini Native:**
- ✅ Zero configuration - built into the IDE
- ✅ Fastest turnaround for quick assets
- ✅ No API key management needed
- ✅ Saves directly to project artifacts

---

### Model Selection Guide

#### For Student-Facing Apps (China Accessibility Required)

| Task | Primary Choice | Fallback | Reason |
|------|---------------|----------|--------|
| **Chat/Text** | DeepSeek-V3 (via Silicon Flow) | GLM-4-Flash (Z.ai) | Cost-effective, powerful |
| **Vision/OCR** | GLM-4V-Flash (Z.ai) | Qwen2-VL (Silicon Flow) | Best Chinese + English |
| **Image Gen** | FLUX.1-schnell (Silicon Flow) | WaveSpeed API | Fast, high quality |
| **Quick Assets** | Gemini native tool (Nano Banana) | WaveSpeed API | Fastest, no config |
| **Video Gen** | Wan2.2 (Silicon Flow) | - | Only option in China |
| **ASR (Speech)** | SenseVoiceSmall (Silicon Flow) | Whisper-v3-turbo (Silicon Flow) | Chinese-optimized |
| **TTS (Voice)** | Fish Speech 1.5 (Silicon Flow) | - | Natural Chinese voices |

#### For Development/Teacher Use (VPN Available)

| Task | Primary Choice | Reason |
|------|---------------|--------|
| **Code Generation** | DeepSeek-V3 | Coding specialist |
| **Reasoning** | DeepSeek-R1 | Advanced problem solving |
| **Long Context** | Claude 3.5 Sonnet (OpenRouter) | 200K context window |
| **Multimodal** | Gemini 2.0 Flash (OpenRouter) | Fast, multimodal |
| **Image Gen** | Gemini native tool / WaveSpeed | Fast, integrated |

---

### Cloudflare Infrastructure

**Account ID:** (stored in `CF_ACCOUNT_ID` env var)  
**API Token:** (stored in `CF_API_TOKEN` env var)

| Service | Environment Variable | Use Case |
|---------|---------------------|----------|
| **Workers** | `CF_API_TOKEN` | Serverless functions, API proxies |
| **Pages** | `CF_API_TOKEN` | Static site hosting |
| **D1** | `CF_API_TOKEN` | SQLite database at edge |
| **R2** | `CF_API_TOKEN` | S3-compatible object storage |
| **KV** | `CF_API_TOKEN` | Key-value storage |

**Deployment Domains:**
- `tjaihackathon.org` - Main educational apps
- `tehsib.org` - IB/IELTS tools
- `fayao-ai.org` - AI experiments

---

## 🔐 Security Guidelines

### ✅ DO: Safe API Key Management

1. **Local Development:**
   ```bash
   # Create .env file (gitignored)
   SILICON_FLOW_API_KEY=sk-your-actual-key-here
   DEEPSEEK_API_KEY=sk-your-actual-key-here
   ZAI_API_KEY=your-actual-key-here
   OPENROUTER_API_KEY=sk-or-v1-your-key-here
   CF_ACCOUNT_ID=your-cloudflare-account-id
   CF_API_TOKEN=your-cloudflare-api-token
   ```

2. **Cloudflare Workers (Production):**
   ```bash
   # Set secrets via wrangler CLI
   wrangler secret put SILICON_FLOW_API_KEY
   wrangler secret put DEEPSEEK_API_KEY
   wrangler secret put ZAI_API_KEY
   wrangler secret put OPENROUTER_API_KEY
   ```

3. **Code Usage:**
   ```javascript
   // worker/index.js
   export default {
     async fetch(request, env) {
       const apiKey = env.SILICON_FLOW_API_KEY; // ✅ Read from env
       
       const response = await fetch('https://api.siliconflow.cn/v1/chat/completions', {
         headers: { 'Authorization': `Bearer ${apiKey}` }
       });
       
       return response;
     }
   };
   ```

4. **Verify .gitignore:**
   ```gitignore
   # MUST be in .gitignore
   .env
   .dev.vars
   *.key
   *.pem
   secrets/
   wrangler.toml  # If it contains actual keys
   ```

---

### ❌ DON'T: Dangerous Practices

| ❌ Never Do This | ✅ Do This Instead |
|-----------------|-------------------|
| Hardcode keys in JS files | Use `env.API_KEY` |
| Commit `.env` to Git | Add `.env` to `.gitignore` |
| Share keys in skills/docs | Reference env var names only |
| Use teacher keys for students | Students get their own free tier keys |
| Store keys in `wrangler.toml` | Use `wrangler secret put` |

---

## 🎓 Student Setup Guide

### Getting Free API Keys

#### 1. Silicon Flow (Recommended First)

1. Visit: https://siliconflow.cn
2. Register with email or WeChat
3. Navigate to: **API Keys** → **Create New Key**
4. Copy key → Save to `.env` file
5. **Free Tier:** 20M tokens/month (resets monthly)

#### 2. DeepSeek (For Advanced Chat)

1. Visit: https://platform.deepseek.com
2. Register with email
3. Navigate to: **API Keys** → **Create API Key**
4. Copy key → Save to `.env` file
5. **Free Tier:** $5 credit (one-time)

#### 3. Z.ai / Zhipu (For Vision/OCR)

1. Visit: https://open.bigmodel.cn
2. Register with phone number (China)
3. Navigate to: **API Management** → **Create Key**
4. Copy key → Save to `.env` file
5. **Free Tier:** 10M tokens/month (resets monthly)

---

### Project Setup Workflow

```bash
# 1. Clone project
git clone <repo-url>
cd <project-name>

# 2. Copy environment template
cp .env.example .env

# 3. Edit .env and paste YOUR keys
# (Use VS Code, Notepad++, or any text editor)

# 4. Verify .env is gitignored
git status  # Should NOT show .env

# 5. Test locally
npm run dev  # or python app.py, etc.

# 6. Deploy to Cloudflare (if applicable)
wrangler secret put SILICON_FLOW_API_KEY
# Paste your key when prompted
wrangler deploy
```

---

---

## 🚀 Usage in Code

### Example: Chat Completion (Silicon Flow)

```javascript
// worker/index.js
export default {
  async fetch(request, env) {
    const response = await fetch('https://api.siliconflow.cn/v1/chat/completions', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${env.SILICON_FLOW_API_KEY}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        model: 'Qwen/Qwen2.5-Coder-32B-Instruct',
        messages: [
          { role: 'user', content: 'Write a Python function to sort a list' }
        ],
        stream: false
      })
    });
    
    return response;
  }
};
```

### Example: Vision (Z.ai GLM-4V)

```javascript
const response = await fetch('https://open.bigmodel.cn/api/paas/v4/chat/completions', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${env.ZAI_API_KEY}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    model: 'glm-4v-flash',
    messages: [
      {
        role: 'user',
        content: [
          { type: 'text', text: 'What is in this image?' },
          { type: 'image_url', image_url: { url: 'https://example.com/image.jpg' } }
        ]
      }
    ]
  })
});
```

### Example: Image Generation (Silicon Flow)

```javascript
const response = await fetch('https://api.siliconflow.cn/v1/images/generations', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${env.SILICON_FLOW_API_KEY}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    model: 'black-forest-labs/FLUX.1-schnell',
    prompt: 'A serene mountain landscape at sunset',
    image_size: '1024x1024',
    num_inference_steps: 4
  })
});
```

---

## 📊 Cost Monitoring

### Free Tier Limits (Monthly)

| Provider | Free Tier | Overage Cost | Reset |
|----------|-----------|--------------|-------|
| **Silicon Flow** | 20M tokens + 500 images | ¥0.0001/1K tokens | Monthly |
| **DeepSeek** | $5 credit (one-time) | ¥0.001/1K tokens | Never (pay-as-you-go) |
| **Z.ai** | 10M tokens | ¥0.005/1K tokens | Monthly |
| **OpenRouter** | $0 (pay-as-you-go) | Varies by model | N/A |

### Monitoring Usage

**Silicon Flow:**
- Dashboard: https://siliconflow.cn/account/usage
- Shows: Token usage, image count, remaining quota

**DeepSeek:**
- Dashboard: https://platform.deepseek.com/usage
- Shows: Credit balance, usage history

**Z.ai:**
- Dashboard: https://open.bigmodel.cn/usercenter/apikeys
- Shows: Token usage, remaining quota

---

## 🔗 Related Skills

- `@[skills/cloudflare-china-deployment]` - Deployment patterns with secrets management
- `@[skills/securing-authentication]` - API security best practices
- `@[skills/managing-secrets]` - Advanced secret management (Vault, etc.)

---

**Last Updated:** 2026-01-27  
**Security Level:** P0 (Critical - No keys in code/docs)

---

## 📱 Apps Built (Portfolio)

### IELTS Practice Suite
1. **IELTS Speaking Practice** - AI grading with speech recognition
2. **IELTS Writing Practice** - Essay feedback and scoring
3. **IELTS Listening Practice** - Audio comprehension exercises
4. **IELTS Reading Practice** - Passage analysis and questions

### Educational Tools
5. **Math Solver with OCR** - GLM-4V for handwritten math recognition
6. **Graph Maker** - Chart.js data visualization tool
7. **Manim Video Generator** - Automated math video creation

### Tech Stack Patterns
- **Frontend:** Zero-build React (locally hosted), Tailwind CSS (locally hosted)
- **Backend:** Cloudflare Workers (serverless)
- **Database:** Cloudflare D1 (SQLite at edge)
- **Storage:** Cloudflare R2 (S3-compatible)
- **AI:** DeepSeek, Silicon Flow, GLM, WaveSpeed, Gemini native
- **Fonts:** Aptos/Source Sans 3 + KaiTi (locally hosted in `fonts/`)

---

## 🎨 Branding & Visual Assets

### Logos
**Location:** `/.agent/logos/`

**Contents:**
- School logos (TEHS, IB DP)
- App branding materials
- Visual identity assets

### Background Images
**Location:** `/.agent/backgrounds/`

**Contents:**
- Page background images
- Decorative visuals for apps and pages

**Usage:** Reference these folders when creating new apps or documentation. Always check for existing assets before generating new ones.

---

## 🎯 Development Preferences

### Tech Stack

**Primary Language:** JavaScript/Node.js

**Frontend (Preferred):**
- **Single-file HTML** - Preferred for most projects
- **Static Web Pages** - HTML/CSS/JavaScript (no build step)
- **3D Graphics** - THREE.js (locally hosted, no bundler)
- **Interactivity** - Vanilla JS or React (locally hosted)
- **Styling** - Tailwind CSS (locally hosted)
- **Fonts** - Aptos/Source Sans 3 (English) + KaiTi (Chinese), locally hosted
- **Pattern:** Zero-build, locally hosted libs in `libs/` folder
- **NO CDN** - All dependencies hosted locally for maximum performance

**Backend (When Needed):**
- **Cloudflare Workers** - Serverless edge functions
- **Use Cases:** API endpoints, data processing, AI model proxies
- **Database:** Cloudflare D1 (SQLite at edge)
- **Storage:** Cloudflare R2 (S3-compatible)

**Mobile Apps:**
- ❌ **Not developed yet** - Focus is on web apps only
- ✅ **Mobile-responsive web** - All apps work on phones via browser

### Deployment Strategy
1. **Primary:** Cloudflare (Pages + Workers)
   - Reference: `@[skills/cloudflare-china-deployment]`
   - Pattern: Static frontend on Pages, serverless backend on Workers
   - Custom domains for China accessibility
   - Locally hosted assets deploy with the repo (fonts, libs)
2. **Fallback:** Tencent Cloud (for critical apps)

### Architecture Preferences
- **Local-first:** Host ALL dependencies locally (no CDN downloads at runtime)
- **Zero-build:** Prefer locally hosted libs over build steps (no webpack/vite for simple apps)
- **Serverless:** Cloudflare Workers over traditional Node.js servers
- **Edge-first:** Compute at the edge for China performance
- **Static-first:** Use static HTML/JS unless backend is truly needed
- **Progressive Enhancement:** Start simple, add complexity only when necessary

### Code Style
- **Follow:** `@[skills/clean-code]` principles
- **Framework:** Vanilla JS or React (locally hosted), no Next.js for simple apps
- **Styling:** Tailwind CSS (locally hosted)
- **Fonts:** Aptos/Source Sans 3 + KaiTi (locally hosted in `fonts/`)
- **Database:** SQL-first (D1), avoid heavy ORMs
- **3D Graphics:** THREE.js (locally hosted), Matter.js for 2D physics

### China-Specific Considerations
- **NO CDN at runtime** - Host all libs and fonts locally for reliability and speed
- **NO Google Fonts** - Use locally hosted fonts instead
- **APIs:** Avoid Google, OpenAI direct (use proxies)
- **Testing:** Always test from China (with and without VPN)

---

## 🚀 When to Use This Skill

**Always reference this skill when:**
1. Starting a new project (to understand constraints)
2. Selecting deployment platforms (Cloudflare first)
3. Choosing AI models (DeepSeek, Silicon Flow, GLM)
4. Designing for students (China accessibility, mobile-first)
5. Creating educational content (IB curriculum, IELTS)
6. Accessing branding assets (check `/.agent/logos/`)

**Key Questions to Ask:**
- "Will this work behind the GFW?"
- "Can students access this without VPN?"
- "Which domain should this deploy to?"
- "Which AI model is most cost-effective?"
- "Does this align with IB curriculum?"

---

## 📋 Quick Reference

| Need | Answer |
|------|--------|
| **Deploy where?** | Cloudflare (tjaihackathon.org, tehsib.org, fayao-ai.org) |
| **AI model for text?** | DeepSeek-V3 |
| **AI model for vision?** | GLM-4V (Z.ai) |
| **AI model for images?** | Silicon Flow (Flux) / WaveSpeed / Gemini native |
| **Fonts?** | Aptos/Source Sans 3 + KaiTi (locally hosted) |
| **Dependencies?** | Locally hosted in `libs/` (NO CDN) |
| **Database?** | Cloudflare D1 |
| **Storage?** | Cloudflare R2 |
| **Target users?** | IB students in Tianjin, China |
| **Must work without VPN?** | YES (critical requirement) |
| **Branding assets?** | `/.agent/logos/` |
| **Background images?** | `/.agent/backgrounds/` |

---

## 🔗 Related Skills

- `@[skills/cloudflare-china-deployment]` - Deployment patterns for China
- `@[skills/clean-code]` - Code quality standards
- `@[skills/frontend-design]` - UI/UX patterns
- `@[skills/api-patterns]` - Backend architecture
- `@[skills/ielts-speaking-grading]` - IELTS grading rubrics (if exists)

---

**Last Updated:** 2026-03-06  
**Priority:** P0 (Always Active)  
**Trigger:** `always_on`
