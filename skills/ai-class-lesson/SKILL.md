---
name: AI Class Lesson Pages
description: Standards for creating AI Engineering class lesson/teaching pages. Covers section-based layout, OS-specific toggle tabs, skill cards, bilingual content, data tables, exercises, and interactive elements.
skills:
  - user-profile
  - frontend-design
---

# AI Class Lesson Page Skill

> **Purpose:** A reusable pattern for building **lesson/teaching pages** in the DP1 AI Engineering course at TEHS. Lesson pages teach concepts, skills, and knowledge — they don't contain LLM prompts (those go in prompt pages).

---

## 🏗️ Page Architecture

```
┌─────────────────────────────────────────┐
│  ← Back to Dashboard                   │
│  HEADER (lesson tag, title, subtitle)   │
├──────────┬──────────────────────────────┤
│ SIDEBAR  │  Section 1: Concept          │
│ (sticky) │    key-concept box           │
│ Contents │    data tables               │
│ (目录)    │    info-box / mnemonic-box   │
│          │  Section 2: Skills           │
│          │    skill-cards               │
│          │    OS toggle tabs            │
│          │    inline exercises          │
│          │  Section 3: Reference        │
│          │    data tables               │
│          │    infographic images        │
│          │  Section N: Exercise         │
│          │    interactive-zone          │
│          │    checklist                 │
│          │  Attribution footer          │
└──────────┴──────────────────────────────┘
```

### Key Files

| File | Purpose |
|------|---------|
| `subjects/ai-eng/index.html` | Main AI Engineering dashboard |
| `subjects/ai-eng/lesson-{NN}-{slug}.html` | Individual lesson page |
| `subjects/ai-eng/styles.css` | Shared base stylesheet |
| `subjects/ai-eng/images/` | Lesson images and infographics |
| Page-level `<style>` block | Lesson-specific CSS (OS toggles, skill cards, folder trees, kbd styles) |

---

## 📋 Core Components

### 1. Header

```html
<header class="header">
    <div class="subject-tag">Lesson {N} · {Level}</div>
    <h1>🖥️ {Title}</h1>
    <p>English subtitle<br><b>中文副标题</b></p>
</header>
```

- **subject-tag**: Lesson number + difficulty level (Beginner, Intermediate, Advanced)
- **Title**: Emoji + descriptive name
- **Subtitle**: Bilingual — English first, Chinese in bold below

### 2. Sidebar Navigation

Sticky sidebar with bilingual section links:

```html
<nav class="sidebar">
    <h3>📑 Contents</h3>
    <ul class="nav-list">
        <li><a href="#section-id">English Title<br><b>中文标题</b></a></li>
    </ul>
</nav>
```

- Active link highlights on scroll (JavaScript scroll spy)
- Each section title is bilingual

### 3. Section Structure

Every section follows this pattern:

```html
<section id="section-id" class="section">
    <h2>🌐 Section Title (中文标题)</h2>
    <!-- Content blocks -->
</section>
```

---

## 📦 Content Block Types

### Key Concept Box (`key-concept`)

For foundational ideas that students must understand:

```html
<div class="key-concept">
    <h4>The Big Secret (大秘密)</h4>
    <p><strong>Important statement here.</strong> Explanation...
        <br><b>中文翻译</b>
    </p>
</div>
```

### Info Box (`info-box`)

For step-by-step explanations or supplementary information:

```html
<div class="info-box">
    <p><strong>Step by step (一步一步):</strong></p>
    <ol>
        <li>English step<br><b>中文步骤</b></li>
    </ol>
</div>
```

### Mnemonic / Try-It Box (`mnemonic-box`)

For hands-on "try it now" moments:

```html
<div class="mnemonic-box">
    <h4>💡 Try It Now! (现在就试试！)</h4>
    <p>Instructions...<br><b>中文说明</b></p>
</div>
```

### Warning Box (`warning-box`)

For critical gotchas and common mistakes:

```html
<div class="warning-box">
    <p>⚠️ <strong>Important warning text</strong><br><b>中文警告</b></p>
</div>
```

### Common Mistakes Box (`common-mistakes`)

For "vague vs precise" or "wrong vs right" comparisons:

```html
<div class="common-mistakes">
    <h4>❌ Vague vs ✅ Precise</h4>
    <ul>
        <li>❌ "Make it look nice" → ✅ "Style the header with a dark background"</li>
    </ul>
</div>
```

### Real-Life / Congratulations Box (`real-life-box`)

For celebration moments and real-world connections:

```html
<div class="real-life-box">
    <h4>🎉 Congratulations! (恭喜你！)</h4>
    <p>Achievement message<br><b>中文</b></p>
</div>
```

---

## 🖱️ OS Toggle Tabs

**Use for any instruction that differs between Windows and macOS.**

Students click a tab to see the instructions for their operating system. Windows is shown by default (most students use Windows).

```html
<div class="os-toggle" data-group="{unique-group-id}">
    <button class="active" onclick="switchOS(this, '{group}', 'win')">🪟 Windows</button>
    <button onclick="switchOS(this, '{group}', 'mac')">🍎 macOS</button>
</div>
<div class="os-panel active" data-group="{group}" data-os="win">
    <!-- Windows instructions -->
</div>
<div class="os-panel" data-group="{group}" data-os="mac">
    <!-- macOS instructions -->
</div>
```

**Rules:**
- Each toggle group needs a **unique `data-group` ID** (e.g., `ext`, `folder`, `rename`)
- Windows panel is `active` by default
- Multiple toggle groups can exist on the same page independently
- The `switchOS()` function handles switching within a skill-card or section scope

**Required CSS:**
```css
.os-toggle { display:flex; gap:0; border:2px solid #e2e8f0; border-radius:8px; width:fit-content; }
.os-toggle button { padding:0.5rem 1.2rem; border:none; background:white; font-weight:600; cursor:pointer; }
.os-toggle button.active { background:#1e3a5f; color:white; }
.os-panel { display:none; background:#f8fafc; border-radius:8px; padding:1rem 1.5rem; border-left:4px solid #1e3a5f; }
.os-panel.active { display:block; }
```

**Required JavaScript:**
```javascript
function switchOS(btn, group, os) {
    btn.closest('.os-toggle').querySelectorAll('button').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const card = btn.closest('.skill-card') || btn.closest('.section');
    card.querySelectorAll(`.os-panel[data-group="${group}"]`).forEach(p => p.classList.remove('active'));
    card.querySelector(`.os-panel[data-group="${group}"][data-os="${os}"]`).classList.add('active');
}
```

---

## 🃏 Skill Cards

For step-by-step computer skills (file operations, settings, etc.):

```html
<div class="skill-card">
    <h4>⭐ #1 Skill Name (中文名称)</h4>
    <!-- OS toggle tabs -->
    <!-- Instructions -->
    <p class="tip">💡 Helpful tip<br><b>中文提示</b></p>
</div>
```

**Exercise variants** use a highlighted border:
```html
<div class="skill-card" style="border-color:#d97706;background:#fffbeb;">
    <h4>🎯 Exercise: Task Name (练习：任务名称)</h4>
    <!-- OS-specific step-by-step checklist -->
</div>
```

---

## 📊 Data Tables

For reference material (keyboard shortcuts, file extensions, HTML components):

```html
<table class="data-table">
    <thead>
        <tr>
            <th>Column (列名)</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Content<br><b>中文</b></td>
        </tr>
    </tbody>
</table>
```

- Column headers are bilingual
- Cell content is bilingual where needed
- Use `<kbd>` for keyboard shortcuts
- Use `<code>` for filenames, extensions, code

---

## 🖼️ Infographic Images

Full-width educational infographics placed inline within sections:

```html
<img src="images/{descriptive-name}.png"
     alt="Descriptive alt text for accessibility"
     style="width:100%;border-radius:12px;margin:1.5rem 0;box-shadow:0 4px 12px rgba(0,0,0,0.1);">
```

- Use **descriptive filenames**: `folder-structure-diagram.png`, `webpage-anatomy-infographic.png`
- Always include **descriptive alt text**
- Standard styling: `border-radius:12px`, subtle `box-shadow`

---

## 🎯 Interactive Exercise Zone

Every lesson ends with a hands-on exercise section:

```html
<section id="exercise" class="section">
    <h2>🎯 Hands-On Exercise: {Title} (动手练习)</h2>
    <div class="interactive-zone">
        <h4>📋 Checklist — Complete each step:</h4>
        <ol>
            <li>Step 1<br><b>步骤1</b></li>
        </ol>
    </div>
    <div class="real-life-box">
        <h4>🎉 Congratulations!</h4>
        <p>Success message</p>
    </div>
</section>
```

---

## 🌐 Bilingual Content Rules

**ALL content is bilingual** — English first, Chinese below in bold:

```html
<p>English text<br><b>中文翻译</b></p>
```

- Headers: `<h2>🌐 English Title (中文标题)</h2>`
- Lists: Each `<li>` has English + `<br><b>中文</b>`
- Tables: Column headers and relevant cells are bilingual
- Tips: `💡 English tip<br><b>中文提示</b>`

---

## 📜 Attribution Footer

Every lesson ends with an attribution line:

```html
<div class="attribution">
    <p>DP1 AI Engineering · Lesson {N} · Tianjin Experimental High School · {Year}</p>
</div>
```

---

## 🔄 Scroll Position Memory

Every lesson page saves and restores scroll position using `sessionStorage`:

```javascript
window.addEventListener('scroll', () => {
    sessionStorage.setItem('lesson{NN}_scrollY', window.scrollY);
});
window.addEventListener('load', () => {
    const y = sessionStorage.getItem('lesson{NN}_scrollY');
    if (y) window.scrollTo(0, +y);
});
```

Use a **unique key** per lesson (e.g., `lesson01_scrollY`, `lesson02_scrollY`).

---

## 📁 File Naming Convention

```
subjects/ai-eng/lesson-{NN}-{slug}.html
```

Examples:
- `lesson-01-computer-basics.html` — Lesson 1: Computer Basics
- `lesson-02-html-fundamentals.html` — Lesson 2: HTML Fundamentals
- `lesson-03-css-styling.html` — Lesson 3: CSS Styling

---

## ✅ Lesson Page Checklist

When creating a new lesson page, verify:

- [ ] Back button links to `index.html` (AI Engineering dashboard)
- [ ] Header has lesson tag, emoji title, and bilingual subtitle
- [ ] Sidebar has all section links with bilingual labels
- [ ] Sidebar scroll-spy JavaScript included
- [ ] All content is bilingual (English + Chinese)
- [ ] OS toggles work independently (unique `data-group` per toggle set)
- [ ] Skill cards have helpful tips
- [ ] Data tables have bilingual headers
- [ ] Images have descriptive alt text and filenames
- [ ] Final exercise section with checklist
- [ ] Attribution footer with correct lesson number and year
- [ ] Scroll position memory with unique sessionStorage key
- [ ] `switchOS()` JavaScript function included
- [ ] Page-level `<style>` block for lesson-specific CSS
- [ ] Linked to shared `styles.css`

---

## 📎 Reference Implementation

The golden master for this pattern is:

**[lesson-01-computer-basics.html](file:///e:/AI%20CODING/=%20DAN%20PROJECTS/tehsib-org/subjects/ai-eng/lesson-01-computer-basics.html)**

This file contains all patterns documented above. Use it as a reference when building new lesson pages.
