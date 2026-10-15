---
name: admissions-essay-sop
description: Generates career-focused Statement of Purpose essays (UK, HK, any non-US destination) using the 6-module Essay Camp template. Invoke when given a topic, outline, or student profile for an SOP.
trigger: explicit
priority: P1
---

# Admissions Essay — Statement of Purpose (SOP)

> **Purpose:** Take a topic, an outline, or a student profile and fit it into the house SOP template, then generate either a full essay or ideas for each module. This is the career-focused essay for the **UK, HK, and any country that is NOT the USA**. It answers: *why this subject, why this career, where is the field going, what have you actually done, and why should we teach you.*

---

## Skill Routing

| If the request is... | Use |
|---|---|
| US Common App essay (personality, identity, growth) | `admissions-essay-commonapp` |
| Editing/rewriting an existing essay to sound human | `admissions-essay-builder` |
| Lowering an AI detection score (GPTZero, Sapling, Copycatch) | `text-humanizer` |
| Generating an SOP / UK-style personal statement from a topic or outline | **this skill** |

**The key distinction:** the SOP is *outward-facing* (subject + career + future of the field). The Common App essay is *inward-facing* (personality + growth + discovery of self). A student who writes about their dream career for a US personal statement has picked the wrong essay instrument.

---

## The Core Idea

The SOP is a **career case**, built like a courtroom argument in six moves:

1. Something **moved me** (emotion)
2. I know exactly **what I want and what the course is** (clarity)
3. I have thought about **where this field is going** (intellect + vision)
4. Here is **what I have already done about it** (proof)
5. I am also **a normal person** (dimension)
6. Here is my **goal, my hunger, and my polite ask** (ambition + humility)

Each module has one job. Never let a module do another module's job (e.g., future predictions do not belong in Demonstrate Passion; proof does not belong in the Inspiration).

**Full template + 5 complete student examples:** `research/admissions/essays/sop-template.md` (private, gitignored). Read it when generating: the examples are the house voice.

---

## THE 6 MODULES

Module headers are teaching scaffolding. The final essay has **no headers**.

### Module 1 — INSPIRATION (max 150 words)

**Job of the module:** the origin event. What event, person, or thing inspired the student to want this major. This is the paragraph the reader remembers.

- Open with an interesting lead sentence (bold claim, vivid scene, historical analogy)
- End with a question or a very short sentence
- 150 words is a *scene*, not a biography

**Inspiration sources that work (all 5 house examples):**

| Type | House example |
|---|---|
| Historical/national analogy | Gunpowder in the Song dynasty changed war; computing power will change the world (CS) |
| Awe moment | First taste of VR at an amusement park — "I was hooked." (CS/Gaming) |
| Obsession as characterization | "I can't seem to turn my brain off... I redesign costumes in my head during movies" (Fashion) |
| Injury/failure | Back injury; couldn't walk or feed myself for a week (Sports Science) |
| Family history | Grandmother denied education during the Cultural Revolution (Economics) |

### Module 2 — I WANT TO STUDY... AND I KNOW WHAT THIS COURSE IS ABOUT (max 60 words)

**Job of the module:** the thesis. Near-verbatim template — this is the one module where formulaic wording is correct:

> I was inspired by this experience and since then I have developed an interest in **[MAJOR]** and now my dream is to be a **[JOB OR CAREER]**. As such, I would like to study **[MAJOR]** at university and eventually focus on **[SPECIFIC PART OF THE MAJOR]** and **[SPECIFIC PART OF THE JOB/CAREER]**.

- The two specific blanks are what make it personal: "object oriented programming, embedded systems and software for human input devices," not "computers"
- Must show the student knows what the course actually contains: "the fundamental concepts of logic, mathematics, and the structures and formats of computer languages"
- 60 words. Do not decorate it.

### Module 3 — PERSPECTIVE OF FUTURE (max 250 words)

**Job of the module:** predict the future of the major and career, then claim a place in it.

Structure in three beats:
1. **Now:** the current state of the field
2. **Next:** what we will see — be creative, make this future great and amazing. Concrete specifics beat vague optimism: qubit scaling numbers ("500 Qubits can hold more numbers than atoms in the universe"), the death of the 30-year-old keyboard/mouse, hemp and bio-mass fabrics dominating fashion, east-west medicine merging, a world of 4-5 economic power blocs
3. **Me:** how I want to participate and contribute — "I want to be part of this revolution"

House pattern: the strongest futures are slightly *wrong* in hindsight (D-Wave, NAFTA single currency) but confidently argued. A 17-year-old making a bold, well-reasoned prediction is the point. It shows thinking, not knowledge.

### Module 4 — DEMONSTRATE PASSION (max 300 words)

**Job of the module:** proof. What has the student *done* — past tense, concrete, checkable.

Hierarchy of proof, strongest first:
1. **Invented/built something** — smart shoe with an ankle-locking frame (Sports Science), vision of a full-body gaming pod (Gaming), an 18th-century gown with corset and stomacher, self-taught (Fashion)
2. **Self-taught a skill** — Python and Arduino (CS), C++ and building computers (Gaming), hat-making from books (Fashion)
3. **Self-directed research** — Chile 1980s development models (Economics), football side-foot accuracy experiment with results in Excel (Sports Science)
4. **Sustained reading/training** — Economist/FT/WSJ reader, BBC daily watcher (Economics)
5. Club membership — engineering club, saving pocket money for Raspberry Pis (CS) — weakest tier, always pair with a higher tier

Add one personality detail that only this student could write: "Some people think that we are nerds, but I think we are just preparing ourselves for the future and to me, it's just fun."

A mission statement is allowed and strong here: "I intend to stop this" (demonized gaming), "I did not see a single Chinese name among the researchers. I want to change this."

### Module 5 — ROUNDING PARAGRAPH (max 60 words)

**Job of the module:** prove the student is a person, not a study machine. Sports, hobbies, performances — anything outside the major.

- Contrast pairs are gold: the economist who is a defensive midfielder AND writes classical Chinese poetry ("I hate to admit this to my friends")
- Self-deprecating honesty works: "I cook for my parents and although I really enjoy it, I'm not so good at it yet"
- 60 words. Two or three specifics, no lists of twenty.

### Module 6 — GOALS IN LIFE AND BEGGING (max 150 words)

**Job of the module:** ambition, humility, and the ask. Three beats:

1. **Lesson/goal:** state the ultimate goal, related to the major. "I want to write the software for quantum computers." "I want to change how video games are perceived in our society." The house examples often open with a *lesson learned* (why examples call this module "Lessons Learned and Begging")
2. **The admission:** the student does not yet have the education to reach the goal. Needs a top-quality education. Hungry for knowledge. This humility is what makes the ambition likable, not arrogant
3. **The ask:** politely ask for admission. "Please give me the privilege of beginning my journey of discovery at your university."

**Callback technique:** the close should echo the opening image. Gunpowder opens and closes the CS essay. The athlete closes with "I know every second on the clock is precious." A callback turns six modules into one essay.

---

## FITTING A TOPIC OR OUTLINE INTO THE TEMPLATE

The standard working method (this is the primary use of this skill):

1. **List everything** the user gave: major, career, stories, activities, facts
2. **Assign each item to a module** — one item may generate more than one idea
3. **Find the gaps** — the 6 modules need 6 different inputs; most outlines cover 2-3 (usually passion and inspiration), leaving future vision, rounding, and goals thin
4. **Generate 2-3 options per gap** as questions back to the user: "For the future section, your outline supports either A (protein design becomes software) or B (personalized vaccine platforms). Which do you actually believe?"
5. **Draft** module by module or as a full essay, then verify each module against its job description above

**Word budget maps to ~970 words total.** Module proportions: Inspiration 15%, Course Claim 6%, Future 26%, Passion 31%, Rounding 6%, Goals 15%. If a portal caps at 500 or 600 words, rescale the proportions.

---

## FORMAT TARGETS

| Target | Format | How the modules apply |
|---|---|---|
| **Single SOP statement** (HK universities, scholarships, most non-UCAS destinations) | One essay, 500-1000 words depending on portal | All 6 modules, rescaled to the cap |
| **UCAS (UK) 2027 format** | 3 questions, 4,000 characters total, 350 minimum per question | See mapping below |
| **Direct university prompts** (e.g., "Why this programme?" 300 words) | Question-specific short essay | Select the modules the question needs |

**UCAS 2027 question mapping** (UCAS uses Copycatch on every submission; AI-flagged = rejection across all 5 choices):

| UCAS question | Modules that feed it | Budget |
|---|---|---|
| Q1: Why study this course/subject? | Inspiration + Course Claim + Future Vision | ~900-1,200 chars |
| Q2: How have qualifications and studies helped? | Demonstrate Passion (academic half: coursework, IAs, experiments, subjects) | ~1,400-1,600 chars |
| Q3: What else have you done outside education? | Demonstrate Passion (super-curricular half) + Rounding + Goals/closing | ~1,200-1,500 chars |

The 6 modules are the raw material; the UCAS questions are the destination. Distribute, don't duplicate.

---

## VOICE RULES

The house examples (2016-2017) predate AI detection. Today every generated SOP must ALSO obey the **12 Hard Rules of `admissions-essay-builder`** in full. Critical ones restated because they interact with this template:

- **No em dashes. Ever.** The transcription of the house examples keeps a few from the original PDF era. Generated text has zero.
- **Teenager vocabulary.** Simple sentences. Explain any technical term the moment it appears.
- **Show understanding, not knowledge.** The Future module is a *prediction the student argues*, not a lecture on the field's history.
- **Personal anchor required.** If the outline has no personal stake (family story, injury, obsession), ASK for one before generating.
- **No "this taught me" formulas** in the Goals module. State the lesson plainly, as fact.
- **Ban AI vocabulary:** additionally, crucial, delve, foster, pivotal, showcase, vibrant, testament, landscape (abstract), underscore...
- **No negative parallelisms:** "It's not just X, it's Y."
- The house voice is *earnest and slightly imperfect* — that is the target register, not slick rhetoric.

---

## INTAKE QUESTIONS

Ask only what is missing. Do not ask for information already provided.

1. Student name, grade, and target country/universities/programmes?
2. The major — and the SPECIFIC part of the major that interests them?
3. The dream job — and the SPECIFIC part of that job they want to do?
4. What made them interested? (event, person, thing)
5. What have they DONE related to it? Self-taught skills, projects, inventions, clubs, research, reading?
6. Sports, hobbies, performances — anything outside the major?
7. Their ultimate life goal related to this career?
8. Any format constraints? (UCAS 4,000 chars, HK portal word caps, scholarship single statement)

Questions 4, 5, and 7 are the essay. If the user cannot answer them, the deliverable becomes a **module brainstorm** (2-3 options per module) rather than a full draft.

---

## OUTPUT CONVENTIONS

- Iterate module by module in chat. Each draft labeled by module name so the user sees the modular construction (headers exist only in drafts, never in final text)
- Verify word/character counts programmatically (Python `len()` / `split()`), never by hand
- Final versions live on a private HTML workshop page in `research/admissions/essays/` (gitignored, never linked publicly) following the `admissions-essay-builder` page structure
- Detailed step-by-step process: see `skills/admissions-essay-sop/workflow.md`
