---
name: AI Class Lesson Prompt Pages
description: Standards for creating AI Engineering class prompt pages. Covers prompt set structure, bilingual UI, debugging checkpoints, LLM model selection, Break Time, Save As button, and customization sections.
skills:
  - save-as-button
  - user-profile
---

# AI Class Prompt Page Skill

> **Purpose:** A reusable pattern for building **prompt pages** in the DP1 AI Engineering course at TEHS. Each prompt page guides students through building a project by copying prompts into LLMs.

---

## 🏗️ Page Architecture

Every prompt page follows this structure:

```
┌─────────────────────────────────────────┐
│  ← Back to All Prompts                  │
│  HEADER (subject tag, title, subtitle)  │
├──────────┬──────────────────────────────┤
│ SIDEBAR  │  How to Use (步骤说明)        │
│ (sticky) │  ──────────────────────       │
│          │  PROMPT SET 1 (Guided)        │
│          │    Prompt 1 + Test Checkpoint │
│          │    Prompt 2                   │
│          │    Prompt 3 (Save As)         │
│          │    Customize Section          │
│          │  ──────────────────────       │
│          │  ☕ BREAK TIME (28 min)       │
│          │  ──────────────────────       │
│          │  PROMPT SET 2 (Creative)      │
│          │    Prompt 1 (Brainstorm)      │
│          │    Prompt 2 (PRD)             │
│          │    Prompt 3 (Save As)         │
│          │    Customize Section          │
└──────────┴──────────────────────────────┘
```

### Key Files

| File | Purpose |
|------|---------|
| `subjects/ai-eng/prompts/index.html` | Landing page with cards for all prompt pages |
| `subjects/ai-eng/prompts/p{N}-{slug}.html` | Individual prompt page |
| `subjects/ai-eng/styles.css` | Shared base stylesheet (header, sidebar, nav, info-box) |
| Page-level `<style>` block | Prompt-specific CSS (prompt-box, copy-btn, break-divider, warning-box, llm-grid) |

---

## 📋 Prompt Set Structure

### Set 1: Guided Build (老师指导构建)

Students follow **exact, pre-written prompts** to build a known project. The teacher has already tested these prompts and knows the output.

**Rules:**
- Prompts are in **English** (z.ai/GLM performs better with English prompts)
- Use **GLM-4.7** for Set 1 (latest model for guided, tested prompts)
- Include a **"Play the Demo"** pill link so students can see the target project
- Include a **Test Checkpoint** after Prompt 1 (see below)

### Set 2: Creative Build (学生自主创建)

Students brainstorm their **own** project idea, get a PRD, then build it.

**Rules:**
- Brainstorm and PRD prompts are in **Chinese** (students are thinking creatively, native language is better)
- Save As prompt stays in **English** (it contains exact code)
- Use **GLM-4.6** for Set 2 (more stable for open-ended PRD-to-code tasks)
- Include an **LLM variety grid** so students use different AI tools
- Include a **bold "Next Step" CTA** with z.ai screenshot

### Asking the User About Language

When creating a new prompt page, **always ask:**

> "Do you want the prompts in English or Chinese? (Set 1 defaults to English, Set 2 defaults to Chinese)"

---

## 🔑 Core Components

### 1. How-to Banner (步骤说明)

A gradient banner at the top with numbered steps. Always bilingual (English + Chinese).

**Set 1 pattern (4 steps):**
1. Open chat.z.ai
2. Select GLM model version in the upper-left corner
3. Copy each prompt, paste, and send — all prompts in order
4. After building, start customizing!

### 2. Test Checkpoint (测试检查点)

**MANDATORY between Prompt 1 and Prompt 2 in Set 1.**

A yellow warning box that tells students to:
- Test core functionality before continuing
- Lists specific things to check (controls, physics, collisions)
- Provides **ready-to-copy debug messages** for common failures
- Example messages: "The lander falls through the floor", "Controls don't work", "Gravity is broken"
- Bilingual (English + Chinese)

```html
<div class="warning-box-custom" style="background:#fef9c3;border-left-color:#ca8a04;padding:1.5rem 2rem">
    <h3>⚠️ STOP — Test Before Continuing!</h3>
    <!-- Checklist + debug messages -->
</div>
```

### 3. Break Time Divider (休息时间)

**School break is 28 minutes.** Always include between prompt sets.

Content:
- Congratulatory message
- Stretch/water/socialize reminder
- **📵 Phone rule:** "Do NOT take your phone outside of the classroom. It must stay in the classroom."
- All bilingual

```html
<div class="break-divider">
    <h2>☕ Break Time! (休息时间！)</h2>
    <!-- messages -->
</div>
```

### 4. Demo Link Pill

A rounded gradient button linking to the working demo so students know what they're building.

```html
<a href="../{demo}.html" target="_blank" style="display:inline-flex;...;border-radius:999px;...">
    🎮 Play the Demo · 试玩演示版 →
</a>
```

### 5. LLM Variety Grid (大模型选择)

For Set 2 brainstorming, show a grid of clickable LLM cards. Students should pick **different** LLMs to get diverse ideas.

| LLM | URL | Emoji | Chinese Name |
|-----|-----|-------|-------------|
| Z.ai (GLM) | `https://chat.z.ai` | 🤖 | 智谱清言 |
| Kimi | `https://kimi.moonshot.cn` | 🌙 | Kimi · 月之暗面 |
| Doubao | `https://www.doubao.com/chat` | 🫛 | 豆包 |
| Qwen | `https://tongyi.aliyun.com/qianwen` | 💜 | 通义千问 |

### 6. Warning Box (修改提醒)

Red-bordered warning for prompts that students must edit before pasting (e.g., changing "idea number 6" to their selection).

```html
<div class="warning-box-custom">
    <p><strong>⚠️ Important:</strong> You must edit this prompt before pasting!</p>
</div>
```

### 7. PRD Explanation Box

When introducing PRDs to students, always add an info-box explaining the concept:

> "A PRD (Product Requirements Document) is a detailed blueprint... Think of it as a recipe."

### 8. Bold "Next Step" CTA

After the PRD prompt, include an impossible-to-miss gradient panel with:
- 🚨 "NEXT STEP — DO THIS NOW!" header
- Numbered steps (bilingual)
- z.ai screenshot image (`images/zai_window.jpeg`)
- Model selection reminder (GLM version)

```html
<div style="background:linear-gradient(135deg,#1e3a5f 0%,#c9a227 100%);border-radius:14px;padding:2rem;...;border:3px solid #c9a227">
    <h3>🚨 NEXT STEP — DO THIS NOW!</h3>
    <!-- steps + screenshot -->
</div>
```

### 9. Save As Button Prompt

**Always the last prompt in every set.** Uses the exact code from `@[skills/save-as-button]`.

Key details:
- File System Access API (showSaveFilePicker) as primary
- Blob fallback for Firefox/mobile
- `document.documentElement.outerHTML` capture
- Default filename: relevant to the project (e.g., `lunar-lander.html`, `my-game.html`)
- Fixed bottom-right positioning for Canvas games
- The prompt includes the EXACT code — this is critical

### 10. Customize Section (自定义)

**Always include after the Save As prompt** in both sets. Bilingual ideas for personalizing the project.

Categories (adapt per project):
- 🎨 Visual theme changes (colors, backgrounds, characters)
- ⚙️ Physics/mechanics tweaks
- 🕹️ New features (power-ups, levels, sound)
- ✨ Polish (animations, mobile, tutorials)
- 📝 Content changes (rename, branding, scoring)

Include a tip box with example prompts students can copy.

---

## 🎨 Bilingual UI Rules

All **page chrome** (headers, labels, instructions, info boxes) is **bilingual** — English first, Chinese below in bold.

```html
<p>English text here<br>
    <b>中文翻译在这里</b>
</p>
```

**Prompt content** follows these rules:

| Prompt Type | Language |
|------------|----------|
| Set 1: Guided prompts for z.ai | English |
| Set 2: Brainstorming prompts for any LLM | Chinese |
| Set 2: PRD generation prompt | Chinese |
| Save As prompt (either set) | English (contains exact code) |

---

## 🧭 Sidebar Navigation

- Sticky sidebar with bilingual links
- Use circled numbers: ①, ②, ③, ④
- Separate Set 1 and Set 2 with a **dashed gold divider**:

```html
<li style="margin-top:0.8rem;padding-top:0.8rem;border-top:2px dashed #c9a227">
    <a href="#break">☕ Break Time<br><b>休息时间</b></a>
</li>
```

---

## 🔧 GLM Model Selection

| Context | Model | Reason |
|---------|-------|--------|
| Set 1: Guided, tested prompts | **GLM-4.7** | Latest model, prompts are pre-tested for compatibility |
| Set 2: Open-ended PRD → code | **GLM-4.6** | More stable for creative, complex generation |

Always instruct students to select the model **in the upper-left corner** of the z.ai chat window.

---

## 📁 File Naming Convention

```
subjects/ai-eng/prompts/p{N}-{slug}.html
```

Examples:
- `p1-js-game.html` — Project 1: JS Game
- `p2-portfolio.html` — Project 2: Portfolio
- `p3-chatbot.html` — Project 3: Chatbot

---

## ✅ Prompt Page Checklist

When creating a new prompt page, verify:

- [ ] Back button links to `index.html` (prompts landing page)
- [ ] Header has subject tag, title, and bilingual subtitle
- [ ] Sidebar has all section links with bilingual labels
- [ ] How-to banner has correct GLM model version
- [ ] Demo link pill (if demo exists)
- [ ] Test checkpoint after Set 1 Prompt 1
- [ ] All page chrome is bilingual
- [ ] Set 1 prompts in English, Set 2 prompts in Chinese (or ask user)
- [ ] Warning box on any prompt requiring student edits
- [ ] Save As is the last prompt in each set
- [ ] Customize section after each set
- [ ] Break Time divider between sets (28 min, phone rule)
- [ ] Bold "Next Step" CTA with z.ai screenshot after PRD prompt
- [ ] LLM variety grid in Set 2
- [ ] PRD explanation box in Set 2
- [ ] Update prompts landing page card (prompt count, status)

---

## 📎 Reference Implementation

The golden master for this pattern is:

**[p1-js-game.html](file:///e:/AI%20CODING/=%20DAN%20PROJECTS/tehsib-org/subjects/ai-eng/prompts/p1-js-game.html)**

This file contains all patterns documented above. Use it as a reference when building new prompt pages.
