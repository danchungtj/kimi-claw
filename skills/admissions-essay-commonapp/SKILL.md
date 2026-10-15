---
name: admissions-essay-commonapp
description: Generates US Common App personal statements with the Story Loop formula (mystery opening, withheld lessons, the Turn, closing the loop). Invoke for US college essays on identity, growth, or self-discovery.
trigger: explicit
priority: P1
---

# Admissions Essay — US Common App Personal Statement

> **Purpose:** Take a topic, an outline, or a student's raw stories and fit them into the house Story Loop formula (the "Tianjin Experimental Essay Formula"), then generate either a full 650-word essay or ideas for each section. This is the *personality* essay: learning, discovery of self, who the student is. It is NOT about career, major, or why-college.

---

## Skill Routing

| If the request is... | Use |
|---|---|
| Non-US career-focused essay (UK, HK SOP) | `admissions-essay-sop` |
| Editing/rewriting an existing essay to sound human | `admissions-essay-builder` |
| Lowering an AI detection score (GPTZero, Turnitin) | `text-humanizer` |
| Generating a US personal statement from a topic or outline | **this skill** |

**The key distinction:** the Common App essay answers "Who is this person?" The SOP answers "Why this subject and career?" A US essay that lists research achievements and career plans is using the wrong instrument.

**Full formula + 5 complete example essays:** `research/admissions/essays/commonapp-template.md` (private, gitignored). Read it before generating: two examples are our benchmarks (GOOD, RULE BREAKER), one is an advanced variant, and two are counter-examples for diagnosis only.

---

## THE PROMPTS

Current Common App (2026-27 cycle, unchanged from 2025-26). Pick one, 250-650 words:

1. A background, identity, interest, or talent so meaningful the application would be incomplete without it. Share your story.
2. Lessons from obstacles. Recount a challenge, setback, or failure. How did it affect you, and what did you learn?
3. A time when you questioned or challenged a belief or idea. What prompted your thinking? What was the outcome?
4. Something someone did for you that made you happy or thankful in a surprising way. How has this gratitude affected you?
5. An accomplishment, event, or realization that sparked personal growth and a new understanding of yourself or others.
6. A topic, idea, or concept so engaging it makes you lose all track of time. Why does it captivate you?
7. Topic of your choice.

**Selection rates (Common App 2025-26 data):** Prompt 7: 28%, Prompt 2: 23%, Prompt 5: 20%, Prompt 1: 18%. The bottom of the pile: Prompt 3 (3%), Prompt 4 (3%), Prompt 6 (5%). More than half of all essays land in the two most crowded prompts.

**House method: the formula is prompt-independent.** Build the story loop first, then choose the prompt that fits it. Never pick a prompt and then hunt for a story. (The five house examples all answer Prompt 1 retroactively.)

Other US formats: UC PIQs are 350 words, choose 4 of 8 (a different, shorter instrument); supplemental essays are 150-300 words each.

---

## THE STORY LOOP FORMULA

Six modules. Two storylines that interlock.

```
  OPENING (Story 1A, mystery introduced)
      |
  STORY 2 (negative) ── STORY 3 (negative)     ← lessons WITHHELD
      |
  THE TURN (Story 1B: the same situation, done right)
      |
  THE GREATER WISDOM (the lesson, finally stated)
      |
  CONCLUSION (close the loop: answer the opening)
```

**The two storylines:**

- **Story 1 is the frame.** It opens and closes the essay. It is split in half: 1A (opening, only part of it told, ending in a mystery) and 1B (the Turn, where it resumes and succeeds).
- **Stories 2 and 3 are the middle.** Negative material: a mistake, a failure, something bad that happened to the student or someone close. This is where vulnerability lives and where the wisdom is quietly earned — but NEVER stated yet.

### Module 1 — OPENING, STORY 1A

Tell the start of story 1, then create the mystery by withholding the rest. End with a question or an unresolved mystery. **The mystery's theme must relate to Stories 2 and 3** — that is what makes the essay one piece instead of an anthology.

Opening modes from the house examples:
- **Absurd concrete question:** "Why do fish smell so good the moment you pull them out of the water, but smell so bad by the time you bring them home?"
- **In-scene sensory moment:** the elbow in the back, five people crammed in a two-man tent, rain as a hum
- **Bold self-claim mystery:** "My name is Sunny Wang and at the age of 17, I think I have figured out who I am." (the essay then has to earn it)
- **Dreamlike scene with a motif:** the boy teaching the girl to find Orion and Scorpio

### Module 2 — STORY 2 (negative)

A mistake, failure, or bad event — the student's own fault or someone else's. **Do not tell the reader what was learned. That comes later.** The withholding is the engine of the essay: it creates the debt the Turn will repay.

### Module 3 — STORY 3 (negative) — or continue Story 2 deeper

A second negative story, or the same story going further down. Same rule: lessons withheld. Depth beats quantity — two related failures teach one wisdom better than two unrelated ones.

### Module 4 — THE TURN (Story 1B) — the most important paragraph

Story 1 comes back and this time it works out, **because the student did something differently — something they did NOT do in Stories 2 or 3.** The Greater Wisdom is applied here, shown as behavior before it is ever named.

The Turn must be a **scene**, not a summary. Time passes, something happens, the camera sees it.

### Module 5 — THE GREATER WISDOM

Examine the Turn: what worked and why. Say wise things — but plainly, in the student's own language, as blunt personal observation. Show how life has changed since the Turn.

(Reconciliation with essay-builder Rule 9, "no 'this taught me'": the wisdom is TOLD here — that is the formula — but never announced with the formula phrase. "You risk so much by putting your heart out there again, but if you don't, you lose even more." Stated as fact, not as revelation.)

### Module 6 — CONCLUSION — close the loop

Answer the question asked in the opening. Resolve the mystery. This is where the essay clicks shut.

Closed loops from the house examples:
- Fisherman question → "I'm the fifth man in that two man tent... and damn proud of it."
- "My name is Kenneth Li and I'm an internet-aholic" → "My name is Kenneth Li and I'm no longer an internet-aholic."
- Orion and Scorpio → "look up and see, Scorpio is rising."
- "I think I have figured out who I am" → "I'm Sunny Wang and I'm someone that will appreciate the small gifts in life..."

The conclusion is short (50-80 words). The loop does the work.

---

## THE MODES — TWO BENCHMARKS, ONE VARIANT, TWO COUNTER-EXAMPLES

Read all five in `commonapp-template.md`. We generate ONLY at benchmark tier or above. The two lower essays in the file are counter-examples — teaching contrast for what failure and mediocrity look like. Never deliver an essay built to a counter-example tier.

### BENCHMARK 1 — GOOD (the fishing tent essay) — the default

Full formula executed: absurd opening question, two negative stories (boat disaster, father cheated), a warm Turn (the tent becomes home), wisdom about family identity, loop closed with pride and humor. **Aim here when:** the student has a family ritual/place that can frame the essay, plus two disaster stories from it. A clean but flat draft is still below benchmark — push the opening question weirder and the Turn more scenic.

### BENCHMARK 2 — RULE BREAKER (Sunny Wang, unique voice) — the ceiling

The voice is the proof of identity. Breaking the stated rules fourth-wall ("Mr. Joyce told us never to write about divorce, boyfriends, love... but I cannot avoid some of these because by doing so I would be lying"), a promised happy ending to license dark material, self-definition bookends, humor inside dark content, parenthetical honesty ("(I deleted the paragraph about my mom because I was running out of space)"). **Aim here when:** the student is genuinely funny and self-aware and would survive a rule-breaking draft. Always flag to the user which conventions the draft breaks.

### ADVANCED VARIANT — MEMORABLE WITH STYLE (the "Stars" essay)

Benchmark quality wearing a literary shell: decorative chapter headings (pop-culture title puns: Hearts in Atlantis, The Fault in Our Stars, Hello Darkness My Old Friend, To Write Love on Her Arms), a governing motif (stars), dark material (divorce, rejection, depression) handled honestly with a real reference point (the TWLOHA nonprofit, "HOPE IS REAL. HELP IS REAL."), and a second-person close ("To you, if you are still listening"). **Only when:** the student's motif is genuine and recurring in their life — decoration without a real motif reads as try-hard. The chapter titles are stylistic chapters, NOT formula module labels.

### COUNTER-EXAMPLE A — FORGETTABLE (the internet addiction essay) — NEVER generate at this tier

Kept in the file to teach the difference between a working loop and a working essay. What works, and is fine to steal: the loop bookends (name/identity opens and closes the essay), a genuinely dark story (the 13-year-old's suicide), the dry-mouth motif. What fails it: the Turn is a LIST, not a scene ("I play with my dog. I have learned how to bake..."), and the wisdom is borrowed from a bumper sticker instead of being the student's own words. **Diagnostic:** if a draft's Turn reads as a summary list, or the Greater Wisdom is a quote someone else said better, the draft has fallen to this tier. Stop, re-scene the Turn, and demand the student's own words for the wisdom.

### COUNTER-EXAMPLE B — AVERAGE (the mother's seizure essay) — NEVER generate at this tier

The trap of the "reliable" essay: one strong incident told linearly (crisis, action, lesson), a cliffhanger instead of a thematic mystery, one storyline instead of two, the wisdom arriving explicitly and on schedule. Safe, competent, forgettable — this is what most of the application pile looks like, which is exactly why we do not build there. **Diagnostic:** if the student has exactly ONE big story and no frame story, do NOT settle for this tier. Go back to intake and hunt harder for a frame (a recurring place, ritual, object, or person the story can hang from). If nothing surfaces, deliver the module brainstorm with an explicit list of what is missing. A brainstorm aimed at the benchmark beats a draft built at AVERAGE.

**Note on dark topics:** depression, addiction, family rupture appear in the benchmark examples and CAN work — when the arc ends in genuine forward motion (real treatment, real help-seeking, a real ending) and the specifics are checkable (a named nonprofit, a bracelet-motto-style detail). An essay that ends still in crisis is a college-counseling conversation, not an essay.

---

## WORD BUDGET (650 words)

| Module | Budget |
|---|---|
| Opening (Story 1A) | 100-120 |
| Story 2 | 120-150 |
| Story 3 / continuation | 100-120 |
| The Turn (Story 1B) | 100-130 |
| The Greater Wisdom | 80-100 |
| Conclusion (close the loop) | 50-80 |

650 is the limit, not the goal. A tight 590 beats a padded 650.

---

## VOICE RULES

The **12 Hard Rules of `admissions-essay-builder`** apply in full to every generated draft. Critical restatements:

- **No em dashes. Ever.** Endings use periods.
- **Teenager vocabulary, honest emotion** ("It was like the end of the world," not "I experienced profound devastation")
- **Short declarative endings; no formula lessons.** The Greater Wisdom is stated as blunt fact in the student's own words, never as "this taught me that..."
- **Imperfect structure is human.** The loop prevents chaos; the middle is allowed to meander.
- **Family and personal details are the fingerprint.** "My uncle was the only one defending him." "(but without the tea and horses)." No AI could invent these. If an outline lacks them, ASK.
- Ban AI vocabulary (delve, foster, pivotal, showcase, resilient...) and negative parallelisms ("not just X, but Y").

---

## INTAKE QUESTIONS

Ask only what is missing.

1. Which schools/format? (Common App main essay vs UC PIQs vs supplemental — different instruments)
2. **Story 1 candidates:** a place, ritual, scene, or recurring situation the student returns to — something that could open AND close the essay (fishing trips, cooking with grandma, the school rooftop, the hospital waiting room)
3. **Story 2/3 candidates:** failures, humiliations, mistakes, family difficulty, rejection (darker is better; the lessons get withheld, so these are the easiest paragraphs to write)
4. **The change:** what moment did the student do something differently than before?
5. **The wisdom, in the student's own words:** one or two sentences, plain language. If they cannot say it yet, this is the real conversation
6. Is there a motif? (stars, dry mouth, tent poles — a recurring image that can seed the mystery and close the loop)
7. Any topics their counselor banned? (Can be broken deliberately at the RULE BREAKER benchmark, but flag it)

## OUTPUT CONVENTIONS

- Iterate module by module in chat, labels like "OPENING (Story 1A)" — the user sees the modular construction; final text has no labels
- Word count verified programmatically, never hand-estimated
- Final drafts go to a private HTML page in `research/admissions/essays/` (gitignored, never linked publicly), following `admissions-essay-builder` page structure
- Step-by-step process: `skills/admissions-essay-commonapp/workflow.md`
