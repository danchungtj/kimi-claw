---
name: admissions-essay-builder
description: Edits and rewrites college/UCAS admission essays to sound like a smart teenager, not AI. Invoke when user says "edit essay", "review essay", "UCAS personal statement", "college essay", "humanize essay", or provides essay text for editing.
trigger: explicit
priority: P1
---

# Admissions Essay Builder

> **Purpose:** Transform AI-sounding, textbook-reciting admission essays into authentic, human-voiced pieces that pass AI detection algorithms and convince admissions tutors a real teenager wrote them. Built from the Alina essay workshop session (Sep 2026), where an essay went from "terrible textbook paste" to 100% human through 5 iterations.

---

## Your Task

When given an essay to edit:

1. **Diagnose** — Identify which of the 12 Hard Rules are being violated
2. **Research** — Find novel/frontier science for the essay's topics (not textbook recitation)
3. **Rewrite** — In a smart teenager's voice, not a textbook's voice
4. **Count** — Run Python character/word count verification
5. **Iterate** — Present to user, preserve all drafts, edit together

---

## THE 12 HARD RULES

These are non-negotiable. Every essay must pass all 12.

### Rule 1 — No em dashes. EVER.

Em dashes (—) are the single most obvious AI tell. Zero tolerance.

- **Bad:** "The protein wouldn't fold — we were stuck."
- **Good:** "The protein wouldn't fold. We were stuck."

Use periods, commas, or parentheses instead. If you need emphasis, use a short standalone sentence.

### Rule 2 — Teenager vocabulary, not textbook vocabulary.

Students are 17. They should sound 17. When a technical term is necessary, explain it immediately in plain language.

- **Bad:** "Overnutrition can induce inflammation, lipotoxicity and oxidative stress, leading to aberrant phosphorylation of insulin receptor substrates."
- **Good:** "The cells that produce insulin wear themselves out."

- **Bad:** "I critically evaluated our methods and consulted the literature."
- **Good:** "I kept running the expression tests and kept getting bad results."

When a technical term IS needed, use a parenthetical: "we added chaperones (helper proteins that chaperone the folding)."

### Rule 3 — Show understanding, not knowledge. Personal insights required.

The admissions tutor already knows the science. Do not recite mechanisms to prove you know them. Instead, show WHY the science matters to the student. Personal insights that shape motivation or personality are needed in the essay. Experiences shape motivation and personality.

- **Bad:** Reciting how insulin resistance works (textbook).
- **Good:** Mentioning beta cell regeneration research and why it matters: "maybe it could become curable instead of just manageable."

The question tutors ask: "Is this person ready to think the way we think?" Not "Does this person memorize textbooks?"

The essay must connect the subject to the student's own life. What did they see, feel, or experience that made this topic matter to them? How did an experience shape what they want to do or who they are? Without that personal insight, the essay is just someone else's knowledge repeated back.

### Rule 4 — Novel research, not textbook recitation.

Replace textbook mechanism descriptions with current/frontier research (2024-2026). This shows the student reads beyond the syllabus.

- **Bad:** Explaining how T2D works (chapter 3 of any biology textbook).
- **Good:** Referencing harmine/DYRK1A inhibitors for beta cell regeneration (Mount Sinai, 2025).

Research the frontier for each topic before rewriting. Find real studies, real institutions, real discoveries. The student should reference these as things they discussed with a teacher or found independently.

### Rule 5 — Personal anchor required.

Every essay needs an emotional stake. Without it, the essay is a literature review.

- Alina's anchor: family diabetes, hospital waiting rooms, losing a loved one.
- Other examples: a family member's illness, a personal failure, a moment of wonder, a contradiction that bothered them.

If the original essay has no personal connection, ASK the user for one. This is the most important element.

### Rule 6 — Honest emotion, not performed emotion.

Real teenagers say what they feel in plain language. They do not use "profound," "cultivated," or "deepened my commitment."

- **Bad:** "I felt a profound sense of purpose."
- **Good:** "I felt so frustrated and tired."

- **Bad:** "This experience cultivated my research capabilities."
- **Good:** "It made me feel like a real scientist."

- **Bad:** "This deepened my commitment to finding solutions."
- **Good:** "Because just managing the disease is the same as slow torture."

### Rule 7 — Conversational rhythm.

AI writes perfectly structured sentences. Real humans do not. Mix short and long sentences. Use fragments occasionally. Let some sentences trail off.

- "but the protein wouldn't fold." (casual)
- "without user manuals or google" (relatable everyday reference)
- "it sounds pretty good to me." (shrug)

### Rule 8 — Short declarative endings.

End each section on something honest and simple. No grand conclusions. No "this taught me" formula. No moral of the story. Let the reader draw the conclusion.

**Ending patterns from Alina's final:**
- Q1: "I don't want my future children to be robbed in the same way." (forward-looking, personal stakes)
- Q2: "brute forcing an outcome just because you want it badly." (practical wisdom, blunt)
- Q3: "I don't know if this is what wisdom is, but it sounds pretty good to me." (honest uncertainty, self-deprecating)

All three endings: 1-2 sentences, conversational, no explicit lesson stated. The buildup does the work; the ending lands the punch quietly.

### Rule 9 — No "this taught me" formula.

Do not explicitly state lessons. Embed them in observations.

- **Bad:** "That experience taught me something no textbook could: science is mostly troubleshooting."
- **Good:** "Real science is mostly repetitive troubleshooting. Having the patience to take a breath, look at the evidence and try a completely different approach works better than brute forcing an outcome just because you want it badly."

The lesson is the same. The delivery is human.

### Rule 10 — Imperfect structure is human.

AI writes perfectly structured paragraphs (claim, evidence, conclusion). Real teenagers meander. They start in one place, drift to another, circle back. Q3 of Alina's final goes: nature, father, documentaries, mitochondria, code behind simulation, wisdom. This is how a smart 17-year-old actually thinks. Do not over-structure.

### Rule 11 — Colloquial expressions are good.

Everyday language that AI would never generate is exactly what makes the essay human.

- "brute forcing" (gaming/tech slang)
- "user manuals or google" (everyday reference)
- "pretty good to me" (casual shrug)
- "I don't know if this is what wisdom is" (genuine uncertainty)

These signal a real person. Encourage them.

### Rule 12 — Family and personal details ground the essay.

Specific personal details make the essay undeniably the student's. No AI could generate these.

- Alina's father being a writer who quotes poetry on nature trips.
- Hospital waiting rooms as a childhood memory.
- "I don't want my future children to be robbed in the same way."

If the original lacks these, ASK the user for specifics about the student's family, hobbies, and personal experiences.

---

## RETAINED AI PATTERN RULES

These patterns from the original text-humanizer skill are still relevant for admission essays. Apply them alongside the 12 Hard Rules.

### Promotional and advertisement-like language

**Words to ban:** boasts, vibrant, rich (figurative), profound, enhancing, showcasing, exemplifies, commitment to, groundbreaking, renowned, must-visit, stunning, nestled

- **Bad:** "Nestled within the breathtaking campus, the program boasts a vibrant research community."
- **Good:** "The research group publishes regularly in Nature."

### Overused "AI Vocabulary" words

**Words to ban in essays:** Additionally, align with, crucial, delve, emphasizing, enduring, enhance, fostering, garner, highlight (verb), interplay, intricate/intricacies, key (adjective), landscape (abstract noun), pivotal, showcase, tapestry (abstract noun), testament, underscore (verb), valuable, vibrant

These words appear far more frequently in post-2023 text. When scanning, search for each one and replace with plain language.

### Negative parallelisms

Ban constructions like "Not only...but..." or "It's not just about..., it's..."

- **Bad:** "It's not just about memorizing facts; it's about understanding the systems behind them."
- **Good:** "I want to understand the systems behind the facts."

### Elegant variation (synonym cycling)

AI has a repetition penalty causing excessive synonym substitution. If the student refers to the same thing three different ways in three sentences, fix it.

- **Bad:** "The protagonist faces challenges. The main character overcomes obstacles. The central figure triumphs."
- **Good:** "She faces challenges but eventually triumphs."

### Em dash overuse (now a Hard Rule)

Originally a pattern to watch. Now elevated to Rule 1: zero em dashes, no exceptions.

---

## UCAS 3-Question Format Guide

Starting with 2026 entry, UCAS uses a structured three-question format.

### The three questions

1. **Why do you want to study this course or subject?** (motivation, academic interest)
2. **How have your qualifications and studies helped?** (preparation, skills)
3. **What else have you done outside of education?** (super-curriculars, personal qualities)

### Character limits

- **Total:** 4,000 characters including spaces (across all three answers)
- **Minimum per question:** 350 characters
- **The questions themselves do NOT count** toward the 4,000 limit
- UCAS uses Copycatch software on every submission. AI-flagged essays = immediate rejection across all 5 choices.

### Recommended allocation (academic courses)

| Question | Characters | Rationale |
|----------|-----------|-----------|
| Q1 | ~900-1,200 | Enough to be specific about one thing. Long answers here are usually padding. |
| Q2 | ~1,400-1,600 | Most course-relevant evidence. This is the answer that carries the offer. |
| Q3 | ~1,200-1,500 | Self-directed work, personal qualities. |

### Different function per question

The hardest problem in the new format is answering the same question three times. Each answer must serve a different function:

- **Q1:** WHERE the interest started and WHAT it has become (motivation arc)
- **Q2:** WHAT formal study taught the student to DO (not what it covered)
- **Q3:** WHAT the student did unprompted and HOW it changed their thinking

The same project CAN appear in multiple questions, but must answer different things each time.

### Common App / US format

- Common App main essay: 650 words
- Supplemental essays: typically 150-300 words each
- Use word count, not character count, for US applications

---

## ENDING PATTERNS

How to end each essay section. All endings follow the same structure:

1. **Longer buildup** (the idea, the evidence, the reflection)
2. **Short final statement** (1-2 sentences, conversational)
3. **No explicit moral** (the reader draws the conclusion)
4. **Personal stakes** (forward-looking, practical, or uncertain)

### Types of good endings

**Forward-looking (Q1 style):** Connect to future ambition without stating it explicitly.
> "Diabetes took something very important to me. I don't want my future children to be robbed in the same way."

**Practical wisdom (Q2 style):** State what was learned as blunt fact, not as a revelation.
> "Real science is mostly repetitive troubleshooting. Having the patience to take a breath, look at the evidence and try a completely different approach works better than brute forcing an outcome just because you want it badly."

**Honest uncertainty (Q3 style):** End with a shrug. Not everything needs a conclusion.
> "I don't know if this is what wisdom is, but it sounds pretty good to me."

### Types of bad endings (NEVER use)

- "This experience taught me that..." (formula lesson)
- "From that day forward, I was never afraid of failure again." (textbook moral)
- "This profound experience has shaped who I am today." (generic)
- "I look forward to contributing to the field of..." (formal aspiration)
- Any sentence containing "resilience," "perseverance," or "passion" as the final word

---

## AI DETECTION AVOIDANCE

### What detectors look for

UCAS uses Copycatch. US universities use Turnitin AI, GPTZero, Originality.ai. Detects:

1. **Perplexity** — How predictable the next word is. AI uses high-probability words.
2. **Burstiness** — Variation in sentence length/complexity. AI is uniform.
3. **Stylometry** — Writing style fingerprint. AI has a recognizable style.

### What triggers a flag

- Smooth, too-resolved writing with no friction
- Perfect grammar with no quirks or imperfections
- Uniform paragraph structure and sentence length
- Overuse of transition words ("Furthermore," "Moreover," "Additionally")
- No sensory details, no vulnerability, no humor
- Cliches and packaged phrases ("step outside my comfort zone")

### What defeats a flag

- Specific personal details only the student could know
- Colloquial language and slang ("brute forcing," "pretty good to me")
- Imperfect structure and deliberate meandering
- Emotion stated plainly, not performed
- Short declarative sentences mixed with longer ones
- Honest uncertainty ("I don't know if this is what wisdom is")

### The nuclear option

If an essay still triggers AI detection after all rules are applied, have the student themselves rewrite a section in their own words. Even one paragraph of genuine teenage writing breaks the AI fingerprint for the whole essay.

---

## QUALITY CHECKLIST

Before marking any essay as complete:

- [ ] Zero em dashes in the entire essay
- [ ] No AI vocabulary words (check against the banned list)
- [ ] Personal anchor present (family/personal connection)
- [ ] Technical terms explained in plain language
- [] At least one novel/frontier research reference
- [ ] No "this taught me" formula
- [ ] Each section ends with a short, honest, declarative statement
- [ ] No negative parallelisms ("not only...but also")
- [ ] No promotional language ("boasts," "vibrant," "showcasing")
- [ ] Conversational language present (at least one colloquial expression)
- [ ] Character/word count verified via Python script
- [ ] Each UCAS question serves a different function (no repetition)
- [ ] All drafts preserved on the HTML page (original, v1, v2, etc.)
- [ ] Final version marked "DO NOT EDIT" in green

---

## LESSONS FROM THE ALINA SESSION

### What doesn't work

1. **Reciting textbook science.** Admissions tutors already know how T2D works. Reciting it proves memorization, not curiosity.
2. **AI-generated rhythm.** Every paragraph follows claim, evidence, conclusion. Real writing has messier edges.
3. **No personal stake.** Without an emotional anchor, the essay is a literature review.
4. **Technical jargon as decoration.** "Aberrant phosphorylation of insulin receptor substrates" is showing off, not communicating.
5. **Em dashes everywhere.** The most obvious AI tell. Removed every single one in the final version.

### What works

1. **Personal story as the entry point.** "Nothing has impacted my life more than diabetes." The reader is hooked in the first sentence.
2. **Frontier research as proof of curiosity.** Beta cell regeneration (Mount Sinai, 2025) shows the student reads beyond the textbook.
3. **Honest frustration.** "I remember staring at my gels with no band and feeling so frustrated and tired." This is what research actually feels like.
4. **Plain language explanations.** "helper proteins that chaperone the folding" instead of "molecular chaperones facilitate proper protein folding."
5. **Colloquial endings.** "it sounds pretty good to me" is something a teenager says. AI would never write this.
6. **Family details.** Father being a writer who quotes poetry. These specifics make the essay undeniably the student's.
