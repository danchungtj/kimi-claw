---
name: IB English B Teaching Page Standards
description: Mandatory standards for creating IB English B teaching pages, based on the 'Theme 3 - Human Ingenuity' Golden Master.
---

# IB English B Teaching Page Standards (Golden Master)

> **Reference File:** `IB-EnglishB/theme-3-ingenuity.html`
> **Target Audience:** Chinese ESL students (CEFR B1-B2)
> **Design Philosophy:** Clean, bilingual, interactive, mobile-responsive.

## 1. Core Principles (ESL & Accessibility)
1.  **Bilingual Support**: Key terms and headers MUST have Chinese translations in brackets.
    *   *Example:* `<h2>🤖 What is "Human Ingenuity"? (什么是"人类创造力"?)</h2>`
2.  **Simple Language**: Use clear, direct English. Avoid overly complex sentence structures unless analyzing a text.
3.  **No Device Color Coding**: Do NOT include the "Device Color Code" sidebar key. It is confusing for teaching pages.
4.  **Single Column Footer**: Use the standardized single-column footer with the TEHS logo (60px height) and specific source attribution.
    *   *Logo:* `../IB-Mathematics-AA/logos/TEHS LOGO TRANSPARENT.png`
    *   *No IB DP Logo*.
5.  **Chinese Text Formatting**: ALWAYS bold Chinese text (`<strong>`). NEVER include carriage returns (line breaks/newlines) within Chinese text blocks.
6.  **Table Column Widths**: When pairing English and Chinese text in tables, actively reduce the width of the English text columns to force English word wrapping. Provide ample width for the Chinese columns to prevent awkward mid-word grammatical line breaks in Chinese.
7.  **Flag Emojis**: Replace all country flag emojis with robust inline SVGs to ensure consistent rendering on Windows machines.

## 2. HTML Structure

### Header
```html
<header class="header">
    <div class="subject-tag">Theme X · SL & HL</div>
    <h1>[Emoji] [English Title] ([Chinese Title])</h1>
    <p>[Keywords: Technology · Identity · Culture]</p>
</header>
```

### Sidebar Navigation
- Must use `position: sticky`.
- Must include **IntersectionObserver** script for accurate highlighting.
- **NO** color key at the bottom.

### Content Sections
- **Key Vocabulary Table**: English Term | 中文 | Example Sentence.
- **Key Concepts**: Use `<div class="key-concept">` for definitions.
- **Interactive Elements**: "Bias Detector" or similar simple JS quizzes. `id="interactive"`.
- **Exam Tips**: `<div class="exam-tip">` for Paper 1/2 advice.
- **Real World Contexts**: `<div class="real-life-box">` connecting to Chinese context (TikTok, DeepSeek, etc.).

### Exam Questions & Model Answers
- Every page MUST include **3 exam practice questions** inside `<details>` blocks.
- Model answers are shown **by default** (not hidden in nested details) inside a `<div class="key-concept">`.
- **Label**: Always use `📝 Model Answer (Grade 7 Standard)` inside a `<div class="literary-extract">`.
- **Do NOT** use "Grade 9 ESL Level", score fractions like "~24/25", or the ⭐ emoji.
- Include a scoring breakdown in `<div class="exam-tip">` after the model answer explaining why it meets Grade 7.

```html
<!-- CORRECT model answer pattern -->
<div class="literary-extract" style="margin-top:1rem">
    <strong>📝 Model Answer (Grade 7 Standard)</strong>
</div>
<div class="key-concept" style="margin-top:.75rem;font-size:.95rem;line-height:1.9">
    <!-- Model answer content here -->
</div>
```

### Footer (Strict Template)
```html
<div class="attribution">
    <div style="margin-bottom: 1rem;">
        <img src="../IB-Mathematics-AA/logos/TEHS LOGO TRANSPARENT.png" alt="TEHS Logo" style="height: 60px;">
    </div>
    <p><strong>Source Material</strong></p>
    <p>Content adapted from <em>IB Language Acquisition Guide 2025</em>, <em>Oxford IB Diploma Programme</em>.</p>
    <p>Edited by Kimi K2.5, Claude Sonnet and checked by TEHS IB English Department</p>
</div>
```

## 3. CSS Standards (`styles.css`)
Ensure these classes are verified and used:
- `.container`: Grid layout (260px sidebar + 1fr content).
- `.section`: `scroll-margin-top: 2rem` for smooth navigation.
- `.data-table`: Clean, striped tables for vocab.
- `.image-placeholder`: Use specific styling for missing images (dashed border, WaveSpeed prompt).

## 4. Interactive Script Pattern (Scroll Spy)
ALWAYS include this script at the end of the body to ensure sidebar highlighting works:

```javascript
// SIDEBAR SCROLL SPY
window.addEventListener('scroll', () => {
    const sections = document.querySelectorAll('.section');
    const navLinks = document.querySelectorAll('.nav-list a');
    
    let current = '';
    if (window.scrollY < 100) {
        navLinks.forEach(link => link.classList.remove('active'));
        return;
    }

    sections.forEach(section => {
        const sectionTop = section.offsetTop;
        if (window.scrollY >= (sectionTop - 200)) {
            current = section.getAttribute('id');
        }
    });

    navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === '#' + current) {
            link.classList.add('active');
        }
    });
});
```

## 5. Image Strategy

> **MANDATORY**: Every teaching page MUST include **4+ WaveSpeed image placeholders** distributed throughout content sections — NOT only in IO practice.

-   **Placeholders First**: Use the `.image-placeholder` class with the exact WaveSpeed prompt text inside.
-   **Format**: `<div class="image-placeholder"><div class="prompt">WaveSpeed Prompt: "Description... --ar 16:9"</div></div>`
-   **Prompt Quality**: High fidelity, cinematic lighting, 16:9 aspect ratio.
-   **Required Placement** (minimum 4 per page):
    1.  **Vocabulary Infographic** — After the intro/key vocab section. 16:9 flat-design poster with icons for each key concept, bilingual labels.
    2.  **Concept Illustration** — After a key debate or comparison (e.g., split-screen photos contrasting two systems, documentary-style shots).
    3.  **Real-World Photo** — After a real-world context box. Photojournalism style showing the topic in action (e.g., Gaokao prep halls, deforestation aerials, civil rights marches).
    4.  **IO Photo Analysis** — Inside the IO Practice `<details>` section. Always included.
-   **Prompt Types** (use as appropriate):
    -   `"16:9 educational infographic..."` — for vocabulary/concept posters
    -   `"A split-screen comparison photograph..."` — for debate sections
    -   `"A powerful documentary photograph..."` — for real-world contexts
    -   `"A clear conceptual illustration..."` — for abstract concepts (equality vs equity, etc.)
-   **Pages must feel visually rich** — images break up text walls and support ESL comprehension.
