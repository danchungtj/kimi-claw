# Karpathy LLM Wiki / Second Brain Setup Plan

## Goal
Build a local, LLM-maintained second brain inside the `kimi-claw` repo, using Andrej Karpathy's LLM Wiki pattern (raw sources → AI-written wiki → schema). Obsidian is already installed; this plan walks through turning a new folder into a working vault that ingests research, books, philosophers, and memories, then compiles them into an interlinked markdown wiki.

## Reference Architecture

- **Karpathy's original idea file:** [llm-wiki.md gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- **Community template:** [BFreeLabs/karpathy-wiki](https://github.com/BFreeLabs/karpathy-wiki)
- **Three layers**
  1. `raw/` — immutable source documents (articles, papers, clips, exported notes)
  2. `wiki/` — LLM-generated markdown (entity pages, concepts, synthesis, index)
  3. `AGENTS.md` — schema/instructions telling the agent how to maintain the wiki (Trae reads this file automatically)
- **Three operations**: Ingest → Query → Lint
- **Special files**: `wiki/index.md` (catalog), `wiki/log.md` (chronological record)

## Tasks

- [ ] **Task 1: Create the second-brain folder structure** → Verify: `dir second-brain/raw`, `second-brain/wiki`, `second-brain/outputs` all exist
  - Create `second-brain/` at repo root
  - Inside it create `raw/`, `wiki/`, `outputs/`, `raw/assets/`
  - Add `second-brain/raw/assets/` and `second-brain/outputs/` to `.gitignore` if you don't want generated artifacts pushed

- [ ] **Task 2: Decide scope and seed topic for the wiki** → Verify: one-paragraph scope is written at the top of `second-brain/AGENTS.md`
  - Suggested scope for this repo: *"A research and learning wiki covering stock analysis, book summaries, philosopher profiles, and project memories, with an emphasis on plain-English explanations and cross-links to existing kimi-claw pages."*
  - Define 5–10 reusable tags (e.g., `#stock-analysis`, `#book-summary`, `#philosopher`, `#macro`, `#china`, `#decision-memory`, `#signal`)

- [ ] **Task 3: Write the schema (`second-brain/AGENTS.md`)** → Verify: agent can read it and summarize the three layers back to you
  - Paste Karpathy's core idea at the top
  - Add folder rules: raw is read-only; wiki is LLM-written; outputs are query artifacts
  - Document ingest workflow: read source → discuss takeaways → update wiki/index.md → update entity/concept pages → append to wiki/log.md
  - Document query workflow: read index → relevant pages → synthesize → file valuable answers into `outputs/` and/or `wiki/`
  - Document lint workflow: contradictions, stale claims, orphans, missing pages, broken links
  - Add page conventions: YAML frontmatter (`title`, `type`, `tags`, `date`, `sources`), internal links in `[[Obsidian]]` format

- [ ] **Task 4: Open `second-brain/` as an Obsidian vault** → Verify: vault opens, `wiki/` and `raw/` are visible in the file explorer
  - In Obsidian: *Open folder as vault* → select `second-brain/`
  - Optional but recommended: Settings → Files and links → New link format: `Relative path to file`
  - Optional: set attachment folder to `raw/assets/`

- [ ] **Task 5: Install Obsidian plugins** → Verify: plugins appear under Community plugins and are enabled
  - **Dataview** — query wiki pages by frontmatter (tags, types, dates)
  - **Marp** — generate slide decks from wiki content
  - (Optional) **Obsidian Git** if you want vault commits from inside Obsidian

- [ ] **Task 6: Configure the Obsidian Web Clipper** → Verify: clipping a web article saves a `.md` file into `second-brain/raw/`
  - Install the [Obsidian Web Clipper](https://chromewebstore.google.com/detail/obsidian-web-clipper/ejkgjvglfbmfgdhgjfmnelknbhpkjogo) extension
  - Set destination vault to the new `second-brain` vault
  - Set default clip folder to `raw/`
  - Bind hotkey for "Download attachments for current file" and save images locally to `raw/assets/`

- [ ] **Task 7: Seed `raw/` with existing repo content** → Verify: `raw/` contains at least 5–10 starter sources
  - Export or copy key markdown/memory files from the repo, for example:
    - `memories/*.md` → `raw/memories/`
    - `books/*/plan.md` → `raw/books/`
    - `philosophers/*/plan.md` and key `.html` content (converted to `.md` if easy) → `raw/philosophers/`
    - `research/economics-finance/kweichow-moutai-600519.html` → `raw/research/`
  - Keep originals untouched; these are immutable sources

- [ ] **Task 8: Run the first ingest with your LLM agent** → Verify: `wiki/index.md` and at least 3 entity/concept pages exist, and `wiki/log.md` has an entry
  - Prompt the agent: *"Read the sources in second-brain/raw/, then run an ingest: create wiki/index.md, create or update concept/entity pages, and append the ingest to wiki/log.md. Follow second-brain/AGENTS.md."*
  - Review the generated pages in Obsidian; edit AGENTS.md if the agent misunderstood conventions

- [ ] **Task 9: Test the query workflow** → Verify: one answer file exists in `outputs/` with citations/backlinks
  - Ask a synthesis question, e.g., *"What macro themes recur across the stock research and book summaries?"*
  - Have the agent read `wiki/index.md`, pull relevant wiki pages, write the answer to `outputs/YYYY-MM-DD-query-title.md`, and file any reusable insight back into `wiki/`

- [ ] **Task 10: Schedule a lint pass** → Verify: `wiki/log.md` has a lint entry and a list of fixes made
  - Run lint every ~2 weeks or after every 5–10 ingests
  - Checks: contradictions, stale sources, orphan pages, missing concept pages, broken internal links
  - Update `wiki/index.md` if new pages were created

## Done When

- [ ] `second-brain/` exists with `raw/`, `wiki/`, `outputs/`, and `AGENTS.md`
- [ ] Obsidian vault is open and Dataview plugin is enabled
- [ ] Web Clipper saves articles directly into `second-brain/raw/`
- [ ] At least one ingest has populated `wiki/index.md`, entity pages, and `wiki/log.md`
- [ ] At least one query has produced a cited answer in `outputs/`
- [ ] Lint workflow is documented and has been run once

## Notes

- Start small. Don't seed everything at once — ingest 3–5 sources first, refine the schema, then batch more.
- The wiki pages are AI-written, but you curate. Read them in Obsidian's graph view to spot gaps and wrong links.
- For this repo, consider linking wiki pages back to existing HTML reports (e.g., `[[Kweichow Moutai 600519]]` → `research/economics-finance/kweichow-moutai-600519.html`) so the second brain becomes a navigation layer over prior work.
- Keep `raw/` immutable. If a source has errors, note them in the wiki summary, don't edit the raw file.
- Sources:
  - [Andrej Karpathy — LLM Wiki gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
  - [BFreeLabs/karpathy-wiki template](https://github.com/BFreeLabs/karpathy-wiki)
