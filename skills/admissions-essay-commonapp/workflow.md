# Admissions Essay Common App — Workflow

## Step 0: Route Check

Confirm this is a US personal statement request:

- US school + personality/growth/identity essay → continue
- Non-US career-focused essay → `admissions-essay-sop`
- Existing essay to fix or humanize → `admissions-essay-builder`
- AI-detection score talk → `text-humanizer`
- UC PIQs (350 words, 4 of 8) or supplementals → different instrument; do not force the Story Loop onto a 150-word supplemental

If the user gives a topic without naming the essay type, infer from destination and confirm.

## Step 1: Story Inventory

Before any mapping, collect the raw material (the intake questions in `SKILL.md`). The three things that matter most:

1. **A frame story candidate** (Story 1): a place, ritual, or recurring scene that could open AND close the essay
2. **Negative material** (Stories 2/3): failures, mistakes, bad things — the darker the better, because the lessons are withheld anyway
3. **A change moment** (the Turn): when the student did something differently

And optionally: a motif (recurring image), and the wisdom in the student's own words.

If material is thin, run the module brainstorm mode (Step 2B) instead of drafting. Do not invent family stories or tragedies — ask for them.

## Step 2: Story Mapping

**Step 2A — choose the benchmark** (from the mode tiers in `SKILL.md`):

- Two negative stories + a frame place/ritual → **BENCHMARK 1: GOOD** (the default)
- A genuine recurring motif + a literary student → **GOOD, MEMORABLE WITH STYLE variant** (advanced)
- Genuinely funny, self-aware, rule-breaking student → **BENCHMARK 2: RULE BREAKER** (the ceiling)

We generate ONLY at benchmark tier or above. FORGETTABLE and AVERAGE in the house file are counter-examples, never targets:

- **Falling to FORGETTABLE** (Turn written as a summary list, wisdom borrowed from a quote) → structural failure, re-scene the Turn before continuing
- **Falling to AVERAGE** (one linear storyline, no loop, wisdom stated on schedule) → the intake did not go deep enough. Return to Step 1 and hunt for the frame story (a recurring place, ritual, object, or person). If it still is not there, deliver the module brainstorm with an explicit list of what is missing — never a single-incident draft

**Step 2B — build the loop map** (this is the deliverable when the user wants "ideas for each module"):

```
STORY 1 (frame):        [place/ritual/scene]
  1A opening moment:      [the partial scene + the mystery question]
  1B turn moment:         [same situation, done differently → success]
STORY 2:                [negative story, lesson withheld]
STORY 3:                [second negative story, or Story 2 going deeper]
THE GREATER WISDOM:     [student's own plain words for why the Turn worked]
LOOP ANSWER:            [the sentence that answers the opening question]
MOTIF (if any):         [recurring image that connects the parts]
```

Present the map to the user before drafting. A wrong loop map wastes an entire draft; a right one makes the writing mechanical.

**Step 2C — match the prompt.** Only after the map is set, pick which of the 7 prompts the built story serves (usually 1, 2, or 5). The story chooses the prompt, never the reverse.

## Step 3: Draft

Write all six modules respecting the 650-word budget (Opening 100-120 / Story 2 120-150 / Story 3 100-120 / Turn 100-130 / Wisdom 80-100 / Conclusion 50-80).

Drafting order that works: write the Turn and the Wisdom FIRST (they are the essay's engine), then the opening and conclusion so the loop locks, then the negative middle. Present the draft in reading order regardless of writing order.

Drafts carry module labels for the user; final text has none.

## Step 4: Loop Verification

Check every item:

- [ ] Opening ends with a question or unresolved mystery
- [ ] The mystery's theme relates to Stories 2 and 3
- [ ] Stories 2 and 3 contain NO lessons — no wisdom leaking early
- [ ] The Turn is a SCENE (time passes, action happens), not a summary list
- [ ] In the Turn the student does something they did NOT do in Stories 2/3
- [ ] The Greater Wisdom is in the student's own plain words — no "this taught me," no borrowed aphorism
- [ ] The Conclusion answers the opening question / resolves the mystery
- [ ] The motif (if present) appears in opening AND conclusion

A failed loop item is a structural fix, not a wording fix. Re-map before re-drafting.

## Step 5: Voice and Pattern Pass

1. The 12 Hard Rules of `admissions-essay-builder`: no em dashes, teenager vocabulary, honest emotion, short declarative endings, imperfect structure, family/personal fingerprint details
2. Banned AI vocabulary (delve, foster, pivotal, showcase, resilient, journey, tapestry...) and negative parallelisms
3. Benchmark-specific checks:
   - MEMORABLE WITH STYLE variant: chapter titles are stylistic puns, not module labels; the motif is real and recurring
   - RULE BREAKER: flag every broken convention to the user explicitly
   - Tier check: a draft that reads AVERAGE (single linear storyline, wisdom stated on schedule) or FORGETTABLE (list-Turn, borrowed wisdom) is non-compliant — the floor is GOOD
4. Read the Greater Wisdom paragraph aloud test: would the student actually say this sentence? If not, ask them to say it once in their words and use that

## Step 6: Count

```python
text = "PASTE_ESSAY_TEXT_HERE"
print(len(text.split()), 'words')   # must be ≤650, ≥250
```

Count programmatically from the exact final text. Never hand-estimate.

## Step 7: Iterate and Archive

- Iterate in chat, module by module. Preserve all versions
- User-provided final text is pasted EXACTLY as provided — no corrections, no changes
- Final version archived on a private workshop page at `research/admissions/essays/{student-name}-commonapp-essay-{year}.html` (gitignored, never linked publicly), FINAL block marked DO NOT EDIT

## Quality Checklist

- [ ] All 6 loop modules present and in the structure of the chosen mode
- [ ] Loop verification (Step 4) passes fully
- [ ] Prompt matched after the story was built, and named on the page
- [ ] 650-word budget respected; count verified in Python
- [ ] Zero em dashes
- [ ] No AI vocabulary, no negative parallelisms, no "this taught me"
- [ ] Personal fingerprint details present (only-this-student specifics)
- [ ] The Greater Wisdom sounds like the student, not a quote
- [ ] Draft archived privately; nothing linked from public pages
