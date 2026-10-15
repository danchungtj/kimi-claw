# Admissions Essay SOP — Workflow

## Step 0: Route Check

Confirm this is really an SOP request:

- Target is UK, HK, or any country that is not the USA? → continue
- Target is a US school and the essay is about identity/growth/self → `admissions-essay-commonapp`
- User handed over an existing essay to fix → `admissions-essay-builder`
- User talks about GPTZero/Sapling scores → `text-humanizer`

If the user gives a topic without saying which essay type, infer from the destination and confirm: "This sounds like an SOP (UK style) rather than a Common App (US style) essay — correct?"

## Step 1: Intake

Collect the 8 intake questions from `SKILL.md`. Only ask what is missing. Questions 4 (inspiration), 5 (proof), and 7 (goal) are the essay's substance.

If the user gave a topic or outline: extract everything it contains first, list it back, THEN ask only for the gaps.

## Step 2: Module Mapping

Build a mapping table before writing a single sentence:

```
Module 1 INSPIRATION:      [item from outline / GAP → brainstorm options]
Module 2 COURSE CLAIM:     [major] + [specific part] + [career] + [specific part]
Module 3 PERSPECTIVE:      [current state] + [prediction] + [student's role] / GAP
Module 4 DEMONSTRATE:      [proof items, tiered] / GAP
Module 5 ROUNDING:         [hobbies/sports/performances] / GAP
Module 6 GOALS:            [goal] + [lesson callback] + [ask] / GAP
```

For every GAP, generate 2-3 options and present them as a decision for the user. Options should be *different bets* ("either A or B is believable"), not three flavors of the same sentence.

Present the mapping to the user before drafting. The user approves the skeleton, then the drafting is mechanical.

## Step 3: Draft

Two delivery modes, whichever the user asked for:

**Module brainstorm mode:** for each module, 2-3 written-out paragraph options. No need to hit word limits exactly; label each option with what it implies about the rest of the essay.

**Full draft mode:** write all 6 modules straight through, respecting word budgets:

| Module | Budget |
|---|---|
| Inspiration | ≤150 words |
| Course Claim | ≤60 words |
| Perspective of Future | ≤250 words |
| Demonstrate Passion | ≤300 words |
| Rounding | ≤60 words |
| Goals + Ask | ≤150 words |

Module order is the default but editable — the house examples keep it constant, and admissions readers expect the arc (emotion → clarity → vision → proof → person → ask).

Drafts show module headers as labels. Final text never contains them.

## Step 4: Voice and Pattern Pass

Run the draft against:

1. The 12 Hard Rules of `admissions-essay-builder` (no em dashes, teenager vocabulary, honest emotion, short declarative endings, no "this taught me", colloquial language, family/personal details)
2. Banned AI vocabulary and negative parallelisms
3. Module job descriptions — is anything doing another module's job?
4. Callback check — does Module 6 echo the Module 1 image?
5. Specificity check — are the Module 2 blanks specific (a real subfield, a real role)? Are Module 4 proofs tiered and concrete (invention > self-taught > research > reading > club)?

## Step 5: Count

Words (single statement / US-adjacent formats) vs. characters (UCAS):

```python
text = "PASTE_ESSAY_TEXT_HERE"

# Word count (single statement, ~970 budget)
print(len(text.split()), 'words')

# Character count (UCAS: 4,000 chars incl. spaces across 3 answers)
print(len(text), 'characters')
```

Count the actual final text programmatically. Never hand-estimate.

## Step 6: Format Targeting

- **Single statement:** confirm total ≤ cap. Rescale module proportions if the cap is below 970 words (Inspiration 15%, Claim 6%, Future 26%, Passion 31%, Rounding 6%, Goals 15%)
- **UCAS 2027:** distribute the 6 modules across the 3 questions per the mapping table in `SKILL.md`. Total ≤4,000 characters including spaces, ≥350 per question. Check each answer does a different job (Q1 = why/what the interest is, Q2 = what formal study taught them to DO, Q3 = what they did unprompted)
- **Short direct prompts:** pick only the modules the question needs (e.g., "Why this programme?" 300 words = compressed Inspiration + Course Claim + one Passion item)

## Step 7: Iterate and Archive

- Iterate in chat, module by module. Preserve every version on the page
- When finalized: save the workshop page to `research/admissions/essays/{student-name}-sop-{year}.html` (private, gitignored, never linked publicly), with modular draft sections and a FINAL block marked DO NOT EDIT
- Paste user-provided final text EXACTLY as provided. No corrections, no changes

## Quality Checklist

- [ ] Every one of the 6 modules present and doing exactly its own job
- [ ] Course Claim uses the near-verbatim template with SPECIFIC blanks
- [ ] Future module argues a creative prediction, then claims the student's role in it
- [ ] Passion module has at least one tier-1/2 proof (invention, build, self-taught) — club membership alone is insufficient
- [ ] Rounding has one contrast pair or honest admission
- [ ] Module 6: goal + admission of need + polite ask + callback to the opening
- [ ] No em dashes anywhere
- [ ] No AI vocabulary, no negative parallelisms
- [ ] Personal anchor present
- [ ] Word/character count verified in Python
- [ ] Format target respected (single statement / UCAS mapping / short prompt)
