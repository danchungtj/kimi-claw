# IB Subject HTML Generator - Style Guide

## 🎨 Design System

### Color Palette

**Primary Colors:**
```css
--primary-dark-blue: #1e3a5f;
--secondary-blue: #2c5282;
--golden-amber: #c9a227;
--light-background: #f5f7fa;
--gradient-end: #c3cfe2;
```

**Semantic Colors:**
```css
--success-green: #38a169;
--warning-red: #e53e3e;
--info-gray: #666;
```

**🚫 BANNED COLORS:**
- ❌ Purple (#800080, #9370DB, #8B008B, etc.)
- ❌ Violet (#EE82EE, #DA70D6, etc.)
- ❌ Magenta (#FF00FF)

**Why?** Purple is overused in educational templates. We use Dark Blue + Golden Amber for a distinctive, professional look.

---

### Typography

**Font Stack:**
```css
font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
```

**Font Sizes:**
- Main Heading (h1): `2.5rem` (40px)
- Section Heading (h2): `2rem` (32px)
- Subsection (h3): `1.5rem` (24px)
- Subheading (h4): `1.2rem` (19.2px)
- Body Text: `1rem` (16px)
- Small Text: `0.95rem` (15.2px)

**Line Heights:**
- Body: `1.6`
- Headings: `1.2`
- Footer: `1.0` (single-spaced)

---

### Spacing System

**Padding/Margin Scale:**
```css
--space-xs: 0.5rem;   /* 8px */
--space-sm: 1rem;     /* 16px */
--space-md: 1.5rem;   /* 24px */
--space-lg: 2rem;     /* 32px */
--space-xl: 3rem;     /* 48px */
```

---

### Component Styles

#### Back Button
```css
.back-button {
    position: fixed;
    top: 2rem;
    right: 2rem;
    background: rgba(30, 58, 95, 0.85);
    color: white;
    padding: 0.8rem 1.5rem;
    border-radius: 8px;
    font-weight: 600;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.2);
    z-index: 1000;
}
```

**Rules:**
- ✅ Always top-right corner
- ✅ Dark blue background (85% opacity)
- ✅ Links to subtopic landing page (NOT index.html)
- ✅ Text: "← Back to Topic Overview"

#### Header
```css
.header {
    background: linear-gradient(135deg, #1e3a5f 0%, #2c5282 100%);
    color: white;
    padding: 2rem 1rem;
    text-align: center;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}
```

#### Topic Cards
```css
.topic-card {
    background: white;
    border-radius: 12px;
    padding: 2rem;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    transition: all 0.3s ease;
    cursor: pointer;
}

.topic-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 12px 20px rgba(0, 0, 0, 0.15);
    border: 2px solid #c9a227;
}
```

#### Content Images
```css
.content-image {
    max-width: 100%;
    height: auto;
    display: block;
    margin: 1.5rem auto;
    border-radius: 8px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}
```

**Rules:**
- ✅ Always use `class="content-image"`
- ✅ Include descriptive `alt` text
- ✅ Use relative paths: `images/topic/filename.jpeg`

#### Footer Attribution
```css
.attribution {
    background: #f0f4f8;
    border-top: 3px solid #c9a227;
    padding: 1.5rem;
    margin-top: 3rem;
    border-radius: 6px;
    text-align: center;
    line-height: 1.0;
}
```

**Standard Footer Content:**
```html
<div class="attribution">
    <p><strong>Source Material</strong></p>
    <p>Content adapted from IB Biology syllabus materials</p>
    <p>Edited and checked by TEHS IB Biology Department, Kimi K2.5 and Claude Opus 4.5</p>
    <p>Images from <a href="https://ib.bioninja.com.au/topic-notes/" target="_blank">BioNinja</a></p>
    <p>Additional resources: <a href="https://www.biologyforlife.com/syllabus.html" target="_blank">Biology For Life</a></p>
    <div style="margin-top: 1rem;">
        <img src="logos/TEHS LOGO TRANSPARENT.png" alt="TEHS Logo" style="height: 60px; opacity: 0.8;">
    </div>
</div>
```

---

### Responsive Breakpoints

```css
/* Mobile */
@media (max-width: 768px) {
    .container {
        grid-template-columns: 1fr;
    }
    
    .back-button {
        position: static;
        display: inline-block;
        margin-bottom: 1rem;
    }
    
    .header h1 {
        font-size: 1.8rem;
    }
}
```

---

## 📐 Layout Patterns

### Three-Column Layout (Content Pages)
```
┌─────────────────────────────────────┐
│         Header (Full Width)         │
├──────────┬────────────────┬─────────┤
│          │                │  Back   │
│ Sidebar  │  Main Content  │ Button  │
│ (250px)  │   (Flexible)   │ (Fixed) │
│          │                │         │
└──────────┴────────────────┴─────────┘
```

### Grid Layout (Topic Cards)
```css
.topics-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 2rem;
}
```

---

## ✅ Quality Checklist

### Before Publishing a Page:

**Content:**
- [ ] All headings follow hierarchy (h1 → h2 → h3 → h4)
- [ ] Images have descriptive `alt` text
- [ ] Math equations use KaTeX syntax
- [ ] IB exam questions include mark schemes

**Navigation:**
- [ ] Back button links to correct subtopic page
- [ ] All internal links work
- [ ] Sidebar navigation is complete

**Styling:**
- [ ] No purple/violet colors used
- [ ] Consistent spacing (use CSS classes)
- [ ] Footer includes TEHS logo
- [ ] Mobile responsive (test at 768px width)

**Performance:**
- [ ] Images optimized (< 500KB each)
- [ ] No inline styles (use classes)
- [ ] External resources use CDN

---

## 🎯 Content Guidelines

### Writing Style
- **Concise:** Short paragraphs (2-3 sentences)
- **Clear:** Avoid jargon without explanation
- **Structured:** Use bullet points and numbered lists
- **Visual:** Include diagrams for complex concepts

### IB Exam Questions
```html
<details>
    <summary><strong>Question 1:</strong> [Question text] <strong>[X marks]</strong></summary>
    <div>
        <h4>Mark Scheme:</h4>
        <ul>
            <li>Point 1 <strong>[1 mark]</strong></li>
            <li>Point 2 <strong>[1 mark]</strong></li>
        </ul>
    </div>
</details>
```

### Image Captions
```html
<img src="images/topic/filename.jpeg" 
     alt="Detailed description of what the image shows" 
     class="content-image">
```

**Alt text should:**
- Describe the content (not "image of...")
- Include key labels/annotations
- Be specific (e.g., "Mitochondria showing cristae and matrix")

---

## 🔧 Common Patterns

### Key Concept Box
```html
<div class="key-concept">
    <h4>🎯 Key Concepts</h4>
    <ul>
        <li><strong>Term:</strong> Definition</li>
        <li><strong>Term:</strong> Definition</li>
    </ul>
</div>
```

### Warning Box
```html
<div class="warning-box">
    <h4>⚠️ Common Misconception</h4>
    <p>Explanation of what students often get wrong...</p>
</div>
```

### Real-Life Application
```html
<div class="real-life-box">
    <h4>🌍 Real-Life Application</h4>
    <p>How this concept applies in the real world...</p>
</div>
```

---

## 🚀 Performance Best Practices

### Image Optimization
- **Format:** JPEG for photos, PNG for diagrams
- **Size:** Max 1024px width for content images
- **Compression:** Use 80% quality for JPEGs
- **Loading:** Use `loading="lazy"` for below-fold images

### CSS Optimization
- **Single stylesheet:** All styles in `styles.css`
- **No inline styles:** Use classes
- **Minimize specificity:** Avoid deep nesting

### JavaScript
- **Defer loading:** Use `defer` attribute
- **CDN for libraries:** KaTeX, Chart.js from CDN
- **Minimal custom JS:** Only for navigation and rendering

---

**Last Updated:** 2026-02-08
**Version:** 1.0
