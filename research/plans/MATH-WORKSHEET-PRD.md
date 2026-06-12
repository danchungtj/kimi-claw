# Math Worksheet Generator — PRD

## Purpose
Generate printable A4 math practice worksheets as self-contained HTML files. Three columns per section, clean white background, with answer key on same page. Designed for an 8-year-old student practicing mental math with remainders and pattern recognition.

---

## 1. Page Layout

| Property | Screen | Print |
|---|---|---|
| Font | `'Segoe UI', Arial, sans-serif` | same |
| Font size | `16px` | same |
| Font color | `#111` | same |
| Background | white (default) | same |
| Padding | `36px 48px` | `24px 32px` |
| Page size | auto | A4 |

No headers, no titles, no name/date line. Pure problems.

---

## 2. Section Structure

Each worksheet has **3 sections** (one per divisor/multiplier). Each section is a CSS grid:

```css
.section { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 20px 80px; margin-bottom: 6px; }
```

- **3 columns**, 18 problems per section (6 rows × 3 cols = 18)
- **Vertical gap**: 20px between rows
- **Horizontal gap**: 80px between columns
- **Section bottom margin**: 6px

### Divider

Between sections, a centered underscore line:

```html
<div class="divider">_______________________________________________</div>
```

```css
.divider { text-align: center; margin: 24px 0 24px; color: #111; }
```

- **24px margin** above and below the divider

### Answer Key

After 8 `<br>` tags below the last section, an identical layout for answers:

```css
.answers .section { gap: 16px 80px; }
```

- Slightly tighter vertical gap (16px vs 20px)
- Answers span inside `<div class="answers">` wrapper
- Same 3-column grid, same dividers

---

## 3. Problem Format Specs by Operation

All problems use the format: `[expression] = [blank] ..... [blank]` where `.....` separates the quotient from the remainder (or product from carry, etc.).

### 3.1 Division (÷)

**Template**: `DD ÷ D = _____ ..... _____`

| Example | Character count |
|---|---|
| `55 ÷ 7 = _____ ..... _____` | 28 chars |
| `108 ÷ 9 = _____ ..... _____` | 29 chars |

**Rules**:
- Dividend range: 14–98 (produces quotients 2–10)
- Divisor: 7, 8, or 9 (one per section)
- All problems MUST have a non-zero remainder
- No exact-division problems (no `..... 0`)
- Within each section, mix quotient levels randomly (2 through 10)
- No answer should exceed `10 ..... X`

### 3.2 Multiplication (×)

**Template**: `DD × D = _____`

| Example | Character count |
|---|---|
| `23 × 4 = _____` | 15 chars |
| `12 × 7 = _____` | 15 chars |

**Rules**:
- Two-digit × one-digit
- Products range: 10–200
- No zero in multiplicand or multiplier
- Each section uses one fixed multiplier (e.g., all ×6)

### 3.3 Addition (+)

**Template**: `DD + DD = _____`

| Example | Character count |
|---|---|
| `47 + 38 = _____` | 16 chars |
| `56 + 29 = _____` | 16 chars |

**Rules**:
- Two-digit + two-digit
- All sums involve carrying (e.g., units column sums ≥ 10)
- Sum range: 30–180
- Each section uses numbers clustered around a theme (e.g., all sums near 100)

### 3.4 Subtraction (−)

**Template**: `DD − DD = _____`

| Example | Character count |
|---|---|
| `83 − 47 = _____` | 16 chars |
| `61 − 28 = _____` | 16 chars |

**Rules**:
- Two-digit − two-digit
- All require borrowing/regrouping (units digit of subtrahend > units digit of minuend)
- Result always positive
- Result range: 1–80

### 3.5 Order of Operations

**Template**: `(D + D) × D = _____` or `D + D × D = _____`

| Example | Character count |
|---|---|
| `(5 + 3) × 7 = _____` | 21 chars |
| `4 + 6 × 2 = _____` | 18 chars |
| `(8 − 3) × 5 = _____` | 21 chars |

**Rules**:
- Two operations, one set of parentheses
- Numbers are single-digit only (1–9)
- Operations: mix of +, −, ×, ÷
- Result range: 1–100
- Each section uses consistent operation patterns

---

## 4. Three-Column Fit Analysis

At 16px Segoe UI, estimated character widths:

| Chars | Approx width | Fits in ~220px column? |
|---|---|---|
| ≤22 chars | ~165px | Yes — comfortable |
| 23–29 chars | ~175–215px | Yes — fits but tighter |
| 30+ chars | >220px | No — would wrap |

### Column budget per operation

| Operation | Max chars | Fits 3-col? |
|---|---|---|
| Division (÷) | 29 | Yes (tight) |
| Multiplication (×) | 15 | Yes (generous) |
| Addition (+) | 16 | Yes (generous) |
| Subtraction (−) | 16 | Yes (generous) |
| Order of ops | 21 | Yes (comfortable) |

**Conclusion**: All five operation types fit within a 3-column grid at 16px. For operations with shorter expressions (×, +, −), consider increasing blanks or font size to fill visual space evenly.

---

## 5. Document Structure Template

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<style>
  body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 16px; color: #111; padding: 36px 48px; }
  .section { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 20px 80px; margin-bottom: 6px; }
  .divider { text-align: center; margin: 24px 0 24px; color: #111; }
  .answers .section { gap: 16px 80px; }
  @media print { body { padding: 24px 32px; } }
</style>
</head>
<body>

<!-- Section 1: 18 problems -->
<div class="section">
  <div>...</div>  <!-- 18 divs -->
</div>

<div class="divider">_______________________________________________</div>

<!-- Section 2: 18 problems -->
<div class="section">
  <div>...</div>  <!-- 18 divs -->
</div>

<div class="divider">_______________________________________________</div>

<!-- Section 3: 18 problems -->
<div class="section">
  <div>...</div>  <!-- 18 divs -->
</div>

<br><br><br><br><br><br><br><br>

<div class="answers">

<!-- Answer Section 1: 18 answers -->
<div class="section">
  <div>...</div>  <!-- 18 divs, same order -->
</div>

<div class="divider">_______________________________________________</div>

<!-- Answer Section 2 -->
<div class="section">
  <div>...</div>
</div>

<div class="divider">_______________________________________________</div>

<!-- Answer Section 3 -->
<div class="section">
  <div>...</div>
</div>

</div>

</body>
</html>
```

---

## 6. Generation Rules (Universal)

1. **All problems have non-zero second operand** — no divide-by-zero, no multiply-by-zero
2. **All remainders are non-zero** — file must not contain `..... 0` (applies to division)
3. **Answers span the designated range** — typically quotients/products 2–10 for 789 division
4. **Randomized order** — problems within a section should NOT be sorted ascending
5. **No duplicates within a file** — all 54 problems across 3 sections are unique
6. **Answer key order matches problem order exactly** — left-to-right, top-to-bottom in the grid
7. **Three files per "set"** — `_01`, `_02`, `_03` for variation, zero overlap in problems

---

## 7. Naming Convention

```
{OPERATION}_{DIFFICULTY}_{NUMBER}.html
```

Examples:
- `789_01.html` — division by 7/8/9, variation 1
- `mult6_02.html` — multiplication by 6, variation 2
- `add_carry_03.html` — addition with carrying, variation 3
- `sub_borrow_01.html` — subtraction with borrowing, variation 1
- `ordermix_02.html` — order of operations, variation 2

---

## 8. Future Variations

| Operation | Section theme | Example |
|---|---|---|
| Division | by 4/5/6 | `456_01.html` |
| Division | by 2/3/4 | `234_01.html` |
| Multiplication | ×6/×7/×8 | `mult678_01.html` |
| Multiplication | ×3/×4/×5 | `mult345_01.html` |
| Addition | sum ~50/75/100 | `add50_01.html` |
| Subtraction | borrow across tens/hundreds | `sub_borrow_01.html` |
| Mixed ops | + and − combined | `mixed_addsub_01.html` |
| Order of ops | × and + with () | `ordermix_01.html` |

---

## 9. Print Verification

Print from Chrome/Edge with:
- **Margins**: Default (or Minimum)
- **Scale**: 100% (or "Fit to page" if needed)
- **Background graphics**: ON (not needed for this plain design)
- **Paper size**: A4

All 54 problems + answer key should fit on a single A4 page.
