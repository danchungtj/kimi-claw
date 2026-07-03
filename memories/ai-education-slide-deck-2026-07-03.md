# AI & Teachers Slide Deck — Session Memory

**Date:** 2026-07-03  
**Session focus:** Build a full-screen HTML slide deck from the existing AI-and-teachers research, establish reusable slide-deck conventions, and reorganize skills/folders.  
**Commit pushed:** `ed30d18` on `origin/main`.

---

## What We Researched / Built On

- Existing research synthesis: [`research/ai-education-teacher-jobs.html`](file:///e:/AI%20CODING/%3D%20DAN%20PROJECTS/kimi-claw/research/ai-education-teacher-jobs.html)
- Goal was to turn that research into a presenter-ready slide deck with Anthropic-style minimalist editorial illustrations.

---

## What Was Created

### 1. Slide deck: `/slides/ai-education/`

Moved from `research/slides/ai-education-teacher-jobs-slides.html` into its own descriptively named folder:

- [`slides/index.html`](file:///e:/AI%20CODING/%3D%20DAN%20PROJECTS/kimi-claw/slides/index.html) — slides library / index
- [`slides/ai-education/index.html`](file:///e:/AI%20CODING/%3D%20DAN%20PROJECTS/kimi-claw/slides/ai-education/index.html)
- [`slides/ai-education/prompts.json`](file:///e:/AI%20CODING/%3D%20DAN%20PROJECTS/kimi-claw/slides/ai-education/prompts.json)
- [`slides/ai-education/IMAGE_STYLE_GUIDE.md`](file:///e:/AI%20CODING/%3D%20DAN%20PROJECTS/kimi-claw/slides/ai-education/IMAGE_STYLE_GUIDE.md)
- [`slides/ai-education/images/`](file:///e:/AI%20CODING/%3D%20DAN%20PROJECTS/kimi-claw/slides/ai-education/images/) — 20 JPG backgrounds + 2 PNG logos
- [`slides/ai-education/libs/fonts/`](file:///e:/AI%20CODING/%3D%20DAN%20PROJECTS/kimi-claw/slides/ai-education/libs/fonts/) — local Inter variable font for offline portability

### 2. Generated image assets

All backgrounds generated via `scripts/replicate_generate.py` and compressed with `scripts/compress.py` to <100 KB JPGs. PNG originals were deleted after compression as requested.

Notable pivot: slide 7 originally depicted a parent and child. User flagged this as awkward for a teacher-student context; regenerated with a "mentor passing down wisdom" theme.

### 3. Slide-deck conventions implemented

- True full-screen: slides are `100vw × 100vh`, no letterboxing or centered scaling.
- Keyboard nav: `←`, `→`, `Space`, `Home`, `End`.
- Bottom scrubber: invisible fixed bar at the bottom; click-and-drag left/right to scrub through the deck quickly.
- Touch swipe on mobile: swipe left to advance, swipe right to go back.
- Local Inter variable font hosted inside the deck folder at `libs/fonts/`, so the deck is fully portable / offline-ready.
- TEHS IB logo (`tehsiblogo.png`) on the title slide only.
- School logo watermark (`TEHS LOGO TRANSPARENT.png`) on every slide except the title, small (≈140px wide), at 15 % opacity in the lower-right corner, clear of content.
- Dark gradient overlays on image-heavy slides so text pops while backgrounds remain visible.

### 4. Reusable skill + workflow

- [`skills/html-slide-deck/SKILL.md`](file:///e:/AI%20CODING/%3D%20DAN%20PROJECTS/kimi-claw/skills/html-slide-deck/SKILL.md)
- [`.agent/workflows/html-slide-deck.md`](file:///e:/AI%20CODING/%3D%20DAN%20PROJECTS/kimi-claw/.agent/workflows/html-slide-deck.md)

Documents the folder convention, prompt formula, image style guide, full-screen layout, scrubber, local font rule, portable/offline-ready structure, branding, and PDF export path.

### 5. Folder / skill reorganization

- Moved slide decks out of `/research/` into root `/slides/`.
- Moved skills out of `.trae/skills/` into root `/skills/`:
  - `browser-examiner`
  - `youtube-subtitles`
  - new `html-slide-deck`
- Updated [`AGENTS.md`](file:///e:/AI%20CODING/%3D%20DAN%20PROJECTS/kimi-claw/AGENTS.md) with the new Slide Decks section and corrected skill paths.

### 6. Local font added

Downloaded the original Inter variable font into [`libs/fonts/Inter-VariableFont_opsz,wght.ttf`](file:///e:/AI%20CODING/%3D%20DAN%20PROJECTS/kimi-claw/libs/fonts/Inter-VariableFont_opsz,wght.ttf) after the static-weight fallback was rejected as "generic."

---

## What We Learned

- **Content-appropriateness matters for prompts.** A generic "adult helping child" prompt can read as parent-child and feel off in a professional/teaching context. Theme prompts explicitly (e.g., "mentor passing down wisdom").
- **GFW/VPN instability with Replicate** causes `SSLError: UNEXPECTED_EOF_WHILE_READING`. One-at-a-time generation with 10–30 s delays is more reliable than batch generation.
- **Font substitution is noticeable.** The user immediately spotted the static Inter fallback as worse. Keep the original variable font and host it locally.
- **Testing preference:** User uses Live Server extension; do not open Chrome DevTools unless explicitly asked.
- **Full-screen behavior:** Native viewport sizing works better than transform-based centering/scaling for true fullscreen feel.
- **Bottom scrubber is an effective fast-navigation pattern** for long decks — simple pointer math mapped to slide index.
- **Mobile requires swipe support:** Phone browsers don't have arrow keys, so horizontal touch swipe (left = next, right = previous) is essential for presenter use on phones.
- **Portable decks need local fonts:** Copy fonts into `libs/fonts/` inside the deck folder and reference them with relative paths so the folder can be moved to a USB drive or classroom PC without internet.

---

## Next Steps / Deferred Tasks

1. **PDF export** — User said "Don't export to pdf yet." Use `scripts/html_to_pdf.py` when requested.
2. **Add deck link** to [`research/index.html`](file:///e:/AI%20CODING/%3D%20DAN%20PROJECTS/kimi-claw/research/index.html) if desired.
3. **Starter template deck** — Could create `/slides/template/` with the boilerplate from the skill/workflow.
4. **Future decks:** Add a card to `/slides/index.html` for each new deck, following the pattern just established.
5. **Apply new slide-deck conventions** to any future decks using the `html-slide-deck` skill and workflow.
