---
name: "chinese-page-audit"
description: "Audits Chinese HTML pages for proper Kaiti font loading, @font-face declarations, and font fallbacks. Invoke when creating or editing Chinese research pages."
---

# Chinese Page Audit

Verifies Chinese research pages follow font and typography standards.

## When to Invoke

**Trigger:** Creating or editing any Chinese language HTML page (`*-zh.html`).

**Check:** Before presenting page to user, run audit to ensure proper rendering.

## Audit Checklist

### 1. Font Declaration
- [ ] `@font-face` declaration exists in `<style>`
- [ ] Loads from `/fonts/simkai.ttf` (correct path from research pages)
- [ ] Font-family name matches what's used in body/style

### 2. Body Font Stack
- [ ] `font-family` includes Kaiti variants: `'SimKai', 'KaiTi', 'STKaiti'`
- [ ] Fallback fonts present: `'PingFang SC', 'Microsoft YaHei'`
- [ ] Generic fallback: `sans-serif`

### Correct Example
```css
@font-face {
  font-family: 'SimKai';
  src: url('../fonts/simkai.ttf') format('truetype');
  font-weight: normal;
  font-style: normal;
}
body {
  font-family: 'SimKai', 'KaiTi', 'STKaiti', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'PingFang SC', 'Microsoft YaHei', sans-serif;
}
```

### Incorrect Examples
```css
/* WRONG: No @font-face, relying on system fonts */
body {
  font-family: 'KaiTi', sans-serif; /* May not render on all systems */
}

/* WRONG: Wrong path */
@font-face {
  font-family: 'Kaiti';
  src: url('/libs/fonts/simkai.ttf'); /* Wrong location */
}
```

## Audit Process

### Step 1: Find Chinese Pages
```bash
glob "research/*-zh.html"
```

### Step 2: Read Style Section
Check for `@font-face` block and `font-family` declaration.

### Step 3: Verify Path
- Correct: `../fonts/simkai.ttf` (from research/ folder)
- Incorrect: `/fonts/simkai.ttf` or `/libs/fonts/simkai.ttf`

### Step 4: Check Font Variants
Must include: `'SimKai', 'KaiTi', 'STKaiti'` as primary fonts.

## Output Format

```markdown
## Chinese Page Audit: [filename]

### Font Declaration
- [ ] @font-face present
- [ ] Correct path: ../fonts/simkai.ttf
- [ ] Font name matches body usage

### Font Stack
- [ ] SimKai/KaiTi/STKaiti present
- [ ] PingFang SC / Microsoft YaHei fallbacks
- [ ] Generic sans-serif fallback

### Status: PASS / FAIL

### Issues Found (if any)
1. [Issue 1]
2. [Issue 2]
```

## Fix If Needed

If audit fails, add the correct declarations to the page:

```html
<style>
  @font-face {
    font-family: 'SimKai';
    src: url('../fonts/simkai.ttf') format('truetype');
    font-weight: normal;
    font-style: normal;
  }
  body {
    font-family: 'SimKai', 'KaiTi', 'STKaiti', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'PingFang SC', 'Microsoft YaHei', sans-serif;
  }
</style>
```

## Hard Rules

- **All Chinese research pages must pass this audit**
- Font must be loaded from `/fonts/simkai.ttf`, not system fonts or wrong paths
- Report issues to user but do not auto-fix without permission
