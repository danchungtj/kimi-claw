# Phonics Handbook — Plan

A single-file HTML research page for teaching a 5-year-old English phonics, organized by prefixes and suffixes, grouped by sound.

---

## Structure — 8 Progressive Levels

The spine is **suffixes first** (most important for a 5-year-old), then prefixes, then rule breakers.

---

### Level 1: The Plural Suffix `-s` / `-es`

| Sound Group | Rule | Example Words |
|---|---|---|
| **/s/** (hiss sound) | After voiceless consonants: p, t, k, f | cats, cups, books, cliffs |
| **/z/** (buzz sound) | After vowels and voiced consonants: b, d, g, l, m, n, r | dogs, beds, frogs, trees, cars, pens |
| **/iz/** (extra syllable) | After s, z, sh, ch, x sounds | buses, dishes, boxes, wishes |

**Spelling words (10):** cats, dogs, cups, frogs, books, trees, buses, boxes, pens, dishes

---

### Level 2: The Action Suffix `-ing`

| Sound Group | Rule | Example Words |
|---|---|---|
| **/ing/** (warm ng) | Add to base verb — no vowel change | jumping, singing, playing |
| **/ing/** (warm ng) | Drop silent e before adding -ing | making, riding, baking |
| **/ing/** (warm ng) | Double the last consonant (short vowel + 1 consonant) | running, sitting, hopping |

**Spelling words (10):** jumping, playing, making, riding, running, sitting, baking, swimming, eating, sleeping

---

### Level 3: The Past Tense Suffix `-ed`

| Sound Group | Rule | Example Words |
|---|---|---|
| **/t/** (light tap) | After voiceless: p, k, s, sh, ch, f | jumped, liked, wished, laughed |
| **/d/** (gentle buzz) | After vowels and voiced consonants | played, called, cleaned, rained |
| **/id/** (extra syllable) | After t and d sounds | wanted, needed, started, ended |

**Spelling words (10):** jumped, played, wanted, called, liked, cleaned, started, needed, rained, wished

---

### Level 4: The "Performer" `-er` & "Most" `-est`

| Sound Group | Rule | Example Words |
|---|---|---|
| **-er = /ər/** | A person or thing that does something | teacher, helper, runner, player |
| **-er = /ər/** | Comparing two: bigger, faster | bigger, faster, softer, longer |
| **-est = /əst/** | Comparing three or more: the most | biggest, fastest, softest, longest |

**Spelling words (10):** teacher, bigger, biggest, faster, helper, runner, player, longer, softer, fastest

---

### Level 5: The "Full Of" `-y` & "How We Do It" `-ly`

| Sound Group | Rule | Example Words |
|---|---|---|
| **-y = /ē/** | Full of, like, has the quality of | sunny, rainy, happy, messy, snowy |
| **-ly = /lē/** | How something is done | slowly, loudly, sadly, kindly, bravely |

**Spelling words (10):** sunny, rainy, happy, slowly, loudly, snowy, kindly, messy, sadly, bravely

---

### Level 6: The Prefixes `un-` (not) & `re-` (again)

| Sound Group | Rule | Example Words |
|---|---|---|
| **un- = /un/** | Means "not" or "do the opposite" | unlock, unpack, unhappy, unsafe |
| **re- = /rē/** | Means "again" | rewrite, reread, redo, replay, retell |

**Spelling words (10):** unlock, unhappy, rewrite, redo, unpack, rerun, retell, replay, unsafe, reread

---

### Level 7: More Suffixes — `-ful`, `-less`, `-ness`

| Sound Group | Rule | Example Words |
|---|---|---|
| **-ful = /fəl/** | Full of | helpful, careful, playful, thankful |
| **-less = /ləs/** | Without | helpless, careless, endless, fearless |
| **-ness = /nəs/** | State of being | kindness, darkness, sadness, gladness |

**Spelling words (10):** helpful, helpless, careful, careless, kindness, playful, sadness, endless, thankful, darkness

---

### Level 8: Rule Breakers — When Prefixes & Suffixes Go Rogue

| Category | What breaks | Examples |
|---|---|---|
| **Sneaky base changes** | Adding -ed/-ing changes the base word | run → running (double n), swim → swimming (double m), write → writing (drop e) |
| **The /shən/ family** | Multiple spellings, same sound | -tion (action), -sion (vision), -cian (magician) |
| **Silent-e survivors** | Words where the e stays even with a suffix | careful (not carful), hopeful, truly (drop e!) |
| **The y-swap trap** | y changes to i before -ed, -er, -est, -ness | happy → happier/happiest/happiness, sunny → sunnier, carry → carried |
| **The double-letter puzzle** | Why running doubles but jumping doesn't | Short vowel + 1 consonant = double. Long vowel or 2 consonants = no double |

---

## Page Structure per Level

Each level in the HTML gets:

1. **Sound-group table** — Sound | Rule | Example Words
2. **10-word spelling list** — core practice words
3. **"Try it together"** — 3 contrast pairs (e.g., jumped /t/ vs wanted /id/)
4. **Parent note** — one plain-language sentence explaining the rule

---

## Design

- Dark theme (matching the rest of the kimi-claw research library)
- Each level: a collapsible section
- Sound-group tables with alternating row colors
- Parent notes in a subtly different background
- Emoji icons per level for quick visual scanning
- Words broken into syllables with dots (e.g., hap·py)

---

## File

- `research/phonics-handbook.html` — single, self-contained HTML file

---

## Status

✅ Plan approved — ready to build.
