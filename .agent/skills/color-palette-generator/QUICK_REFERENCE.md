# Color Palette Generator - Quick Reference

## 🎨 One-Command Palette

```powershell
Generate-ColorPalette -Theme "educational" -Mode "light"
```

---

## 📋 Available Themes

| Theme | Use For | Colors |
|-------|---------|--------|
| `educational` | Student apps | Blue, Green, Orange |
| `playful` | Games, demos | Cyan, Pink, Yellow |
| `professional` | Dashboards | Indigo, Teal, Amber |
| `nature` | Science apps | Green, Blue, Orange |
| `tech` | AI, coding | Blue, Lime, Cyan |

---

## 🌓 Light & Dark Mode

```powershell
# Light mode
Generate-ColorPalette -Theme "educational" -Mode "light"

# Dark mode
Generate-ColorPalette -Theme "professional" -Mode "dark"
```

---

## 📤 Export Formats

```powershell
# CSS
Generate-ColorPalette -Theme "educational" -ExportFile "colors.css"

# Tailwind
Generate-ColorPalette -Theme "educational" -OutputFormat "tailwind"

# JSON
Generate-ColorPalette -Theme "educational" -OutputFormat "json"
```

---

## 🎨 Custom Primary Color

```powershell
Generate-ColorPalette -PrimaryColor "#0ea5e9"
```

---

## ♿ Accessibility Check

```powershell
$palette = Generate-ColorPalette -Theme "educational"
Test-ColorAccessibility -Palette $palette
```

---

## 🚫 Design Rules

**✅ DO:**
- Use vibrant colors
- Ensure 4.5:1 contrast
- Support dark mode

**❌ DON'T:**
- Use purple/violet (BANNED)
- Use generic colors
- Low contrast

---

## 🇨🇳 Cultural Colors

| Color | Meaning | Use |
|-------|---------|-----|
| Red | Success | Achievements |
| Gold | Premium | Special features |
| Green | Growth | Progress |
| Blue | Trust | Primary actions |

---

## 📝 Pre-Made Palettes

### IB Curriculum
```css
--primary: #2563eb;   /* Blue */
--secondary: #10b981; /* Green */
--accent: #f59e0b;    /* Orange */
```

### IELTS Practice
```css
--primary: #0ea5e9;   /* Cyan */
--secondary: #14b8a6; /* Teal */
--accent: #f59e0b;    /* Orange */
```

### AI Projects
```css
--primary: #3b82f6;   /* Electric Blue */
--secondary: #84cc16; /* Lime */
--accent: #22d3ee;    /* Cyan */
```

---

**Full docs:** `.agent/skills/color-palette-generator/SKILL.md`
