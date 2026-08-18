# Flag Key Enhancement + Dark Mode Plan

## Goal
Add a dark-mode toggle to the countries quiz and enrich the Flag Key with hover text explaining each flag's colors and symbolism in memorable, story-like language.

## Tasks

1. **Dark mode toggle**
   - Add sun/moon button in top-right of `index.html`
   - Toggle `body.dark` class; save preference to `localStorage`
   - Style map tiles to dark grey (CartoDB Dark Matter or CSS filter) and adjust UI colors
   - Verify: click toggle, map and UI switch; reload keeps preference

2. **Research flag symbolism**
   - Find a reliable, comprehensive source for flag meanings (e.g., CIA World Factbook, flagpedia.net summaries, Britannica)
   - Build `flag_meanings.json` mapping each ISO code to a concise 1-2 sentence mnemonic
   - Verify: every quiz country (245) has an entry

3. **Update Flag Key hover text**
   - Load `flag_meanings.json` in `verify_flags.html`
   - Add tooltip/title on each flag card showing the meaning
   - Verify: hover over flags shows the story/symbolism text

## Open questions / scope decisions

- **All 245 flags at once?** This is a lot of research and content. We could start with one region as a pilot, then expand.
- **Source preference?** CIA World Factbook entries are factual but dry. Wikipedia/flagpedia summaries are more narrative. Britannica is reliable but may be verbose.
- **Content style?** You said no dates/designer names, focus on colors + emblem symbolism + memory hook. Should I write these as 1-sentence plain facts or 2-3 sentence mini-stories?

## Done when
- Dark mode works across quiz and Flag Key pages
- `flag_meanings.json` exists and covers every quiz country
- Flag Key cards show meaningful hover text
