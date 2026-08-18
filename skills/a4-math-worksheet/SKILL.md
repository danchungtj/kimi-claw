---
name: a4-math-worksheet
description: Create printable A4 math worksheets for elementary students (ages 6-10). Produces clean HTML pages that print perfectly on A4 paper with space for handwritten work. Supports problem sets, guided fill-in-the-blank exercises, trick explanation pages, and answer keys. Uses proven CSS template tested across 21+ worksheet pages.
trigger: "math worksheet", "worksheet", "printable math", "A4 worksheet", "practice problems", "math practice page", "division worksheet", "multiplication worksheet", "addition worksheet", "subtraction worksheet"
---

# A4 Math Worksheet Skill

Creates clean, printable HTML math worksheets that fit perfectly on A4 paper. Designed for Dan's 8-year-old son. Tested across 21+ worksheets covering division, multiplication, mental math tricks, and number splitting.

---

## Core Principles

1. **Print-first design** — Every page must print cleanly on A4 with no cut-offs
2. **Room to work** — Blank space below each problem for handwritten work (no lines/underscores)
3. **Answer key on page 2** — Use `page-break-before: always` to separate answers
4. **Progressive difficulty** — Easy → Medium → Hard within each page
5. **Plain language** — Instructions a kid can read; trick explanations a 15-year-old would understand

---

## CSS Template — Proven and Tested

Use this exact CSS. It has been tested across 21 worksheets and prints perfectly on A4.

### Basic problem-set page (like `239_01.html` / `division-split-*.html`)

```css
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 16px; color: #111; padding: 30px 44px; }
h1 { font-size: 19px; margin: 0 0 3px; }
.hint { font-size: 13px; color: #333; margin: 0 0 10px; line-height: 1.4; }
.hint b { color: #111; }
.section { display: grid; grid-template-columns: 1fr 1fr; gap: 10px 70px; margin-bottom: 2px; }
.problem .q { font-size: 17px; line-height: 1.3; }
.work { height: 24px; margin-top: 4px; }          /* BLANK space for handwriting — NO border */
.divider { text-align: center; margin: 10px 0; color: #555; letter-spacing: 3px; font-size: 13px; }
.label { font-size: 13px; color: #b8860b; font-weight: bold; margin: 0 0 4px; }
.answers { page-break-before: always; padding-top: 8px; }
.answers .ans { font-size: 14px; line-height: 1.5; white-space: nowrap; }
@media print { body { padding: 20px 28px; } }
```

### Key CSS decisions (do NOT change without testing)

| Property | Value | Why |
|----------|-------|-----|
| `body padding` | `30px 44px` screen, `20px 28px` print | Keeps content within A4 margins when printed |
| `grid-template-columns` | `1fr 1fr` | **2 columns** — gives enough width for each problem + room to write |
| `gap` | `10px 70px` | 10px vertical (tight rows), 70px horizontal (generous gap between columns) |
| `.work height` | `24px` | ~1.5 blank lines of writing space. Use TWO `.work` divs per problem for more space |
| `.work border` | **NONE** (no `border-bottom`) | Dan confirmed: no visible lines under problems — kid writes in blank space |
| `font-size` | `16px` body, `17px` problems | Large enough for an 8-year-old to read and write |
| `@media print` | Reduces padding | Prevents content overflow on physical A4 |

### For trick-explanation pages (like `times-9-trick.html`)

Add these callout/visual styles on top of the basic template:

```css
/* Gold callout box for trick explanations */
.trick-box { background: #fffbe6; border: 2px solid #e8c84c; border-radius: 8px;
             padding: 10px 16px; margin: 8px 0 12px; font-size: 14px; line-height: 1.5; }
.trick-box b { color: #8a6d00; }

/* Green example box for worked examples */
.example-box { background: #eef7ee; border: 2px solid #6caa6c; border-radius: 8px;
               padding: 10px 16px; margin: 8px 0 12px; font-size: 14px; line-height: 1.8; }
.example-box b { color: #2d6a2d; }

/* Pattern table (for showing full times tables) */
.pattern-table { display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px 18px;
                 margin: 6px 0 10px; font-size: 15px; }
.pattern-table div { padding: 3px 8px; background: #f0f0f0; border-radius: 4px; }

/* Guided fill-in-the-blank problems */
.guided { font-size: 15px; line-height: 1.6; margin-bottom: 4px; }
.guided .blank { display: inline-block; border-bottom: 1.5px solid #888;
                 min-width: 40px; text-align: center; }

/* Section sub-headers — gold/amber */
h2 { font-size: 16px; margin: 16px 0 6px; color: #b8860b; }
```

### For 3-column simple worksheets (like original `239_01.html`)

When problems are very short (e.g., simple division with just `_____ ..... _____`):

```css
.section { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 20px 80px; }
```

Use 3 columns only when problems are single-line with no work space needed.

---

## Problem Capacity — How Many Fit on A4

### 2-column layout (with work space) — RECOMMENDED
- **20 problems** per page (10 per section × 2 sections)
- Each problem gets 2 blank `.work` divs (≈2 lines of writing space)
- Sections separated by a `.divider` line
- This is the sweet spot — fits one A4 page with answer key on page 2

### 3-column layout (no work space)
- **54 problems** per page (18 per section × 3 sections)
- Use only for simple fill-in-the-answer problems
- Original `239_01.html` layout

### Trick-explanation pages
- **30 problems max** across 3 practice sections
- Trick explanations take significant vertical space
- Use `page-break-before: always` before the answer section

### Big-number splitting pages
- **18 problems** per page (6 easy + 6 medium + 6 hard)
- Use `.label` headers (gold/amber) to separate difficulty levels
- More work space needed (2 `.work` divs per problem)

---

## Problem Design Guidelines

### Age-appropriate math (8-year-old, Grade 2-3)

| Topic | Example | Constraints |
|-------|---------|-------------|
| Division by splitting | `91 ÷ 7 = ?` | Quotient 11-20; both split parts in ×1-10 table |
| Big number splitting | `372 ÷ 2 = ?` | Numbers 20-400; split into 2-4 friendly parts |
| Multiplication tricks | `9 × 7 = ?` | Use ×1-10 tables; guided then mixed |
| Mental math | `8 + 5 = ?` | Make-a-ten, compensation, round-and-adjust |
| Chunking division | `85 ÷ 5 = ?` | Pull out 10-group chunks; add partial quotients |

### Problem design rules

1. **Zero remainders** — Dan confirmed: no remainder problems (except existing `239_01.html` type)
2. **Friendly splits** — Every hard problem must have at least ONE clean split path where all parts are in the ×1-10 table
3. **Progressive difficulty** — Easy (2-digit) → Medium (3-digit, obvious split) → Hard (3-digit, multi-step split)
4. **No tricks that don't scale** — Finger tricks only work 1-10; always note limitations
5. **Answer key shows ONE possible split** — Note: "Your splits may look different — that's OK!"

---

## Page Structure Template

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>[Worksheet Title]</title>
<style>
/* Paste CSS from above */
</style>
</head>
<body>

<h1>[Worksheet Title]</h1>
<p class="hint">[One-line instruction + worked example in bold]</p>

<p class="label">Easy — [description]</p>
<div class="section">
  <div class="problem"><div class="q">[Problem] = _____</div><div class="work"></div><div class="work"></div></div>
  <!-- repeat 5 more -->
</div>

<div class="divider">— — — — — — — — — — — — — — — — — — — —</div>

<p class="label">Medium — [description]</p>
<div class="section">
  <!-- 6 medium problems -->
</div>

<div class="divider">— — — — — — — — — — — — — — — — — — — —</div>

<p class="label">Hard — [description]</p>
<div class="section">
  <!-- 6 hard problems -->
</div>

<!-- Answer key — page 2 -->
<div class="answers">
<h1>Answers — [Title]</h1>
<p class="hint">These are <b>one</b> way to split. Your splits may look different — that's OK!</p>

<p class="label">Easy</p>
<div class="section">
  <div class="problem"><div class="ans">[Problem] = [Answer] &nbsp;([split chain])</div></div>
  <!-- repeat -->
</div>
<!-- repeat for Medium, Hard -->
</div>

</body>
</html>
```

---

## File Naming Convention

- **Descriptive names** — Dan confirmed: use descriptive names, not `239_05.html`
- Pattern: `[topic]-[detail].html`
- Examples: `division-split-by-6-and-7.html`, `times-9-trick.html`, `split-big-numbers-by-5.html`
- All worksheets go in `research/learning/`
- Update `research/learning/index.html` after creating new pages

---

## Index Page Updates

After creating a worksheet, add it to the Math Worksheets card in `index.html`:

```html
<div class="worksheet-links">
  <a href="[filename].html">[Link Text]</a> ·
  <!-- other links -->
</div>
```

Group worksheets by category with `<div class="card-meta">` sub-headers:
- Kid Math Worksheets (basic practice)
- Division by Splitting
- Mental Math Tricks
- Big Number Splitting

Update the worksheet count in `<h2>`: `6 guides · N printable math worksheets`

---

## Checklist Before Publishing

- [ ] Problems fit on one A4 page (print preview or browser test)
- [ ] Answer key on page 2 (`page-break-before: always`)
- [ ] No visible lines under problems (`.work` has no border)
- [ ] Progressive difficulty (easy → medium → hard)
- [ ] Answer key shows split chains for division problems
- [ ] Descriptive filename
- [ ] Added to `index.html`
- [ ] Worksheet count updated in `<h2>` header
