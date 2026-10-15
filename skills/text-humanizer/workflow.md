# Text Humanizer Workflow

## Trigger Conditions

Invoke this workflow ONLY when the user explicitly asks to:
- "Humanize this text"
- "Make this pass GPTZero"
- "Make this pass Sapling"
- "Lower the AI detection score"
- "This scored X% on GPTZero, fix it"
- "This scored X% on Sapling, fix it"
- "Humanize the text"

Do NOT invoke for general essay editing, UCAS workshops, or Common App workshops. Those use the admissions-essay-builder skill.

## CRITICAL: Two Modes of Operation

**Mode 1: Diagnostic (Default)** — AI diagnoses what differs from the human baseline and recommends patterns. The HUMAN does the editing. Safer, produces better results.

**Mode 2: AI Rewrite (When explicitly requested)** — AI rewrites text using the 30-pattern library as a generation guide. Warning: AI-applied patterns can still be detected. Always verify after rewriting. If scores are worse, discard and use Mode 1.

**When to use which mode:**
- Mode 1: When the user says "diagnose this," "what's wrong," "why is this flagged"
- Mode 2: When the user says "rewrite this," "fix this," "humanize this," "try to make this pass"

## Workflow Steps

### Step 1: Identify the Human Baseline

Ask the user: "Which paragraphs/sentences test as 0% on the detectors?"

If the user has tested individual paragraphs, the 0% paragraphs are the HUMAN BASELINE. These represent the author's natural voice that detectors read as human.

If no paragraph-level testing has been done, recommend that the user test each paragraph individually to find the baseline.

### Step 2: Analyze the 0% Baseline Paragraph

Read the 0% paragraph carefully and compare it against the **30-pattern Human Baseline Pattern Library** in SKILL.md. Identify which patterns the baseline paragraph exhibits.

The 30 patterns are organized into 8 categories:
- **A: Grammar & Syntax** (Patterns 1-5) — wrong relative pronoun, missing subject, double conjunction, preposition endings, missing Oxford comma
- **B: Vocabulary & Word Choice** (Patterns 6-9) — ESL near-misses, colloquial intensifiers, formal verbs in casual contexts, vague determiners
- **C: Structure & Rhythm** (Patterns 10-14) — asymmetric pairs, conceptual parallelism, repetition with variation, moderate paragraph variation, "And" openings
- **D: Emotional Expression** (Patterns 15-18) — simple declarations, exclamation marks, deflation, narrator as secondary
- **E: Content & Detail** (Patterns 19-21) — purposeless details, unexplained technical terms, "a type of" qualifiers
- **F: Paradox & Contradiction** (Patterns 22-23) — unexplained paradoxes, sincere cliches
- **G: Punctuation & Typography** (Patterns 24-27) — ellipsis endings, colons for emphasis, demonstrative "that," double spaces
- **H: Register & Flow** (Patterns 28-30) — sudden register elevation, consistent "our," present perfect endings

Write down which patterns the baseline paragraph exhibits. This is the standard every other paragraph should meet.

### Step 3: Compare Each Failing Paragraph to the Baseline

For each paragraph that is NOT 0%, compare it to the baseline AND to the 30-pattern library:

- Does it exhibit the same grammar imperfections (Patterns 1-5)? Or is it too grammatically correct?
- Does it have ESL near-misses or colloquial intensifiers (Patterns 6-9)? Or is every word perfectly chosen?
- Does it have asymmetric pairs and conceptual parallelism (Patterns 10-14)? Or are all structures perfectly balanced?
- Does it express emotion directly and simply (Patterns 15-18)? Or does it use literary emotional descriptions?
- Does it include purposeless details and unexplained terms (Patterns 19-21)? Or does every detail serve the narrative?
- Does it contain paradoxes or sincere cliches (Patterns 22-23)? Or is everything logically clear?
- Does it use ellipsis endings, colons for emphasis, or demonstrative "that" (Patterns 24-27)? Or standard punctuation throughout?
- Does it have sudden register shifts and consistent "our" (Patterns 28-30)? Or consistent register throughout?

### Step 4: Identify Specific Problem Sentences

Within each failing paragraph, identify the SPECIFIC SENTENCES that differ from the baseline voice. These are the sentences the HUMAN needs to rewrite.

For each problem sentence, explain:
1. WHAT about it differs from the baseline (too polished, too parallel, too smooth, wrong register, etc.)
2. WHY this triggers detectors (which AI tell it matches)
3. WHICH PATTERN from the 30-pattern library the human should apply instead
4. WHAT the human should change (direction, not a rewrite)

Example output:
"Sentence: 'The meaning lived in the music the way a river lives in its bed. The water shapes the land. The land shapes the water.'
Problem: The river metaphor is too polished and the water/land parallelism is too balanced. The baseline paragraph doesn't use perfect parallelism. The baseline has awkward constructions like 'The feelings I feel when I sing our songs and what my grandparents feel when they do, are not the same.'
Why: Perfect parallelism (water shapes land / land shapes water) is an AI tell. Polished extended metaphors are an AI tell. Metaphor density is too high (Pattern 4: LOW metaphor density is human).
Fix: Apply Pattern 11 (conceptual parallelism, not structural) and Pattern 22 (contradictory statement without explanation). Break the parallelism. Keep one half but not the other. Or use a less polished comparison. The baseline ends with 'I am the goose' which is blunt and direct, not metaphorical. Try Pattern 15 (simple declaration after complex description): state what the music felt like in 3-4 plain words, no metaphor."

### Step 5: Output a Diagnostic Report (NOT a Rewrite)

Output for the human:
1. The 0% baseline paragraph and WHY it passes (the "fingerprint")
2. A paragraph-by-paragraph diagnosis of what differs from the baseline
3. Specific sentences flagged with explanation of WHY they differ
4. Direction for human edits (WHAT to change, not a rewrite)
5. A note reminding the human to test each paragraph individually after editing

### Step 6: Human Edits and Re-Verify

The HUMAN makes the edits based on the diagnostic report. Then:
1. Test each paragraph individually on both detectors
2. Test the full essay on both detectors
3. If any paragraphs still fail, diagnose those specific paragraphs again
4. Repeat until all paragraphs pass

**The AI never rewrites. The AI only diagnoses.**

### Sapling Free Tier Note

Sapling's free checker caps at 2,000 characters (~300-400 words). Test paragraphs individually to stay under this limit.
