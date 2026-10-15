# Admissions Essay Builder — Workflow

## Step 0: Determine Essay Type

Ask or determine:
- **UCAS (UK):** 3 questions, 4,000 characters total with spaces, 350 min per question
- **Common App (US):** 650 words main essay
- **Supplemental (US):** 150-300 words each, varies by school
- **Other:** Ask for format and limits

This determines whether to count characters (UCAS) or words (US).

## Step 1: Read and Diagnose

Read the original essay. Check against the 12 Hard Rules:

1. Are there em dashes? (Rule 1)
2. Is the vocabulary too advanced for a teenager? (Rule 2)
3. Is the student reciting knowledge instead of showing understanding? (Rule 3)
4. Is there any novel/frontier research, or just textbook material? (Rule 4)
5. Is there a personal anchor? If not, ASK the user for one. (Rule 5)
6. Is the emotion honest or performed? (Rule 6)
7. Does it have conversational rhythm, or AI-perfect structure? (Rule 7)
8. How do the sections end? Are there short declarative endings? (Rule 8)
9. Are there "this taught me" formulas? (Rule 9)
10. Is the structure too perfect? (Rule 10)
11. Are there colloquial expressions, or is it all formal? (Rule 11)
12. Are there specific personal/family details? (Rule 12)

Also check for retained AI patterns:
- Promotional language ("boasts," "vibrant," "showcasing")
- AI vocabulary ("additionally," "delve," "foster," "pivotal")
- Negative parallelisms ("not only...but also")
- Synonym cycling

Write a diagnosis summary: what's wrong, what's missing, what works.

## Step 2: Research Novel Frontiers

For each topic the essay discusses, search for:
- Current research (2024-2026) from real institutions
- Breakthroughs that challenge textbook assumptions
- Studies the student could plausibly have found and discussed with a teacher

Do NOT use the research to recite more advanced textbook material. Use it to show the student's curiosity: "I read about X and it changed how I think about Y."

Record sources. These will be cited in research notes on the HTML page.

## Step 3: Rewrite — Draft 1

Create the first rewrite draft incorporating:
- User's personal anchor (if provided)
- Novel research references
- Teenager voice (plain language, honest emotion)
- No em dashes
- Short declarative endings
- Conversational rhythm

Preserve the original essay on the HTML page, marked with a red "DO NOT USE" tag. Place Draft 1 below it, marked with a teal "REWRITE DRAFT v1" tag.

Include a "Changes Made & Why" section showing what was removed and what was added.

## Step 4: Run Python Character/Word Count

Use this Python script to count characters (UCAS) or words (US):

### For UCAS (character count with spaces):

```python
from html.parser import HTMLParser

class PreExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_pre = False
        self.pre_texts = []
        self.current = []
    def handle_starttag(self, tag, attrs):
        if tag == 'pre':
            self.in_pre = True
            self.current = []
    def handle_endtag(self, tag):
        if tag == 'pre' and self.in_pre:
            self.in_pre = False
            self.pre_texts.append(''.join(self.current))
    def handle_data(self, data):
        if self.in_pre:
            self.current.append(data)

with open(r'PATH_TO_HTML_FILE', 'r', encoding='utf-8') as f:
    html = f.read()

# Find the section to count (e.g., "FINAL VERSION" or "REWRITE DRAFT v3")
section_start = html.find('SECTION_MARKER')
section_end = html.find('END_MARKER', section_start)
section = html[section_start:section_end]

parser = PreExtractor()
parser.feed(section)

# UCAS: characters including spaces
labels = ['Q1', 'Q2', 'Q3']
total = 0
for i, t in enumerate(parser.pre_texts):
    count = len(t)
    print(f'{labels[i]}: {count:,} characters')
    total += count
print(f'Total: {total:,} characters')
print(f'Under 4000: {total <= 4000}')
print(f'Min 350 per Q: {all(len(t) >= 350 for t in parser.pre_texts)}')
```

### For Common App / US (word count):

```python
# Extract text from HTML pre tags, then count words
text = "PASTE_ESSAY_TEXT_HERE"
words = len(text.split())
print(f'Word count: {words}')
print(f'Under 650: {words <= 650}')
```

### Important counting notes:
- **UCAS counts characters including spaces and newlines.** Python's `len()` on the string is correct.
- **UCAS does NOT count the question text** toward the 4,000 limit. Only the student's answers count.
- **Em dashes (—) count as 1 character** in Python but UCAS may count them differently. Since we ban em dashes entirely (Rule 1), this is not an issue.
- **Smart quotes** may count differently. Use straight quotes in the essay.
- **Always verify the count against the actual text in the HTML file**, not a hand-typed approximation. Extract from the `<pre>` tags programmatically.

## Step 5: Iterate with User

Present the draft. The user will review and provide feedback. Common iteration patterns:

1. **Trim to fit limit:** User asks to fit a character/word limit. Cut ideas, tighten language, re-run Python count.
2. **Voice adjustment:** User says "sound more human" or "this still sounds AI." Apply more colloquial language, add personal details.
3. **Content changes:** User wants to add/remove a section. Make the change, re-run count, verify rules.
4. **User's own rewrite:** User provides their own version. Paste it EXACTLY as provided. No corrections. No changes. Mark as final.

## Step 6: Final Version

When the user confirms the final version:
1. Paste it EXACTLY as provided (no corrections, no changes)
2. Mark with green "FINAL — DO NOT EDIT" tag
3. Mark all previous drafts as "ARCHIVED"
4. Run final Python character/word count
5. Update char-count labels on the HTML page
6. Verify all 12 Hard Rules pass

## Step 7: HTML Page Structure

Every essay workshop should have an HTML page with this structure:

```
1. Top nav (back to student plans only — NO links to/from index or college plan pages)
2. Title: "UCAS Essay Workshop — [Student Name]"
3. Diagnosis section (what's wrong with the original)
4. Research Notes (novel science for each topic, with sources)
5. Original Essay (red tag, "DO NOT USE")
6. Rewrite Draft v1 (teal tag) + Changes Made summary
7. Rewrite Draft v2 (if iterated) + Changes summary
8. Rewrite Draft v3 (if iterated) + Changes summary
9. FINAL VERSION (green tag, "DO NOT EDIT")
10. (Legacy) Changes Made & Why section
```

Each draft preserves the full text in `<pre>` tags for easy extraction and counting.

CSS styling follows the admissions section dark theme:
- Background: `#0d1117`
- Cards: `#161b22` bg, `#21262d` border
- Tags: red (original/bad), teal (draft/good), yellow (note), green (final)
- `pre` tags: `white-space:pre-wrap` with `font-family:'Segoe UI'` (not monospace)

## Step 8: Verify Against Quality Checklist

Run the full checklist from SKILL.md before marking the task complete:

- [ ] Zero em dashes in the entire essay
- [ ] No AI vocabulary words
- [ ] Personal anchor present
- [ ] Technical terms explained in plain language
- [ ] At least one novel/frontier research reference
- [ ] No "this taught me" formula
- [ ] Each section ends with a short, honest, declarative statement
- [ ] No negative parallelisms
- [ ] No promotional language
- [ ] Conversational language present
- [ ] Character/word count verified via Python script
- [ ] Each UCAS question serves a different function
- [ ] All drafts preserved on the HTML page
- [ ] Final version marked "DO NOT EDIT" in green
