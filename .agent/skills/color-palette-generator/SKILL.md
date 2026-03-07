---
name: Color Palette Generator
description: Generate accessible, harmonious color palettes for educational apps. Ensures WCAG compliance, cultural appropriateness, and visual hierarchy for student-facing interfaces.
trigger: "generate color palette", "create color scheme", "design colors"
priority: P1
---

# Color Palette Generator

> **Purpose:** Generate accessible, harmonious color palettes for educational apps. Ensures WCAG AA/AAA compliance, cultural appropriateness for Chinese students, and clear visual hierarchy. No purple/violet colors (per design standards).

---

## 🎯 Use Cases

### When to Use This Skill

**Trigger Phrases:**
- "Generate color palette for my app"
- "Create color scheme for dashboard"
- "Design accessible colors"
- "Generate theme colors"

**Primary Use:**
- Educational app UI design
- Student-facing interfaces
- Dashboard color schemes
- Dark/light mode themes
- Accessible color combinations

---

## 🎨 Design Principles

### Core Rules (From User Profile)

**✅ DO:**
- Use vibrant, engaging colors
- Ensure WCAG AA contrast (4.5:1 text, 3:1 UI)
- Create clear visual hierarchy
- Support dark mode
- Use culturally appropriate colors for China

**❌ DON'T:**
- Use purple/violet (#800080, #9370DB, etc.) - **BANNED**
- Use generic primary colors (plain red, blue, green)
- Create low-contrast combinations
- Use colors with negative cultural meanings

---

## 💻 Quick Start

### One-Command Palette Generation

```powershell
Generate-ColorPalette -Theme "educational" -Mode "light"
```

**Output:**
```css
/* Primary Colors */
--primary: #2563eb;      /* Blue - Trust, Learning */
--primary-dark: #1e40af;
--primary-light: #60a5fa;

/* Secondary Colors */
--secondary: #10b981;    /* Green - Success, Growth */
--secondary-dark: #059669;
--secondary-light: #34d399;

/* Accent Colors */
--accent: #f59e0b;       /* Orange - Energy, Attention */
--accent-dark: #d97706;
--accent-light: #fbbf24;

/* Neutral Colors */
--gray-50: #f9fafb;
--gray-900: #111827;

/* Semantic Colors */
--success: #10b981;
--warning: #f59e0b;
--error: #ef4444;
--info: #3b82f6;
```

---

## 📋 Main Function: Generate-ColorPalette

### Full Syntax

```powershell
Generate-ColorPalette `
    -Theme "educational" `
    -Mode "light" `
    -PrimaryColor "#2563eb" `
    -OutputFormat "css" `
    -VerifyAccessibility $true `
    -ExportFile "colors.css"
```

### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `Theme` | string | `"educational"` | Palette theme |
| `Mode` | string | `"light"` | Light or dark mode |
| `PrimaryColor` | string | Auto-generated | Custom primary color |
| `OutputFormat` | string | `"css"` | css, scss, json, tailwind |
| `VerifyAccessibility` | bool | `$true` | WCAG compliance check |
| `ExportFile` | string | `null` | Export to file |

---

## 🎨 Available Themes

### 1. Educational (Default)

**Use for:** Student-facing apps, learning platforms

**Colors:**
- Primary: Blue (#2563eb) - Trust, intelligence
- Secondary: Green (#10b981) - Growth, success
- Accent: Orange (#f59e0b) - Energy, attention

**Mood:** Professional, trustworthy, encouraging

---

### 2. Playful

**Use for:** Games, interactive demos, young students

**Colors:**
- Primary: Cyan (#06b6d4) - Fun, creativity
- Secondary: Pink (#ec4899) - Friendly, approachable
- Accent: Yellow (#eab308) - Joy, optimism

**Mood:** Fun, energetic, engaging

---

### 3. Professional

**Use for:** Dashboards, admin panels, teacher tools

**Colors:**
- Primary: Indigo (#4f46e5) - Authority, sophistication
- Secondary: Teal (#14b8a6) - Balance, clarity
- Accent: Amber (#f59e0b) - Warmth, attention

**Mood:** Serious, reliable, efficient

---

### 4. Nature

**Use for:** Science apps, environmental projects

**Colors:**
- Primary: Forest Green (#059669) - Growth, nature
- Secondary: Sky Blue (#0ea5e9) - Clarity, freshness
- Accent: Sunset Orange (#fb923c) - Warmth, energy

**Mood:** Calm, organic, balanced

---

### 5. Tech

**Use for:** Coding apps, AI projects, tech demos

**Colors:**
- Primary: Electric Blue (#3b82f6) - Innovation, tech
- Secondary: Lime (#84cc16) - Energy, modernity
- Accent: Cyan (#22d3ee) - Digital, futuristic

**Mood:** Modern, cutting-edge, dynamic

---

## 📝 Example Usage

### Example 1: Educational App (Light Mode)

```powershell
Generate-ColorPalette -Theme "educational" -Mode "light" -ExportFile "css/colors.css"
```

**Output (colors.css):**
```css
:root {
  /* Primary */
  --primary-50: #eff6ff;
  --primary-500: #2563eb;
  --primary-900: #1e3a8a;
  
  /* Secondary */
  --secondary-50: #ecfdf5;
  --secondary-500: #10b981;
  --secondary-900: #064e3b;
  
  /* Accent */
  --accent-50: #fffbeb;
  --accent-500: #f59e0b;
  --accent-900: #78350f;
  
  /* Backgrounds */
  --bg-primary: #ffffff;
  --bg-secondary: #f9fafb;
  
  /* Text */
  --text-primary: #111827;
  --text-secondary: #6b7280;
}
```

---

### Example 2: Dark Mode Dashboard

```powershell
Generate-ColorPalette -Theme "professional" -Mode "dark" -ExportFile "css/dark-theme.css"
```

**Output:**
```css
:root[data-theme="dark"] {
  /* Backgrounds */
  --bg-primary: #111827;
  --bg-secondary: #1f2937;
  --bg-tertiary: #374151;
  
  /* Text */
  --text-primary: #f9fafb;
  --text-secondary: #d1d5db;
  
  /* Primary */
  --primary-500: #6366f1;
  
  /* Borders */
  --border-color: #374151;
}
```

---

### Example 3: Custom Primary Color

```powershell
Generate-ColorPalette `
    -Theme "educational" `
    -PrimaryColor "#0ea5e9" `
    -OutputFormat "tailwind"
```

**Output (tailwind.config.js):**
```javascript
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#f0f9ff',
          500: '#0ea5e9',
          900: '#0c4a6e',
        },
        secondary: {
          500: '#10b981',
        },
      },
    },
  },
}
```

---

### Example 4: Accessibility Verification

```powershell
$palette = Generate-ColorPalette -Theme "educational"
Test-ColorAccessibility -Palette $palette
```

**Output:**
```
✅ Primary on white: 7.2:1 (WCAG AAA)
✅ Secondary on white: 4.8:1 (WCAG AA)
✅ Accent on white: 5.1:1 (WCAG AA)
⚠️ Light gray on white: 2.1:1 (FAIL - use darker)
```

---

## 🎨 Color Psychology (Chinese Context)

### Culturally Appropriate Colors

| Color | Meaning in China | Use For |
|-------|------------------|---------|
| **Red** | Luck, celebration, success | Success messages, highlights |
| **Gold/Yellow** | Royalty, prosperity | Premium features, achievements |
| **Green** | Growth, harmony, health | Progress, completion |
| **Blue** | Trust, technology, calm | Primary actions, links |
| **Orange** | Energy, creativity | Call-to-action, warnings |

### Colors to Avoid

| Color | Why Avoid | Alternative |
|-------|-----------|-------------|
| **Purple** | Design ban (user preference) | Use blue or teal |
| **White** | Death, mourning (in some contexts) | Use light gray (#f9fafb) |
| **Black** | Negative, unlucky | Use dark gray (#111827) |

---

## ♿ Accessibility Standards

### WCAG Contrast Ratios

**Text:**
- Normal text (< 18px): 4.5:1 (AA), 7:1 (AAA)
- Large text (≥ 18px): 3:1 (AA), 4.5:1 (AAA)

**UI Components:**
- Buttons, borders, icons: 3:1 minimum

### Automatic Verification

```powershell
function Test-Contrast {
    param(
        [string]$Foreground,
        [string]$Background
    )
    
    $ratio = Calculate-ContrastRatio -Fg $Foreground -Bg $Background
    
    if ($ratio -ge 7.0) {
        Write-Host "✅ AAA: $ratio`:1" -ForegroundColor Green
    } elseif ($ratio -ge 4.5) {
        Write-Host "✅ AA: $ratio`:1" -ForegroundColor Yellow
    } else {
        Write-Host "❌ FAIL: $ratio`:1" -ForegroundColor Red
    }
}
```

---

## 🎨 Output Formats

### CSS Variables

```css
:root {
  --primary: #2563eb;
  --secondary: #10b981;
  --accent: #f59e0b;
}
```

### SCSS Variables

```scss
$primary: #2563eb;
$secondary: #10b981;
$accent: #f59e0b;
```

### JSON

```json
{
  "primary": "#2563eb",
  "secondary": "#10b981",
  "accent": "#f59e0b"
}
```

### Tailwind Config

```javascript
colors: {
  primary: '#2563eb',
  secondary: '#10b981',
  accent: '#f59e0b',
}
```

---

## 🌓 Dark Mode Support

### Automatic Dark Mode Generation

```powershell
# Generate both light and dark
Generate-ColorPalette -Theme "educational" -Mode "light" -ExportFile "light.css"
Generate-ColorPalette -Theme "educational" -Mode "dark" -ExportFile "dark.css"
```

### Dark Mode Rules

**Backgrounds:**
- Light mode: White → Light gray
- Dark mode: Dark gray → Darker gray

**Text:**
- Light mode: Dark gray → Medium gray
- Dark mode: White → Light gray

**Colors:**
- Slightly desaturated in dark mode
- Higher luminance for better visibility

---

## 🎨 Advanced Features

### Gradient Generation

```powershell
Generate-Gradient -From "#2563eb" -To "#10b981" -Steps 5
```

**Output:**
```css
background: linear-gradient(135deg, #2563eb 0%, #10b981 100%);
```

---

### Complementary Colors

```powershell
Get-ComplementaryColors -BaseColor "#2563eb"
```

**Output:**
```
Primary: #2563eb (Blue)
Complementary: #eb7525 (Orange)
Triadic: #25eb75, #7525eb
Analogous: #2575eb, #2551eb
```

---

### Color Blindness Simulation

```powershell
Test-ColorBlindness -Palette $palette -Type "deuteranopia"
```

**Output:**
```
✅ Primary/Secondary distinguishable
⚠️ Accent/Warning may be confused
💡 Suggestion: Add icons or patterns
```

---

## 🎓 Educational Use Cases

### Student Dashboard

```powershell
Generate-ColorPalette `
    -Theme "educational" `
    -Mode "light" `
    -ExportFile "student-dashboard.css"
```

**Use:**
- Primary: Navigation, buttons
- Secondary: Success states, completed tasks
- Accent: Notifications, highlights

---

### IELTS Practice App

```powershell
Generate-ColorPalette `
    -Theme "professional" `
    -Mode "light" `
    -PrimaryColor "#0ea5e9"
```

**Use:**
- Primary: Speaking practice button
- Secondary: Correct answers
- Accent: Timer, urgency

---

### Three.js Demo Gallery

```powershell
Generate-ColorPalette `
    -Theme "tech" `
    -Mode "dark" `
    -ExportFile "gallery-dark.css"
```

**Use:**
- Primary: Project cards
- Secondary: Category tags
- Accent: Featured projects

---

## 🛠️ Troubleshooting

### Common Issues

**Issue: "Colors look washed out"**
```
Solution: Increase saturation
-PrimaryColor "#2563eb" (60% saturation)
→ "#1d4ed8" (70% saturation)
```

**Issue: "Text is hard to read"**
```
Solution: Check contrast
Test-Contrast -Foreground "#6b7280" -Background "#ffffff"
If < 4.5:1, use darker gray
```

**Issue: "Dark mode looks too bright"**
```
Solution: Reduce luminance
--bg-primary: #111827 (darker)
--text-primary: #d1d5db (less bright)
```

---

## 🔗 Integration with Other Skills

### Works With

1. **`@[skills/frontend-design]`**
   - Uses color palettes in UI design
   - Ensures design consistency

2. **`@[skills/ai-image-generator]`**
   - Generate backgrounds matching color scheme

3. **`@[skills/code-to-video]`**
   - Use brand colors in video title screens

---

## 📝 Quick Reference

### Most Common Commands

```powershell
# Educational app (light)
Generate-ColorPalette -Theme "educational" -Mode "light"

# Dashboard (dark)
Generate-ColorPalette -Theme "professional" -Mode "dark"

# Custom primary
Generate-ColorPalette -PrimaryColor "#0ea5e9"

# Export to CSS
Generate-ColorPalette -Theme "educational" -ExportFile "colors.css"

# Test accessibility
Test-ColorAccessibility -Palette $palette

# Generate gradient
Generate-Gradient -From "#2563eb" -To "#10b981"
```

---

## 🎨 Pre-Made Palettes

### IB Curriculum (Blue/Green)

```css
--primary: #2563eb;    /* Blue - Academic */
--secondary: #10b981;  /* Green - Growth */
--accent: #f59e0b;     /* Orange - Energy */
```

### IELTS Practice (Cyan/Teal)

```css
--primary: #0ea5e9;    /* Cyan - Communication */
--secondary: #14b8a6;  /* Teal - Clarity */
--accent: #f59e0b;     /* Orange - Urgency */
```

### AI Projects (Electric Blue/Lime)

```css
--primary: #3b82f6;    /* Blue - Technology */
--secondary: #84cc16;  /* Lime - Innovation */
--accent: #22d3ee;     /* Cyan - Digital */
```

---

**Last Updated:** 2026-01-27  
**Priority:** P1 (UI Design)  
**Trigger:** `generate color palette`, `create color scheme`, `design colors`  
**Dependencies:** None (pure color theory)
